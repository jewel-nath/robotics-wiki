# Contributing

Robotics Wiki grows from the work of people building robots. The best contributions come from your
own project: a part's real numbers, a tool trap and its fix, a cost, a robot worth a page.
Contributions follow the same rules agents do, in [AGENTS.md](AGENTS.md).

## Contribute while you build

1. **Work beside the wiki.** Keep your robot in any of the three setups in
   [projects/README.md](projects/README.md). A project made from the template knows where the wiki
   is.
2. **Note what you learn.** When something would help someone building a different robot, add it
   under "Lessons to promote" in your project's `PROJECT.md`. The template tells your agent to do
   this as you work.
3. **Promote it.** Run `/promote <project folder>` in Claude Code at the wiki's root, or ask any
   agent to follow [.claude/commands/promote.md](.claude/commands/promote.md). It writes the lesson
   into the wiki with your project's names removed, runs the checks and commits it on a
   `promote/<slug>` branch.
4. **Open a pull request.** Push the branch and open a pull request on
   [jewel-nath/robotics-wiki](https://github.com/jewel-nath/robotics-wiki). Without write access,
   fork the repo first and push the branch to your fork. CI runs the same lint on every pull request.

Maintainers may push straight to `main` once `build_index.py` and `lint.py` pass.

**Nothing private leaves your project.** Promoted text carries no project name, path, supplier or
other private detail, and a private project is cited only as "a private build" with a date.

## What helps most

- A Robot Atlas profile of a robot you have built or studied closely.
- A part page with real numbers from use, not only the datasheet.
- A trap you hit with a tool, with how to tell and how to fix it.
- What a build really cost, with the date and where you bought the parts.

## Before you open a pull request

- [ ] The page uses its template from [templates/](templates/) and the fields in
      [docs/frontmatter.md](docs/frontmatter.md).
- [ ] Every number has a source; `evidence` and `last_verified` are set.
- [ ] Facts are in your own words; other people's files are linked, not copied.
- [ ] Anything taken from outside has an entry in [sources/registry.yaml](sources/registry.yaml).
- [ ] No secrets, machine-specific paths, rendered media or files from `vendor/`.
- [ ] `uv run tools/build_index.py` and `uv run tools/lint.py` pass.
- [ ] One topic per pull request.

A fuller guide comes with Phase 7 of the [plan](docs/plan.md).
