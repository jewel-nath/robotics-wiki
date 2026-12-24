---
type: source
name: Awesome Humanoid Robot Learning
registry: awesome-humanoid-robot-learning
url: https://github.com/YanjieZe/awesome-humanoid-robot-learning
commit: "f879c1c"
read_on: 2026-12-25
counts: {entries: 174, pages: 4, waiting: 18, index_only: 0, deferred: 0, rejected: 152}
---

# Awesome Humanoid Robot Learning: what it gives the wiki

The fullest list of papers on humanoids, last changed the day before it was read. Three of its eleven parts were read, because they help somebody who
builds a robot and not only somebody who trains one: Hardware Design, Teleoperation and Sim-to-Real. They gave ideas that the lists on
AI models lack, such as sheet metal for large robots, the delay of cheap servos, and what decides the first steps of a self-built
humanoid.

## How it was read

- Read at commit `f879c1c` (2026-12-24) on 2026-12-25. Licence MIT.
- **Papers:** a script took out the arXiv numbers and asked arXiv for title, authors, year and abstract. Every title was read, then the
  abstracts of the likely ones. What was read and left out stands with its reason under `refused` in
  [papers.yaml](candidates/papers.yaml).
- **The other eight parts** (1,395 entries on walking, whole-body control, manipulation, navigation, state estimation, simulation, animation
  and human motion) were not read. 13 of their papers wait all the same, because the plan, another list or our own search named them.
  Whoever wants more on walking should start there.

## The three parts

"In the wiki" means that a page or a skill links the paper already. "Wait" means that it stands in [papers.yaml](candidates/papers.yaml).

| Section | Entries | In the wiki | Wait | Stay out | Why they stay out |
|---|---|---|---|---|---|
| Teleoperation | 69 | 2 | 2 | 65 | most need a large humanoid with a motion-capture suit, or are a variant of TWIST2 or Open-TeleVision |
| Sim-to-Real | 36 | 0 | 6 | 30 | variants of fitting the simulator with real data; the ones kept can be repeated on a cheap robot |
| Hardware Design | 69 | 2 | 10 | 57 | whole humanoids whose files are closed or whose idea is the robot itself, artificial muscles, and studies without a built part |
