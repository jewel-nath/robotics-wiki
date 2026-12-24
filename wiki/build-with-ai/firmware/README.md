---
type: ai-design
name: Write firmware with AI
summary: Every way to write, flash and test a robot's microcontroller code with an AI agent in December 2026 - on the command line, through the chip makers' servers, with a debug probe, on a simulated board - compared, and how to keep the motors safe.
tags: [ai-agents, esp32, stm32, arduino, rtos, benchmark]
keywords: [firmware, microcontroller, mcu, embedded, esp-idf, platformio, zephyr, wokwi, renode, openocd, j-link, serial, watchdog, flashing, claude-code, codex, mcp, hardware-in-the-loop]
job: firmware
answer: An AI agent on the command line that builds, flashes and reads the board by itself, with the datasheet and a short page of rules by somebody who knows the chip. The motors have no power until the signals are measured, and a person holds the switch for the first motion.
ways: 8
tools: 19
evidence: researched
last_verified: 2026-12-25
---

# Write firmware with AI

For anyone who wants AI to help with the program on a robot's small board: it reads encoders, drives motors, and talks to the computer. This page
compares the ways. How to do it without breaking a board or a finger is in [the steps](steps.md), and what was really shown is in
[the tests](tests.md). Everything was read on 2026-12-25. **Nothing was run for it here,** and the wiki's own firmware skills are read, not tried.

## Short answer

- **Best: an agent that closes the loop itself.** It builds, flashes, reads what the board says, and corrects. In one study, about small AI models on a chip, nothing
  ran at all without results from the real hardware; with them the first ran within three tries [2].
- **Give it a short page of rules by somebody who knows the chip.** On real boards this raised the programs that worked at the first try from 87 to 120 out of 126. A
  page that an AI had written itself did not help [1].
- **Take the board that has the most examples.** Without help, agents were better on Arduino than on ESP-IDF, and worst on Zephyr [1].
- **The motors stay without power** until a scope has seen the signals. No test of an AI that wrote the control of a robot's motors was found.
- **First the stop, then the motion:** a time limit for commands and a watchdog are the first code, not the last.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent on the command line** | it runs `pio`, `idf.py` or `arduino-cli`, flashes, and reads the serial port | your normal project | **Made:** a first working program on a real chip within three rounds (authors) [2] | nearly always |
| **2. The same with written rules** | a short page on the chip, its pins and its traps lies beside the project | the project and the rules | **Made:** 120 of 126 small programs worked on real boards at the first try, 87 without the rules (authors). People flashed them [1] | always: it is the cheapest gain |
| **3. A server from the maker or a volunteer** | build, flash and ports become tool calls, some with a question to you before | your project | **Claimed** by the makers | the agent may not use a free terminal |
| **4. A debug probe** | the agent stops the chip and reads memory and registers | a finding | **Claimed** by the makers | it crashes, and the log does not say why |
| **5. A simulated board** | the program runs in Wokwi or Renode | tests that run again | **Checked:** the best model passed 14 of 15 runs of five control tasks on a simulated ESP32 (authors) [3] | before the board is there, and after each change |
| **6. The maker's documents by server** | the agent searches the current documents, not its memory | nothing | **Claimed** by the makers | new chips and new versions |
| **7. A tool that measures** | a logic analyser shows the agent the real signals | recordings | **Claimed** by the makers | "it should work, but the sensor is silent" |
| **8. Plain chat** | you copy code and errors by hand | the code | **Checked:** with one answer and no feedback, 13 of 15 on the simulated board by the best model, 2 of 15 and fewer by the small ones (authors) [3] | learning, or one function |

Made, checked and claimed are three of [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A first board | an Arduino-style project in [PlatformIO](../../software/firmware/platformio.md), way 1 | one command builds and flashes, and the web is full of examples |
| ESP32 with Wi-Fi or a screen | [ESP-IDF](../../software/firmware/esp-idf.md), ways 2 and 6 | the newest version is not in the agent's memory, so let it read the documents |
| STM32 or nRF | the maker's tools or [Zephyr](../../software/firmware/zephyr.md), ways 2 and 4 | more settings to get wrong, so rules and a probe matter more |
| Smart servos or CAN motors | [no microcontroller at all](../../guides/choose-an-mcu-and-firmware-stack.md#short-answer) | the best firmware is none |
| A drone | PX4 or ArduPilot, with your settings | do not let an agent write a flight controller |
| Brakes, lifts, anything that can hurt | a qualified person, and a stop in hardware | firmware is [not a safety device](../../../skills/arch-safety/SKILL.md) |

**In what order?** Begin with way 1 and a page of rules. Add the documents when it uses old names, a simulated board when you test the same thing again and
again, and the probe only for a crash.

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#firmware-and-debugging), with what it does, its price, licence and last check. Here stands what matters
for firmware. A program that is no AI tool has its own link and licence here. Versions are the newest found on 2026-12-25.

### 1 and 2. On the command line, with rules

| Tool | Know before you start |
|---|---|
| [PlatformIO](../../software/firmware/platformio.md), [ESP-IDF](../../software/firmware/esp-idf.md), [Arduino](../../software/firmware/arduino.md), [Zephyr](../../software/firmware/zephyr.md) | all four build and flash from a terminal. Which one: [the guide](../../guides/choose-an-mcu-and-firmware-stack.md) |
| This wiki's skills [fw-mcu](../../../skills/fw-mcu/SKILL.md), [fw-rtos-micro-ros](../../../skills/fw-rtos-micro-ros/SKILL.md) and [fw-serial-can](../../../skills/fw-serial-can/SKILL.md) (Apache-2.0) | commands, the time limit for commands, traps. Read in the sources, not run |
| [Embedded AI Harness](../ai-toolbox/README.md#embedded-ai-harness) 1.0.1 | from a written wish to tests on a real ESP32. It needs a test bench that you build, and that has no password |

### 3. Build and flash by tool call

| Tool | For | Know before you start |
|---|---|---|
| [ESP-IDF's own server](../ai-toolbox/README.md#esp-idf-mcp) | ESP32 | by Espressif, inside ESP-IDF since 6.0 |
| [platformio-mcp](../ai-toolbox/README.md#platformio-mcp) 3.1.0 | PlatformIO | risky steps wait for your approval |
| [arduino-mcp-server](../ai-toolbox/README.md#arduino-mcp-server) | Arduino | by volunteers. Its check of the pins is a table, no measurement |
| [stm32-mcp](../ai-toolbox/README.md#stm32-mcp) | STM32CubeIDE | made for one person's way of working |
| [serial-mcp](../ai-toolbox/README.md#serial-mcp) 0.9.4 | any serial port | give it a list of allowed ports: a motor controller listens there too |

### 4. Debug probe

| Tool | Probe | Know before you start |
|---|---|---|
| [embedded-debugger-mcp](../ai-toolbox/README.md#embedded-debugger-mcp) 0.4.0 | those that probe-rs knows, such as ST-LINK | erasing the chip is off until you allow it |
| [jlink-mcp](../ai-toolbox/README.md#jlink-mcp) | SEGGER J-Link | needs SEGGER's program |

**A stopped chip no longer controls its motors,** and the last signal can stay on. Take their power away first
([why](../../../skills/fw-mcu/references/debug.md)).

### 5. Simulated boards and tests

| Tool | Price, licence | Know before you start |
|---|---|---|
| [Wokwi](../ai-toolbox/README.md#wokwi-mcp) | free for open projects, which are then public | ESP32 and others, with buttons and screens. Its server for agents is called experimental |
| [Renode](https://github.com/renode/renode) 1.17.1 | free, MIT | runs the same file that you flash, on simulated ARM, RISC-V and other chips [6] |
| [pytest-embedded](https://github.com/espressif/pytest-embedded) | free, MIT | by Espressif: one test in Python for the real board, QEMU or Wokwi [7] |

### 6 and 7. Documents and measurements

| Tool | Know before you start |
|---|---|
| [Espressif's documents](../ai-toolbox/README.md#espressif-docs-mcp) | needs a sign-in; your questions go to Espressif |
| [Nordic's server](../ai-toolbox/README.md#nordic-mcp) | needs an account |
| [Saleae's server](../ai-toolbox/README.md#saleae-mcp), [sigrok-mcp-server](../ai-toolbox/README.md#sigrok-mcp-server) | the first for Saleae's analysers, the second for cheap ones. [Which analyser](../../lab-tools/measuring/oscilloscope-logic-analyser.md) |

## When the answer changes

- **Somebody measures a motor controller whose firmware an AI wrote:** speed, current and stop, on a bench. This page can then say more.
- **A maker's server gets an independent test:** it may become better than the free terminal.
- **Agents stop at electrical limits by themselves.** Today they are not reliable there [4].

## Looked at and left out

| Tool | Why |
|---|---|
| Embedder, Bootloop | commercial agents for firmware, named in other sources; not read |
| Writing whole drivers from a PDF | only makers' claims were found |
| A thesis on AI for motor control [5] | its public page tells how code is made and reviewed, and gives no result on a motor |

## Sources

1. [IoT-SkillsBench: Skilled AI Agents for Embedded and IoT Systems Development](https://arxiv.org/html/2603.19583v1), table 1; the sums over three platforms are ours, accessed 2026-12-25
2. [Embedded Arena, abstract](https://arxiv.org/abs/2606.16190), accessed 2026-12-25
3. [Closed-loop evaluation of LLM agents for embedded software development](https://arxiv.org/html/2610.11447v1), accessed 2026-12-25
4. [ElecSafety, abstract](https://arxiv.org/abs/2610.06905), accessed 2026-12-25
5. [R. Carigiet, OST: AI-Assisted Programming of Electric Motor Control Systems](https://www.ost.ch/files/daten/abstracts/pdf/423dcbe3-0e10-4319-b2e9-6576d64f3b73.pdf), 2026, summary only, accessed 2026-12-25
6. [Renode: README and LICENSE](https://github.com/renode/renode), accessed 2026-12-25
7. [pytest-embedded: README and LICENSE](https://github.com/espressif/pytest-embedded), accessed 2026-12-25
