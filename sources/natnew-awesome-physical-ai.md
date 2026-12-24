---
type: source
name: Awesome Physical AI (natnew)
registry: natnew-awesome-physical-ai
url: https://github.com/natnew/awesome-physical-ai
commit: "c0e2f1b"
read_on: 2026-12-25
counts: {entries: 407, pages: 94, waiting: 83, index_only: 0, deferred: 0, rejected: 230}
---

# Awesome Physical AI (natnew): what it gives the wiki

A broad list for people who build products: simulators, data, tests, models, walking, safety, courses, books and companies. It is kept
up to date (last change six days before it was read). Its use for the wiki is the part on testing policies, which other lists leave
out, the courses, and the pointer to newer models.

## How it was read

- Read at commit `c0e2f1b` (2026-12-19) on 2026-12-25: the whole README. Its website and skills repeat the same entries and were not
  read. Licence MIT.
- **Papers:** a script took out the arXiv numbers and asked arXiv for title, authors, year and abstract. Every title was read, then the
  abstracts of the likely ones. What was read and left out stands with its reason under `refused` in
  [papers.yaml](candidates/papers.yaml).
- **Wrong links:** 13 of its arXiv links open another paper than the text says, four of them on a subject outside robotics. The
  sentences beside the links are therefore no proof of anything.
- **Makers in the list:** several entries are products of the people who sent them in, such as sellers of data. They got no place without
  a sign that others use them.
- `AGENTS.md` and `CLAUDE.md` in the repository are rules for its own helpers. They were not followed.

## Every section

"In the wiki" means that a page or a skill has the entry already. "Wait" means that it stands in [papers.yaml](candidates/papers.yaml),
[education.yaml](candidates/education.yaml) or [robot-learning.yaml](candidates/robot-learning.yaml). An entry that stands twice in
the list counts twice.

| Section | Entries | In the wiki | Wait | Stay out | Why they stay out |
|---|---|---|---|---|---|
| Simulators | 18 | 11 | 3 | 4 | SAPIEN is the engine below ManiSkill; RaiSim is not open; AirSim is for drones and cars; Alloy is new and has no use by others yet |
| Datasets | 19 | 5 | 3 | 11 | data for cars, video of people, samples of two sellers of data, and sets that a builder will hardly download |
| Benchmarks | 18 | 5 | 3 | 10 | tests of simulated homes, Minecraft, cars and video models |
| Evaluation Methodology | 19 | 4 | 4 | 11 | platforms for contests and tests for cars; two links lead to other papers than the text says. The blog post on how Claude does robot tasks is no paper: E4 may name it beside CaP-X |
| Robotics Foundation Models | 24 | 8 | 6 | 10 | closed models (Gemini Robotics, Helix, Skild S1) or older research models without use on real robots today (PaLM-E, Gato, VIMA) |
| World Models | 18 | 0 | 7 | 11 | models for games and cars, closed ones (Genie, UniSim), and the forerunners of DreamerV3 |
| Manipulation | 19 | 5 | 9 | 5 | PerAct, CLIPort and Transporter are older baselines; T-Rex is new; OSMO was read, and DexUMI and ManiWAV show the ideas for less |
| Locomotion | 25 | 3 | 10 | 12 | each shows a variant of an idea that waits already; HumanPlus, OmniH2O and HOVER were read. Three links lead to other papers than the text says |
| Sim-to-Real | 18 | 3 | 3 | 12 | closed set-ups with a costly hand (DeXtreme, DextrAH-G) or methods that newer papers replace. Three links lead to other papers |
| Safety & Robustness | 21 | 0 | 4 | 17 | simulated test beds, tools for cars, and attacks on VLA models that a builder cannot act on. Two links lead to other papers |
| Governance & Policy | 15 | 0 | 0 | 15 | principles and laws on AI in general, and rules for cars. The Machinery Regulation, ISO 10218 and ISO 13482 belong to the guide on rules, step E7 |
| Production Patterns / Reference Architectures | 19 | 15 | 0 | 4 | Cerulion, ABot-AgentOS and two papers: new, without use by others |
| Courses | 16 | 0 | 10 | 6 | CS 336 is a course on language models and not on robots; the others are older or general, and a nearer one waits |
| Companies | 20 | 0 | 0 | 20 | companies are not collected |
| Books | 7 | 0 | 6 | 1 | the book of Murray, Li and Sastry: Modern Robotics covers it with free videos and code |
| Tutorials & Guides | 8 | 6 | 1 | 1 | a list of words |
| Key Papers | 23 | 7 | 9 | 7 | variants of ideas that wait already. Two entries have a wrong link: the one named UMI opens the paper on DreamZero, the one named Dex-UMI opens EgoScale |
| Survey Papers | 10 | 0 | 0 | 10 | surveys give no idea to build; one link opens a paper on 3D models of people |
| Hardware Platforms | 30 | 22 | 5 | 3 | Tesla Optimus is closed. RoboParty RP1 stands already among the robots without a page; Gearotons M17, an open servo motor, is for a later look at motors |
| Conferences | 9 | 0 | 0 | 9 | not collected: ICRA, IROS, CoRL, RSS, Humanoids and others |
| Community | 6 | 0 | 0 | 6 | not collected |
| Newsletters & Blogs | 15 | 0 | 0 | 15 | not collected |
| People to Follow | 15 | 0 | 0 | 15 | not collected |
| Related Awesome Lists | 15 | 0 | 0 | 15 | lists; those that fit were read or stand in section 2 of the plan |
