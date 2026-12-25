---
type: robot
name:
summary:
tags: []           # at most 6, the most useful first: the words under tags in tools/words.yaml
keywords: []       # every other word somebody may search for: models, makers, chips, other names
types: []          # one or two, the main one first: the words under robot_types in tools/words.yaml
tier:              # A | B
drive: []          # how it moves: differential, skid-steer, omni, mecanum, swerve, ackermann, tracks, legs, flying, thrusters; empty if it stands
openness:          # full | partial | software-only | closed-reference
maker:
year:
license: {hardware: , software: , docs: }
links: {repo: , docs: , cad: , paper: , site: , shop: }
specs: {arms: , dof: , payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: , mcu: , compute: , sensors: [], ros2: }
models: []       # for a simulator: [{format: [urdf, mjcf, sdf, usd, sim], shows: , url: , license: }], and loads_as: [] for names of robot_descriptions
cost: {type: , usd: , as_of: , source: }   # type: bom | kit | retail
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: , stars: , active: }
use_cases: []      # the words under uses in tools/words.yaml
evidence:          # built | researched | vendor-claim
last_verified:
---

# <Robot name>

<!-- Tier A keeps every section. A tier-B short card keeps the opening, Specs, How it works (a few
paragraphs, no subsections), What it is used for, Cost and BOM, What is open, Strengths and limits,
Related robots and Sources; it adds Building it and What to reuse only when there is something
real to say. -->

<!-- Three lines: what it is, who made it, why a builder should care. -->

## Specs

| Item | Value | Source |
|---|---|---|

## How it works

### Mechanics and actuation

### Electronics and firmware

### Software and control

### Simulation

<!-- Which models exist (URDF, MJCF, USD) and where. -->

## What it is used for

<!-- Use cases, and projects or papers that used it. -->

## Cost and BOM

<!-- Main cost items, dated and typed (BOM, kit or retail), with where to buy. -->

## Building it

<!-- Difficulty, printing, tools needed, time, common failures. -->

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|

## Strengths and limits

## What to reuse

<!-- Design ideas worth copying into your own robot. -->

## Related robots

## Sources

<!-- The page's only list of sources. Cite an entry in the text as [1] or [2][5], and link and date every entry. -->

1. [<title>](https://example.org/page), accessed YYYY-MM-DD
