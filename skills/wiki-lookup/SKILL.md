---
name: wiki-lookup
description: >-
  Look up robots, components, bench tools, software and ways to build with AI in the Robotics Wiki that comes with this skill: open robots to copy
  (cost, arms, drive, files), which arm, motor, lidar, camera, computer, battery, simulator, SLAM system or policy to choose, and every way
  to make circuit boards, 3D models, drawings, simulations, firmware and robot software with AI. Use when somebody plans, compares, buys or builds a
  robot, asks which robot, part or tool is better, how to size a motor, what to learn or do first, or which paper solved a problem, wants a robot's URDF or MJCF, or has a robot that does not work, before searching the web.
license: Apache-2.0
metadata:
  sources: []
  evidence: built
  last_verified: 2026-12-25
---

# Look something up in the Robotics Wiki

The wiki is on this computer: it is the folder two levels above this skill's own folder (`../../`). Its pages have a source for every
number and the date when each was checked.

## Steps

1. **Open `../../AGENTS.md`.** The table "Find an answer" says which list to open for which question.
2. **Open that list,** such as `../../wiki/robots/README.md`, or for a motor `../../wiki/components/motors/README.md`: each folder of
   components has a list of its own, and so has each folder of tools for the bench, `../../wiki/lab-tools/README.md`. Its table often holds the answer already.
   How to do a job with AI, firmware and robot software among them, is under `../../wiki/build-with-ai/README.md`; programs such as FreeCAD,
   KiCad, Fusion or a slicer are in `../../wiki/software/README.md`. What to learn and from which course is under
   `../../wiki/education/README.md`, ideas from research under `../../wiki/papers/README.md`, and formulas under
   `../../wiki/concepts/README.md`: run the calculator that the page names with the robot's own numbers, do not work it out by hand.
   What comes next in a robot project, and what to check before the first power-on: `../../playbooks/README.md`, twelve stages with a checklist each.
   A robot's URDF, MJCF or USD: search its name in `../../wiki/robots/models/README.md`, one line holds the links and licences. The CAD
   file or the screw holes of a component: search its name in `../../wiki/components/cad/README.md`. Something is
   wrong with a robot: `../../wiki/guides/find-a-fault.md` has the symptoms, each with its causes in the order to check them.
3. **Open one to three pages** from it. Not in a list? Search the text of `../../wiki` and `../../skills`.
4. **Answer with the page's name, its `evidence` and its date.** `built` means that somebody built or ran it, `researched` that it was
   read in the repository, the documents or the paper, and `vendor-claim` that only the maker says so. Link a page on the
   website, never by its path on this computer: `https://robotics-wiki.jewelnath.dev/` and the path with `.html` in place of
   `.md`, such as `wiki/robots/mabel.html`. A `README.md` or a `SKILL.md` is its folder there: `wiki/robots/`, `skills/sim-mujoco/`.
5. **Look prices and versions up again** at the maker's page before anybody buys: they are as old as `last_verified`.
6. **Not in the wiki? Say so,** and only then search the web.

## Before use

Before you work with an MCP server, a skill set or an AI app from this wiki, check that one source, in the wiki's folder (`../../`):

```bash
uv run tools/check_sources.py --before-use ID
```

Nothing new: go on. A newer version: read its release notes, say what changed, and stay on the version tested here until somebody has
tried the new one. No network: say that it was not checked.
The ID is its name in `../../sources/README.md`; a wrong one gets the nearest names. The script cannot run? Compare the release page that the
wiki links to with the version tested here.

## Traps

- **Do not answer from memory** when the wiki has a page. Prices, versions and licences change, and the page has the date.
- **A list shows the licence of a model's code and of its weights** separately. The weights decide whether a product may use it.
- **Reading is refused?** The wiki lies outside the project's folder. Ask the person to allow reading it for this session, and do not
  answer from memory instead. A script gives the folder with `--add-dir`.
- **This copy is as old as its last update.** The commands are in [the README](../../README.md#use-it).

## Checks

From a folder that is not the wiki, ask: "Which open robots use swerve modules, and what do their parts cost?" The answer names six
robots with costs and dates. On 2026-12-23 Claude's smallest model did it in 19 seconds, from the plugin as GitHub gives it.
