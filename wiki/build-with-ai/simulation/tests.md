---
type: ai-tests
name: "Simulate with AI: the tests"
summary: What simulations made with AI have really shown by December 2026 - four compared with the real thing or with a sum by hand, two that proved less than they seem, five benchmarks, and six published robot models with wrong masses.
tags: [ai-agents, mujoco, benchmark, robot-models]
keywords: [simulation, ngspice, audio-board, noise, fea, finite-element, mass, urdf, lekiwi, alohamini, xlerobot, sim-to-real]
job: simulation
evidence: built
last_verified: 2026-12-23
---

# Simulate with AI: the tests

One simulation was measured against the finished board, and two led to robots that did the task. The words in bold are explained
[here](../README.md#how-to-read-a-page). "Run here" means run for this wiki on 2026-12-23, and can be
[run again](../../../skills/cad-drawings-and-checks/SKILL.md#checks).

## Compared with the real thing

| Simulation | Who and how | Result |
|---|---|---|
| Audio board: 14 ngspice files with 158 limits, and 100 boards with varied parts [1] | Claude, before the order | **Measured.** Input noise −116.7 ± 0.3 dBu, simulated −116.7 to −115.3. Gain range 38.8 dB, simulated 38.8 to 41.3. One supply was 0.08 V outside its limits |
| Towel, barcode and plates [2] | a coding agent, first in simulation, then on a robot | **Made,** with 10 minutes of real trials and no demonstrations (authors) |
| Four-legged robot on a yoga ball [3] | a language model wrote the goals and the random changes for training | **Made** (authors, 2024) |
| A bar held at one end, 100 N at the other | `cad` 0.11.16, run here | **Checked** by hand: it bends 0.572 mm, by hand 0.571; stress 57.7 to 63.3 MPa, by hand 60.0 |

## Simulations that proved less than they seem

| Robot | What happened |
|---|---|
| [OHHO OmniBot](../../robots/ohho-omnibot.md) | 15 of 15 drives succeeded, but the simulated base slides without wheel physics and carries a lidar that the real robot does not have |
| [MABEL](../../robots/mabel.md) | in the published controller tests, 25 of 346 failed on a clean computer, and the simulator needed packages that nobody had listed |

## Benchmarks

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Finite element code [4] | 17 tasks | the agent that was most often right at least once in three tries, in 96.5 %, was right in **all three** in only 77.1 %; no single agent passed 78.8 %. With a separate tester: 97.6 and 88.8 %. In 28.5 % of the failures, the agent's own test had the same mistake as its code |
| ALL-FEM [5] | 39 problems | 71.79 % right |
| FEABench [6] | problems in COMSOL | 88 % of the commands ran; running is not yet right (2025) |
| CADAgentBench [7] | design a part that carries a load | agents pass the checks they can see, then fail the judge's hidden ones |
| EDA Bench [8] | boards judged by circuit simulation | 4.58 %: a clean board file often does not work as a circuit |

## What they agree on

1. **Running is not right.** A simulation that ends without an error may still answer the wrong question.
2. **One try is luck.** Let the agent do it again from the start, and compare.
3. **Its own test shares its own mistake.** Give the test to somebody else, with the question and not the answer.
4. **Narrow questions with real numbers work.** Each of the audio board's limits was one number.

## Masses in published robot models

Look at the masses before you trust any simulation of tipping or lifting.

| Robot | Its model weighs | The robot |
|---|---|---|
| [LeKiwi](../../robots/lekiwi.md) | 17.3 kg, because most parts have the density of steel | about 2.3 to 2.9 kg, estimated |
| [AlohaMini2](../../robots/alohamini.md) | 75.5 kg, because six links each repeat a 10.1 kg base | about 12.4 kg without the copies |
| [XLeRobot 0.4](../../robots/xlerobot.md) | 13.8 kg, 10 of them a placeholder; another model says 79 kg | not published |
| [AhaRobot](../../robots/aharobot.md) | 21.9 kg | 51 kg in the paper |
| [OpenAMRobot](../../robots/openamrobot.md), base | 6.7 kg, left from an older export | "under 120 kg gross" for the whole robot |
| [AM-ARM200](../../robots/am-arm200.md) | 2.54 kg, half of it a camera | not published |

A good example is [Nori A3](../../robots/nori-a3.md): since December 2026 its parts are weighed, and they add up to the whole robot.

## Sources

1. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), December 2026, accessed 2026-12-23
2. [SimEX, abstract](https://arxiv.org/abs/2609.38982), accessed 2026-12-23
3. [DrEureka, abstract](https://arxiv.org/abs/2406.01967), accessed 2026-12-23
4. [Scientific Coding with LLMs: Evidence from Finite Element Analysis, abstract](https://arxiv.org/abs/2611.21176), accessed 2026-12-23
5. [ALL-FEM, abstract](https://arxiv.org/abs/2603.21011), accessed 2026-12-23
6. [FEABench, abstract](https://arxiv.org/abs/2504.06260), accessed 2026-12-23
7. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
8. [EDA Bench (ICML 2026), abstract](https://icml.cc/virtual/2026/77908), accessed 2026-12-23
