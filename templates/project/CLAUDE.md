# <Project name>

A robot project in its own git repo, built with
[Robotics Wiki](https://github.com/jewel-nath/robotics-wiki). The project card is
[PROJECT.md](PROJECT.md).

## The wiki

Find the wiki before you start. It is the first of these folders that holds `wiki/`, `skills/` and
an `AGENTS.md` whose first line is `# Robotics Wiki — agent guide`:

1. the `wiki:` path in `PROJECT.md`, when it is set;
2. `./robotics-wiki`;
3. `../robotics-wiki`;
4. `../..`.

Below, WIKI means that folder. Read `WIKI/AGENTS.md` for where everything lives. If none of them is
the wiki, say so and ask where it is; never answer from memory instead.

## Rules

- **Commits:** files in this folder are committed to this repo, never to the wiki.
- **Look it up first.** Before choosing a robot to copy, a part, a tool or an approach, read what
  `WIKI/wiki/` has on it: the Robot Atlas, components, software, guides and application areas.
- **One stage at a time.** `WIKI/playbooks/` has a checklist and a gate for each stage. Go through the page of the present stage
  with the person, write each result into `PROJECT.md`, and do not begin a stage whose gate before it is open without saying so.
- **Ask before anything moves, is ordered or is published.** A person switches the power on.
- **Skills:** when a task matches a skill in `WIKI/skills/`, read its `SKILL.md` first. Skills only
  this project needs live in `.claude/skills/`.
- **Give back.** A general finding (a part's real numbers, a tool trap and its fix, a cost, a robot
  worth a page) goes under "Lessons to promote" in `PROJECT.md`. Then offer to promote it with
  `/promote` (at the wiki's root) or by following `WIKI/.claude/commands/promote.md`, which puts it
  in the wiki with this project's names removed.
- Keep `PROJECT.md` current: stage, stack, wiki pages and skills used.

## Layout

<!-- Fill in as the project grows: cad/, pcb/, firmware/, ros2_ws/, sim/, videos/. -->
