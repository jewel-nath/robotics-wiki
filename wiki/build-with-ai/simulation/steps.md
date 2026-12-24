---
type: ai-steps
name: "Simulate with AI: the steps"
summary: How to simulate a robot, a circuit or a part with an AI agent so that the result can be trusted, in nine steps, from one question to a measurement, with the rules to give the agent and the faults to look for.
tags: [ai-agents, mujoco, robot-models]
keywords: [simulation, limits, time-step, mesh, friction, mass, tipping, sim-to-real, planted-fault]
job: simulation
evidence: built
last_verified: 2026-12-23
---

# Simulate with AI: the steps

From one question to a measurement. Which simulator to take is on [the page before](README.md). Read on 2026-12-23.

## Nine steps

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Question | turns it into one number to compare | ask one thing: "does it tip when it brakes at 1 m/s²?" | the answer can be yes or no |
| 2. Numbers | takes masses, sizes and values from the CAD or the schematic | mark every guess as a guess | nothing was typed twice |
| 3. By hand | works out the simplest case on paper | check that sum | you know roughly what to expect |
| 4. Limits | writes them into the test before the first run | agree to them | they are in the file |
| 5. Small model | builds the simplest version and runs it | compare with step 3 | they agree, or you know why not |
| 6. A planted fault | swaps two motors, or doubles a mass | see that the test fails | the test can fail |
| 7. Doubt | halves the time step or the mesh; varies the parts and the friction | look at how far the answer moves | it moves less than your margin |
| 8. Second tester [2] | another agent gets the question, the numbers and the script | judge its findings | each is fixed or answered |
| 9. Reality | writes the measuring plan | build, measure, and put the difference back into the model | the next prediction is better |

## Rules to give the agent

- It may not move a limit to pass.
- It says for every number: measured, from a datasheet, computed or assumed.
- It never drives a real robot from a simulation session.
- It reports what the model leaves out.

## Faults to look for

| Look for | What happens |
|---|---|
| wrong masses | the model weighs something else than the robot, as in [six published models](tests.md#masses-in-published-robot-models) |
| hollow parts | a tray or a gripper closes up, because each shape is wrapped in a tight skin. Split it, and test that something still falls in |
| wheels that slide | a robot that drives without wheel physics proves nothing about its wheels |
| degrees and radians, metres and millimetres | the model loads, and moves in a strange way |
| two motors swapped | plant this fault once, and see that a test finds it |
| a sensor the real robot lacks | navigation works only in simulation |
| perfect parts | real resistors, printed holes and floors vary: run a hundred versions, as was done for [the audio board](tests.md#compared-with-the-real-thing) [1] |
| a test that cannot fail | it proves nothing |

The wiki's [MuJoCo traps](../../../skills/sim-mujoco/references/traps.md) and [sim-to-real skill](../../../skills/sim-to-real/SKILL.md) go
further.

## Sources

1. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), December 2026, accessed 2026-12-23
2. [Scientific Coding with LLMs: Evidence from Finite Element Analysis, abstract](https://arxiv.org/abs/2611.21176), accessed 2026-12-23
