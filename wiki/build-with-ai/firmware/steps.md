---
type: ai-steps
name: "Write firmware with AI: the steps"
summary: How to get from a pin table to a motor that runs and stops with an AI agent, in nine steps, with a safe first power-on, four tests of the stop, the rules to give the agent and the faults to look for.
tags: [ai-agents, safety, esp32, stm32, arduino]
keywords: [firmware, first-power-on, current-limit, watchdog, command-timeout, emergency-stop, flashing, pin-table, unit-test, serial, efuse]
job: firmware
evidence: researched
last_verified: 2026-12-25
---

# Write firmware with AI: the steps

From a table of pins to a motor that runs, and that stops. Which tool to take is on [the page before](README.md). Read on 2026-12-25. Lines without a number are the
wiki's own advice, or come from its skills, which were read in the sources and not run.

## Nine steps

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. The brief | asks for what is missing | give the exact board and chip, the pins, the voltages, the largest current, the datasheets; say what "safe" means for each motor: off, or held | each pin has one job, and each number a source |
| 2. The stop first | writes: outputs off at the start, a time limit for commands, the watchdog. No motion yet | put a resistor on each enable line of the drivers that holds it off | the drivers stay off while the board starts, resets and is flashed |
| 3. Build | fixes the versions of tools and libraries, and builds without new warnings | read the list of versions | a fresh copy builds with one command |
| 4. Test without the board | runs the logic on the computer or a simulated board | plant a fault, such as a swapped sign | the test finds it |
| 5. Flash | flashes, and reads the number of the build back | **switch the motor supply off first** | the board says the new number |
| 6. The signals | makes them, one after the other | measure PWM, direction and enable with a [scope or a logic analyser](../../lab-tools/measuring/oscilloscope-logic-analyser.md) | they are what the datasheet of the driver asks for |
| 7. First motion | asks before every command | hold the switch; see [below](#the-first-power-on) | it turns the right way, slowly, and the encoder counts the same way |
| 8. Test the stop | notes the times | do the four tests [below](#four-tests-of-the-stop) | the motor stops in time, each time |
| 9. More load, and a second reader | raises one limit at a time; another agent reads the changes without the first one's conversation | watch current and heat | nothing gets too hot, and each finding is answered |

The skills go through these steps with commands: [boards, building and the watchdog](../../../skills/fw-mcu/SKILL.md),
[tasks and micro-ROS](../../../skills/fw-rtos-micro-ros/SKILL.md), and [the line to the computer](../../../skills/fw-serial-can/SKILL.md).

## The first power-on

**A person does this. The agent waits.**

1. **One motor, held by its body, with nothing on its shaft.** For a robot: wheels off the ground, arm on a rest. Glasses on, no gloves.
   [What the table needs](../../lab-tools/sets/test-a-motor/README.md).
2. **The motor has a supply of its own,** with a switch that you can reach without looking.
3. **Set the current limit twice:** low on the [bench supply](../../lab-tools/measuring/dc-power-supply.md), and in the driver. Set it before you connect.
4. **Power for the logic first, motor power second.** Does the motor move or hum now, without a command? Switch off, and go back to step 2 of the table.
5. **A small command for a short time.** Then stop, touch nothing, and read the current.
6. **Then raise one thing at a time.** A motor that brakes gives current back, which most bench supplies cannot take:
   [use the battery with a fuse](../../lab-tools/measuring/dc-power-supply.md#traps) for that.

**The time limit and the watchdog are no emergency stop.** They sit in the same chip that may fail. The [button](../../guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop)
cuts the power without any program.

## Four tests of the stop

Low speed, wheels off the ground, hand on the switch. Do them again after every change of the control code.

| Test | What must happen |
|---|---|
| Stop the program on the computer | the motor stops within the time limit |
| Pull the cable to the computer | the same, and it does not start again by itself when the cable is back |
| Let the main loop hang on purpose | the watchdog restarts the board, and the motors stay off |
| Reset the board while the motor turns | the driver is off during the start |

How the two guards work together, with a skeleton in C: [command watchdog](../../../skills/fw-mcu/references/command-watchdog.md).

## Rules to give the agent

- **It never flashes, erases or stops the chip while the motors have power.** It asks, and waits for the answer.
- It may not raise a current limit, a time limit or a speed limit, and may not switch the watchdog off, so that a test passes.
- Names of registers, pins and settings come from the datasheet or from files in the project. It names the page or the file.
- It uses the one serial port that you named, and reads it for a limited time, so that it does not wait for ever.
- **It never writes eFuses or protection bits.** On an ESP32 a burnt eFuse cannot be set back [4].
- It says for each result: seen on the board, seen in a simulation, or only built.

## Faults to look for

| Look for | What happened |
|---|---|
| it builds, and does the wrong thing | on ESP-IDF, 11 of 42 programs were built and then behaved wrongly at the first try; only 5 were not built at all [1] |
| invented settings | an agent used Kconfig names that do not exist, and the build broke. A script that looks each name up in the project stopped it [2] |
| a file with the wrong name | Zephyr silently ignores an overlay whose name it does not expect [2] |
| a device name that fits nothing | "add SPI flash to this board" gave an overlay that looked right and matched no driver, until the agent got the three files it had to follow [2] |
| rules that the agent wrote for itself | they repeated its wrong ideas about the chip, and on Zephyr made the results worse [1] |
| a value close to the limit | models judged badly whether a connection is safe when it was near the limit, or when a fact was missing; a right answer often had a wrong reason [3] |

More, with cause and cure: [traps of firmware](../../../skills/fw-mcu/SKILL.md#traps).

## Sources

1. [IoT-SkillsBench](https://arxiv.org/html/2603.19583v1), table 1, accessed 2026-12-25
2. [Errata Hunter: Embedded firmware development with Claude Code](https://dev.to/erratahunter/embedded-firmware-development-with-claude-code-devicetree-kconfig-and-debugging-4jl7), one engineer's report from his work, accessed 2026-12-25
3. [ElecSafety, abstract](https://arxiv.org/abs/2610.06905), accessed 2026-12-25
4. [Espressif: eFuse manager of the ESP32-S3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/efuse.html), accessed 2026-12-25
