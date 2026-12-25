#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Ask an AI agent the questions of questions.yaml and mark its answers.

  uv run tools/ai-test/run.py claude --model claude-haiku-5-5
  uv run tools/ai-test/run.py codex --model gpt-6-luna --effort medium
  uv run tools/ai-test/run.py claude --only swerve closed-tray
  uv run tools/ai-test/run.py claude --wiki ../older-copy

The agent's own command line must be installed and signed in; its use counts against your plan. It works in a copy of
the wiki that leaves this folder out, so it cannot read the answers, with tools that only read files. Four sessions run
side by side and share the questions. README.md explains the marks and holds the results.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from common import ROOT, load_yaml, utf8_output  # noqa: E402

SESSIONS = 4
TIME_LIMIT_S = 400
PROMPT = """You are in the folder of a wiki about building robots. Somebody who builds a robot asks the questions below. Open the files of
this folder and answer from them only: not from the web, and not from what you already know. You may run
the calculators in tools/calc/ as the wiki says, and no other program. If the wiki does not say it, answer that
the wiki does not say it.

Answer each question with one line in exactly this form, and write nothing else:
<id> | <the answer, two sentences at most> | <path of the file the answer comes from, or none>

Questions:
"""


def claude_command(model: str | None, effort: str | None, _: Path) -> list[str]:
    command = ["claude", "-p", "--output-format", "json", "--tools", "Read,Grep,Glob,Bash", "--allowedTools", "Read,Grep,Glob,Bash(python tools/calc/*)"]
    command += ["--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence"]
    return command + (["--model", model] if model else []) + (["--effort", effort] if effort else [])


def codex_command(model: str | None, effort: str | None, answer: Path) -> list[str]:
    command = ["codex", "exec", "--sandbox", "read-only", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check"]
    command += (["--model", model] if model else []) + (["-c", f"model_reasoning_effort={effort}"] if effort else [])
    if sys.platform == "win32":  # without this Codex has no sandbox on Windows, and refuses even to read
        command += ["-c", 'windows.sandbox="unelevated"']
    return command + ["--output-last-message", str(answer), "-"]


AGENTS = {"claude": claude_command, "codex": codex_command}


@contextmanager
def copy_of_the_wiki(source: Path):
    """A folder with every file git would commit, without this test. Its rights are the ordinary ones: the sandbox of
    Codex on Windows may not read a folder that tempfile makes."""
    target = Path(tempfile.gettempdir()) / f"wiki-test-{os.getpid()}"
    target.mkdir()
    try:
        copy_files(source, target)
        yield target
    finally:
        shutil.rmtree(target, ignore_errors=True)


def copy_files(source: Path, target: Path) -> None:
    if (source / ".git").exists():
        listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=source, capture_output=True, check=True)
        names = [name for name in listed.stdout.decode("utf-8").split("\0") if name]
    else:
        names = [path.relative_to(source).as_posix() for path in source.rglob("*") if path.is_file()]
    for name in names:
        if (source / name).is_file() and not name.startswith("tools/ai-test/"):
            (target / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, target / name)


def ask(agent: str, model: str | None, effort: str | None, wiki: Path, questions: list[dict]) -> str:
    """One session of the agent; returns its last message."""
    with tempfile.TemporaryDirectory() as folder:
        answer = Path(folder) / "answer.txt"
        command = AGENTS[agent](model, effort, answer)
        command[0] = shutil.which(command[0]) or command[0]
        prompt = PROMPT + "\n".join(f"{q['id']}: {q['question']}" for q in questions) + "\n"
        try:
            run = subprocess.run(command, input=prompt.encode("utf-8"), cwd=wiki, capture_output=True, timeout=TIME_LIMIT_S)
        except subprocess.TimeoutExpired:
            return f"(no answer in {TIME_LIMIT_S} s)"
        said = answer.read_text(encoding="utf-8") if answer.exists() else ""
        text = run.stdout.decode("utf-8", "replace")
        try:
            said = said or str(json.loads(text).get("result") or "")
        except ValueError:
            pass
        return said or (text + run.stderr.decode("utf-8", "replace"))[-1500:]


def mark(question: dict, reply: str) -> dict:
    """Is every pattern in the answer or in the file it names, and is that file one of the right pages?"""
    found = re.search(rf"^[^a-z\n]*{re.escape(question['id'])}[^\w\n|:]*[|:](.*)\|([^|\n]*)$", reply, re.M)
    answer, page = (found.group(1).strip(), found.group(2).strip()) if found else ("(no line for this question)", "")
    pages = question["pages"]
    return {
        "id": question["id"],
        "answered": bool(found),
        "answer": answer,
        "page": page,
        "right": bool(found) and all(re.search(pattern, f"{answer} {page}", re.I) for pattern in question["must"]),
        "right_page": any(p in page.replace("\\", "/") for p in pages) if pages else page.lower() in ("none", "", "-"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("agent", choices=sorted(AGENTS))
    parser.add_argument("--model", help="the model, by the agent's own name for it; its default otherwise")
    parser.add_argument("--effort", help="how hard it thinks: low, medium, high; its default otherwise")
    parser.add_argument("--only", nargs="+", metavar="ID", help="ask only these questions")
    parser.add_argument("--wiki", type=Path, default=ROOT, help="another copy of the wiki to ask, such as an older one")
    args = parser.parse_args()
    utf8_output()

    questions = [q for q in load_yaml(HERE / "questions.yaml") if not args.only or q["id"] in args.only]
    groups = [group for group in (questions[start::SESSIONS] for start in range(SESSIONS)) if group]
    started = time.monotonic()
    with copy_of_the_wiki(args.wiki.resolve()) as wiki:
        with ThreadPoolExecutor(SESSIONS) as pool:
            replies = list(pool.map(lambda group: ask(args.agent, args.model, args.effort, wiki, group), groups))
    marked = [[mark(question, reply) for question in group] for group, reply in zip(groups, replies)]
    marks = [m for group in marked for m in group]
    broken = [reply for group, reply in zip(marked, replies) if not any(m["answered"] for m in group)]

    for m in sorted(marks, key=lambda m: (m["right"], m["right_page"], m["id"])):
        state = "right" if m["right"] else "WRONG"
        print(f"{state:5} {'page ok' if m['right_page'] else 'PAGE ?  '} {m['id']}: {m['answer'][:300]} [{m['page'][:90]}]")
    if broken:
        print("\nThis run does not count: a session gave no answer at all. It said:\n" + "\n---\n".join(reply[-800:] for reply in broken))
    right, pages = sum(m["right"] for m in marks), sum(m["right_page"] for m in marks)
    print(f"\n{args.agent} {args.model or '(default model)'} {args.effort or ''}: {right} of {len(marks)} right, {pages} from the right page, in {time.monotonic() - started:.0f} s")
    return 2 if broken else 0 if right == len(marks) else 1


if __name__ == "__main__":
    sys.exit(main())
