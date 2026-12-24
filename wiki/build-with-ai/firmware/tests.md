---
type: ai-tests
name: "Write firmware with AI: the tests"
summary: What firmware written by AI has really shown by December 2026 - 378 experiments on real boards, two finished devices, a benchmark on a simulated ESP32 - and that nobody has yet measured a robot's motor controller made this way.
tags: [ai-agents, benchmark, esp32, arduino, rtos]
keywords: [firmware, iot-skillsbench, embedded-arena, realembedbench, elecsafety, hardware-in-the-loop, esp-idf, zephyr, wokwi]
job: firmware
evidence: researched
last_verified: 2026-12-25
---

# Write firmware with AI: the tests

The strongest result: an agent wrote small programs, and people flashed them on real boards and watched what they did [1]. **Nobody was found who let an AI write the control of a
robot's motors and then measured it.** The words in bold are explained [here](../README.md#how-to-read-a-page). Nothing was run for this wiki.

## Firmware made with AI

| What | AI and tools | Result | What a person did |
|---|---|---|---|
| 42 tasks with 23 sensors, screens and other parts, on three real boards [1] | Claude Sonnet 4.5, with three kinds of help, 378 experiments | **Made** (authors): see the table below | wrote the good rules, built, wired and flashed, and watched the boards for about 100 hours |
| Camera trap that knows elk, and a wearable that writes down sounds [2] | Claude Opus 4.7 and Gemini 3.1 Pro in a loop with a real chip | **Made** (authors): 96.7 % of the pictures right. Without results from the hardware, no program ran at all; with them the first ran within three tries | built the devices and the bench |
| Desktop device: case, board and firmware [3] | OpenAI's model | **Made** (maker), in a small batch | two people for under a week |
| Bluetooth products on Zephyr at one engineer's work [4] | Claude Code | **Claimed:** it saves time with settings and errors. He shows no numbers | built guards against invented settings |

**Right at the first try, of 42 tasks on each board** [1]:

| Help | Arduino | ESP-IDF | Zephyr | Together |
|---|---|---|---|---|
| none | 37 | 26 | 24 | 87 of 126 |
| rules written by an AI | 39 | 26 | 19 | 84 of 126 |
| rules written by a person who knows the chip | 41 | 40 | 39 | 120 of 126 |

The sums are ours. The tasks are small: read a sensor, show it, react to a button. None is a motor control loop.

## Benchmarks

| Test | Task | Result |
|---|---|---|
| Closed-loop evaluation [5] | five control tasks, such as a tank and a pressure vessel with a lock, on a simulated ESP32 | with its own tests, gpt-5.4 passed 14 of 15 runs and the best model that runs at home 9 of 15. The smallest passed none |
| RealEmbedBench [6] | 5,142 pieces of real embedded software | models draw a state machine well and then have trouble writing it as code. The code around the task helps most (abstract) |
| ElecSafety [7] | is this connection safe for this board? | the rules of the board helped, but the best was still unreliable near a limit or when a fact was missing (abstract) |

## What they agree on

1. **Building is not working.** Without help on ESP-IDF, twice as many tries failed on the board as in the compiler [1].
2. **Results from the real board change everything** [2].
3. **Knowledge of the chip beats a larger model,** when a person wrote it down [1].
4. **Do not leave electrical limits to the agent** [7].
5. **A simulated board proves the logic,** and says nothing about noise, heat and current. The authors of the closed-loop test say themselves that only hardware shows
   sensor noise, delays and the start [5].

## Sources

1. [IoT-SkillsBench: Skilled AI Agents for Embedded and IoT Systems Development](https://arxiv.org/html/2603.19583v1), accessed 2026-12-25
2. [Embedded Arena, abstract](https://arxiv.org/abs/2606.16190), accessed 2026-12-25
3. [OpenAI: Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/), 2026-11-03, accessed 2026-12-23
4. [Errata Hunter: Embedded firmware development with Claude Code](https://dev.to/erratahunter/embedded-firmware-development-with-claude-code-devicetree-kconfig-and-debugging-4jl7), accessed 2026-12-25
5. [Closed-loop evaluation of LLM agents for embedded software development](https://arxiv.org/html/2610.11447v1), accessed 2026-12-25
6. [RealEmbedBench, abstract](https://arxiv.org/abs/2611.11469), accessed 2026-12-25
7. [ElecSafety, abstract](https://arxiv.org/abs/2610.06905), accessed 2026-12-25
