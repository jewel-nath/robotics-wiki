---
type: paper-topic
name: Language
summary: "What a language model may do on a robot: write programs from your functions, order steps, ask when unsure, help to choose parts, and what it must never decide alone."
tags: [ai-agents, ros2, python, robot-models, benchmark, safety]
keywords: [llm, language-model, coding-agent, mcp, behavior-tree, task-planning, pddl, code-generation, rosbag, uncertainty, feedback, skills, prompt, robot-design, vision-language-model]
picks: [contract-for-behavior-trees, code-as-policies, cap-x]
evidence: researched
last_verified: 2026-12-25
---

# Language

A language model knows much about tasks and nothing about your robot's limits. These papers give it a list of functions, tell it what happened, and check what it writes.
The tools for it are in [Robot software with AI](../build-with-ai/robot-software/README.md).

## Try this first

1. **Write the robot's skills down first,** each with its arguments and limits, and let the agent read them over MCP. Refuse any plan that names something else.
2. **Give few functions with clear names,** and make them as large as the task allows: pick up, not move joint 3.
3. **Tell the model after each step what happened, in words.** That helped in Inner Monologue and in CaP-X.
4. **Run it in simulation, then with a person at the stop.**

## What must never be left to a language model

- **The emergency stop, the limits of force and speed, and the distance to people.** They belong in hardware and in firmware that works when the computer is off.
- **The last check of its own plan.** Another program must check it, with rules that nobody can talk to.
- **The decision that somebody is allowed to give an order.** Talk is not a key.

The skill [arch-safety](../../skills/arch-safety/SKILL.md) says how to build these layers, and [Safety](safety.md) has the papers that show why.

<!-- index:start -->
## The papers

### Contract for behavior trees

**Let the agent ask the robot over MCP which skills it has, and let the robot check the behavior tree before it runs.** Use it when an AI agent writes missions for a robot with Nav2 or behavior trees. **Care:** The check finds bad form, not a bad idea: the models refused only 50 to 70 % of the orders that could not be done.

Read first. *Contract-Grounded Behavior Tree Synthesis via Coding Agents*, Jonathan Salfity and others, University of Texas at Austin, 2026. [Paper](https://arxiv.org/abs/2607.12220). Shown in simulation and on a real robot. In this wiki: [BehaviorTree.CPP](../software/navigation/behaviortree-cpp.md), [Nav2](../software/navigation/nav2.md), [Write robot software with AI](../build-with-ai/robot-software/README.md). Checked on 2026-12-25.

### Code as Policies

**Give the model a short list of your own functions with examples, and let it write the program that calls them.** Use it when people tell a robot in words what to do, and it already can see, reach and grip. **Care:** It can only do what the functions can. Nothing tells you beforehand whether the program is right, so check it before it runs.

Read first. *Code as Policies: Language Model Programs for Embodied Control*, Jacky Liang and others, Google, 2022. [Paper](https://arxiv.org/abs/2209.07753). Shown in simulation and on a real robot. Checked on 2026-12-25.

### CaP-X

**After each step tell the coding agent in words what changed in the picture; the raw picture itself made its programs worse.** Use it when a coding agent steers an arm and must see whether the last step worked. **Care:** Mostly simulation. The more ready functions the agent got, the better it did; with basic ones none matched a person.

Read first. *CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation*, Letian Fu and others, NVIDIA and UC Berkeley, 2026. [Paper](https://arxiv.org/abs/2603.22435), [code](https://github.com/capgym/cap-x) (MIT). Shown in simulation and on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md), [Write robot software with AI](../build-with-ai/robot-software/README.md). Checked on 2026-12-25.

### OpenRUA

**Try a strong coding agent with only a terminal, ROS 2 and its documents before you build special tools for it.** Use it when you plan a framework so that an AI agent can use your robot. **Care:** Simulation only, and time stood still while the agent thought. Kitchen tasks in several steps worked in about 27 %.

*OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies*, Zhaoyang Chu and others, University College London, 2026. [Paper](https://arxiv.org/abs/2610.02459), [code](https://github.com/terminalworld/OpenRUA) (Apache-2.0). Shown only in simulation. In this wiki: [Write robot software with AI](../build-with-ai/robot-software/README.md). Checked on 2026-12-25.

### Language models for robot design

**Ask the model for the formulas and limits, check them yourself, and let a solver choose the parts; do not let it pick them.** Use it when an AI agent chooses motors, battery and frame for a new robot. **Care:** Two small robots, chosen from parts lists only. An expert with other assumptions kept only 7 of its 34 designs.

*Large Language Models for Model-Based Robot Design*, Andrew Wilhelm and others, Cornell University, 2026. [Paper](https://arxiv.org/abs/2609.33423). Shown only in simulation. Checked on 2026-12-25.

### ROSBag MCP Server

**Give the agent few tools with clear names and few arguments: the more that looked alike, the more often it called the wrong one.** Use it when you write an MCP server for a robot, or want an agent to read recorded data. **Care:** Ten questions on one kind of data. Small models failed where two large ones solved all.

*ROSBag MCP Server: Analyzing Robot Data with LLMs for Agentic Embodied AI Applications*, Lei Fu and others, Zurich University of Applied Sciences, 2025. [Paper](https://arxiv.org/abs/2511.03497), [code](https://github.com/binabik-ai/mcp-rosbags) (Apache-2.0). Shown on a real robot. In this wiki: [Write robot software with AI](../build-with-ai/robot-software/README.md). Checked on 2026-12-25.

### KnowNo

**Let the model choose among a few next steps, and let the robot ask a person whenever more than one stays likely.** Use it when orders can be meant in two ways, such as "put the bowl in the microwave" with two bowls. **Care:** You need some hundred labelled examples and a model that shows its probabilities. The promise covers the plan, not the grip.

*Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners*, Allen Z. Ren and others, Princeton University and Google DeepMind, 2023. [Paper](https://arxiv.org/abs/2307.01928). Shown in simulation and on a real robot. Checked on 2026-12-25.

### LLM+P

**Let the language model only translate the task into a planning language, and let an exact old planner find the steps.** Use it when the order of many steps matters, and you can write down what each action needs and does. **Care:** It needs a solved example of the same kind. On two of seven puzzles it still solved 20 % or fewer. The code has no licence.

*LLM+P: Empowering Large Language Models with Optimal Planning Proficiency*, Bo Liu and others, University of Texas at Austin, 2023. [Paper](https://arxiv.org/abs/2304.11477), [code](https://github.com/Cranial-XIX/llm-pddl) (no licence, so ask before you use it). Shown in simulation and on a real robot. Checked on 2026-12-25.

### Inner Monologue

**After each step write back to the model whether it worked and what the camera sees, so that it can try again.** Use it when a robot does a task of many steps and some of them fail. **Care:** On a table it went from 20 to 90 % on two tasks. In the kitchen a person described the scene, and the model at times ignored it.

*Inner Monologue: Embodied Reasoning through Planning with Language Models*, Wenlong Huang and others, Google, 2022. [Paper](https://arxiv.org/abs/2207.05608). Shown in simulation and on a real robot. Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree on the split.** The model says what to do, and ready functions do it. In CaP-X every step from basic to ready functions raised the result [1], and LLM+P goes
  furthest: the model only translates, and an exact planner thinks [2].
- **Do you need special tools for the agent?** OpenRUA gave a coding agent a terminal with ROS 2 and nothing else, and reports 99 % on the seven tasks of CaP-X, whose own agent
  had 68 % [3]. But its model is newer, and the two teams ran their own tests. In OpenRUA itself the result fell from 73 to 24 % with a smaller model. So a
  strong model needs fewer tools, and a small one needs more.
- **Pictures or words?** Giving the raw picture back after each step made programs worse, and a description of what changed made them better [1]. OpenRUA's agent looked at
  pictures and wrote its own programs to measure in them [3]. Try words first.
- **Knowing its limits is still weak.** Asked for things that the robot cannot do, two models refused only 50 to 70 % [4]. KnowNo has a cure for orders with two meanings, but needs some
  hundred examples, and it promises nothing about what the camera missed [5].
- **It must not choose your parts.** Asked straight for a drone or a small robot, a model gave 30 designs, and not one could be shown to work. Asked for the formulas, it
  helped, once a person had corrected them [6].
- **Six of the nine moved a real robot,** most with few tries. Read each number with its number of tasks.

## Sources

1. [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://arxiv.org/html/2603.22435), sections 3.1 to 3.3, figures 3 and 5, accessed 2026-12-25
2. [LLM+P: Empowering Large Language Models with Optimal Planning Proficiency](https://arxiv.org/html/2304.11477), sections III and V, table I, accessed 2026-12-25
3. [OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/html/2610.02459), abstract, sections 4.2, 4.6 and 5, accessed 2026-12-25
4. [Contract-Grounded Behavior Tree Synthesis via Coding Agents](https://arxiv.org/html/2607.12220), sections V-D to V-F and VI, accessed 2026-12-25
5. [Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://arxiv.org/html/2307.01928), sections 4 and 6, accessed 2026-12-25
6. [Large Language Models for Model-Based Robot Design](https://arxiv.org/html/2609.33423), sections IV and V, accessed 2026-12-25
