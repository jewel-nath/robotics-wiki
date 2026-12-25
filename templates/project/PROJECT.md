---
type: project
name:
summary:
types: []          # one or two, the main one first: the words under robot_types in the wiki's tools/words.yaml
stage: idea        # idea | requirements | design | build | bringup | learning | deployed | paused
visibility: private
repo:
wiki:              # path to the wiki, only when the lookup in CLAUDE.md would not find it
stack: {mcu: , compute: , actuators: , sensors: [], cad: freecad, sim: mujoco, ros2: }
uses: {wiki: [], skills: []}
---

# <Project name>

<!-- Two lines: what this robot is for and who it is for. -->

## Goal

## Requirements

<!-- The few numbers that drive the design: payload, reach, speed, runtime, budget. How to find them: WIKI/playbooks/requirements.md -->

| It must | Number | Measured, wished or by law | How it is tested | Passed |
|---|---|---|---|---|

**Not in the first version:**

## Status

<!-- Where the project stands, and what is next. -->

The gates of WIKI/playbooks/. A gate that failed sends you back to an earlier stage: write that down too, and cross out the stages that this robot does not need.

| # | Stage | Playbook | Gate passed on | Numbers, or why it failed |
|---|---|---|---|---|
| 1 | Idea and requirements | requirements.md | | |
| 2 | Architecture | architecture.md | | |
| 3 | Mechanics | mechanics.md | | |
| 4 | Electronics | electronics.md | | |
| 5 | Firmware | firmware.md | | |
| 6 | Software | software.md | | |
| 7 | Simulation | simulation.md | | |
| 8 | First power-on | bringup.md | | |
| 9 | Testing | testing.md | | |
| 10 | Learning | learning.md | | |
| 11 | Deployment | deployment.md | | |
| 12 | Showing it | showing.md | | |

## Open questions

<!-- Questions the wiki could research; they feed the research backlog. -->

## Lessons to promote

<!-- General lessons found here, waiting to move into the wiki. -->
