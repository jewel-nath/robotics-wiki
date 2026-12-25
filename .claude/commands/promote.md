---
description: Move a general lesson from a project into the wiki or a skill, with the project's names removed, on a branch ready for a pull request.
argument-hint: <project folder> [the lesson]
---

Promote a lesson from **$ARGUMENTS** into the wiki. Any agent can follow this file as a procedure,
from the wiki's root, from inside a project, or from a workspace folder that holds both.

1. **Find both repos.** PROJECT is the folder given; from the wiki's root, a bare name means
   `projects/<name>/`. WIKI is this repo when you run from its root. From anywhere else (a project,
   or a workspace folder that holds both), WIKI is the folder the lookup in `PROJECT/CLAUDE.md`
   finds, starting from PROJECT.
2. **Find the lessons.** Use the lesson given, or read "Lessons to promote" in `PROJECT/PROJECT.md`.
3. **Is it general?** It must help someone building a different robot. If it only holds for this
   project, say so and leave it there.
4. **Branch.** Bring WIKI's `main` up to date with the shared wiki: `git -C WIKI switch main`, then
   `git -C WIKI pull` (in a clone of your fork,
   `git -C WIKI pull https://github.com/jewel-nath/robotics-wiki main`). Then
   `git -C WIKI switch -c promote/<slug>`: one lesson, one branch, one pull request.
5. **Find its place** with the table in `WIKI/templates/README.md`. Prefer adding to an existing
   page or skill; make a new one from a template only when nothing fits.
6. **Write it generally.** Remove the project's name, product names, paths, suppliers and any other
   private detail. Use `evidence: built`. As its source, link the project's repo if `visibility` is
   `public`; if private, write "a private build" and the date, with no name.
7. **Check** in WIKI: `uv run tools/build_index.py`, then `uv run tools/lint.py`, with no errors.
   Search the changed files for the project's names once more.
8. **Commit** in WIKI with `git -C WIKI`.
9. **Mark it promoted** in `PROJECT/PROJECT.md`, with the wiki path it went to, and commit that in
   the project's repo.
10. **Hand over.** Report what moved where, and which repo each changed file belongs to. Ask before
    pushing. To share the lesson, push the branch and open a pull request on
    <https://github.com/jewel-nath/robotics-wiki>; without write access, push it to your fork
    instead. A maintainer may merge it into `main` and push that instead
    ([CONTRIBUTING.md](../../CONTRIBUTING.md)).
11. **Return** WIKI to `main` with `git -C WIKI switch main`, so the next lookup reads the shared
    wiki and the next promotion branches from it.
