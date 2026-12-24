#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Ask the website's search the questions of search-test.yaml: a right page must be among the first three results.

  uv run tools/build_site.py                      build the site first
  uv run tools/site/search_test.py                ask all questions
  uv run tools/site/search_test.py cheap arm      show the first nine results for these words

It runs the ranking of the built site/search.js itself, with Node.js 18 or newer (https://nodejs.org). The site does not need Node.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import ROOT, load_yaml, read_text, utf8_output  # noqa: E402

BUILT = ROOT / "site"
FIRST = 3  # a right page must be among so many
ASK = """
import { readFileSync } from "node:fs";
const [file, questions] = process.argv.slice(-2);
const data = prepare(JSON.parse(readFileSync(file, "utf8")));
console.log(JSON.stringify(JSON.parse(questions).map((question) => find(data, question).slice(0, 9))));
"""


def ask(questions: list[str]) -> list[list[dict]]:
    """The first results for each question."""
    node = shutil.which("node")
    if not node:
        raise SystemExit("This test needs Node.js (https://nodejs.org), which is not here.")
    if not (BUILT / "search.js").is_file():
        raise SystemExit("Build the site first: uv run tools/build_site.py")
    command = [node, "--input-type=module", "-", str(BUILT / "search.json"), json.dumps(questions)]
    answer = subprocess.run(command, input=read_text(BUILT / "search.js") + ASK, capture_output=True, encoding="utf-8")
    if answer.returncode:
        raise SystemExit(answer.stderr)
    return json.loads(answer.stdout)


def address(page: str) -> str:
    """Where a file of the repository stands on the site, with its filter or its heading kept."""
    file, rest = re.fullmatch(r"([^?#]+)(.*)", page).groups()
    return re.sub(r"(?:README|SKILL)\.md$", "index.html", file).removesuffix(".md") + ("" if file.endswith(("README.md", "SKILL.md")) else ".html") + rest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("words", nargs="*", help="words to search for, instead of the test")
    words = " ".join(parser.parse_args().words)
    utf8_output()

    if words:
        for result in ask([words])[0]:
            print(f"{result['title']}  [{result['section']}]  {result['number']}  {result['url']}")
        return 0
    questions = load_yaml(Path(__file__).with_name("search-test.yaml"))
    wrong = 0
    for question, found in zip(questions, ask([question["ask"] for question in questions])):
        right = {address(page) for page in question["pages"]}
        good = any(result["url"] in right for result in found[:FIRST])
        wrong += not good
        print(f"{'ok   ' if good else 'WRONG'} {question['ask']}: " + " | ".join(result["title"] for result in found[:FIRST]))
    print(f"{len(questions)} questions, {wrong} without a right page among the first {FIRST}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
