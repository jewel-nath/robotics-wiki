---
description: Move a general lesson from a project into the wiki or a skill, with the project's names removed, on a branch ready for a pull request.
argument-hint: <project folder> [the lesson]
---

Promote a lesson from **$ARGUMENTS** into the wiki. Any agent can follow this file as a procedure,
from the wiki's root or from inside a project.

1. **Find both repos.** PROJECT is the folder given; a bare name means `projects/<name>/`. WIKI is
   this repo when you run from its root; from a project, it is the folder the lookup in the
   project's `CLAUDE.md` finds.
2. **Find the lessons.** Use the lesson given, or read "Lessons to promote" in `PROJECT/PROJECT.md`.
3. **Is it general?** It must help someone building a different robot. If it only holds for this
   project, say so and leave it there.
4. **Branch.** Update WIKI's `main`, then `git -C WIKI switch -c promote/<slug>`: one lesson, one
   branch, one pull request.
5. **Find its place** with "Where does it go?" in `WIKI/AGENTS.md`. Prefer adding to an existing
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
    instead ([CONTRIBUTING.md](../../CONTRIBUTING.md)).
