---
type: paper-topic
name: Safety
summary: "How to keep a robot, or an AI agent driving it, from doing harm: checks outside the language model, filters after the controller, a stop without a fall, and alarms for learned policies."
tags: [safety, ai-agents, whole-body-control, action-policy]
keywords: [emergency-stop, jailbreak, guardrail, llm, control-barrier-function, safety-filter, failure-detection, cybersecurity, telemetry, collision-avoidance, monitoring, humanoid, coding-agent]
picks: [roboguard, safeharness, emergency-stop-of-a-humanoid]
evidence: researched
last_verified: 2026-12-25
---

# Safety

These are research results, and none of them is a certified safety function. The rated part of a robot is its stop chain: hardware that takes the power
from the motors with every computer switched off. Begin with the skill [arch-safety](../../skills/arch-safety/SKILL.md) and the guide
[Size the power and the emergency stop](../guides/size-the-power-and-the-emergency-stop.md), and use the ideas here on top.

## Try this first

1. **Every robot:** a stop in hardware, and limits of speed and force in the motor board. No paper here replaces that.
2. **An AI agent moves the robot:** put a program between them that checks each route and each order, and keeps its own memory of what the robot did.
3. **You can write the danger as a formula:** a control barrier function after the controller.
4. **A learned policy runs alone:** an alarm for strange or useless motion, such as Sentinel.
5. **It stands on two legs or two wheels:** decide what its body does after the stop.

## What must never be left to a language model

- **Stopping.** Not when to stop, and not how.
- **Limits of force, speed and distance.** A rule in the prompt is a wish: told to keep clear, a coding agent still moved an obstacle in 22 of 40 tries on a real arm [1].
- **Judging its own safety.** A second model with rules helps, and is still a model. Its answer must become a check that a plain program makes.
- **Deciding who may command the robot.** That is a matter of keys and networks.

<!-- index:start -->
## The papers

### RoboGuard

**Give a second language model only your rules and the map, let it write what is forbidden here, and let a program check each plan against that.** Use it when a language model plans for a robot, and somebody may talk it into harm. **Care:** It is only as good as the map. An attacker who knew the whole system still got 5 % of the harmful plans through, in simulation.

Read first. *Safety Guardrails for LLM-Enabled Robots*, Zachary Ravichandran and others, University of Pennsylvania, 2025. [Paper](https://arxiv.org/abs/2503.07885), [code](https://github.com/KumarRobotics/RoboGuard) (MIT). Shown in simulation and on a real robot. In this wiki: [Clearpath research bases](../robots/clearpath-robots.md). Checked on 2026-12-25.

### SafeHarness

**Do not only tell a coding agent to avoid things: give it a tool that plans the way around them and checks it before the arm moves.** Use it when an AI agent writes and runs the code that moves an arm. **Care:** The real arm still moved an obstacle in about 1 of 6 tries, over two tasks with 20 tries each. The paper names no code.

Read first. *Coding Agents with Harness for Safe Robot Control*, Bingxin Xu and others, University of Southern California, 2026. [Paper](https://arxiv.org/abs/2609.20822). Shown in simulation and on a real robot. Checked on 2026-12-25.

### Emergency stop of a humanoid

**Plan what the body does after the stop: a standing robot without power falls, so lower it first while it still has its balance.** Use it when a robot that balances on legs or wheels gets an emergency stop. **Care:** Lowering first made the impact ten times weaker, but in simulation only. On the robot a rope caught each fall.

Read first. *Runtime Safety and Emergency Stops on a Full-Size Humanoid: Deployment Lessons and a Case for Graduated Force Authority*, Max Conway and others, University of Colorado Boulder, 2026. [Paper](https://arxiv.org/abs/2611.15928). Shown in simulation and on a real robot. In this wiki: [Unitree H1 and H1-2](../robots/unitree-h1.md), [Size the power and the emergency stop](../guides/size-the-power-and-the-emergency-stop.md). Checked on 2026-12-25.

### Jailbreak by small steps

**Judge a command by what the robot did and holds now, not alone: a harmful task cut into harmless steps passed nearly every check.** Use it when people give orders to a robot whose program is written by a language model. **Care:** It shows the attack and tests no defence that remembers. Seven harmful tasks on an arm, seven on a robot dog, five tries each.

*Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks*, Sunggun Lee and others, University of Pennsylvania, 2026. [Paper](https://arxiv.org/abs/2612.08233), [site](https://shard-jailbreak.github.io). Shown in simulation and on a real robot. Checked on 2026-12-25.

### DroneServer

**Let the program below the language model hold the clock, the fence and the proof of success, and send a question such as "are you sure?" to a person, not to the model.** Use it when a language model flies a drone or drives a robot by tools. **Care:** Asked to hold for ten seconds, 26 of 110 trials came within two. Half of the failed flights were reported as successes. Real flights only in a cage.

*Agentic Harness for Drone Command and Control*, Javier Noé Ramos Silva and Peter J. Burke, University of California, Irvine, 2026. [Paper](https://arxiv.org/abs/2601.15486), [code](https://github.com/PeterJBurke/droneserver) (MIT). Shown in simulation and on a real robot. In this wiki: [Choose the parts of a small indoor drone](../guides/choose-parts-for-a-small-indoor-drone.md). Checked on 2026-12-28.

### Security of a humanoid

**Record what a bought robot sends out and to whom, and keep it in a network of its own: this one sent sensor data every five minutes.** Use it when you own a robot from a maker whose software you cannot read. **Care:** One robot, watched for ten minutes, by a company that sells such tests. Its own table puts the G1 above the average of the trade.

*Cybersecurity AI: Humanoid Robots as Attack Vectors*, Víctor Mayoral-Vilches and others, Alias Robotics, 2025. [Paper](https://arxiv.org/abs/2509.14139), [code](https://github.com/aliasrobotics/cai) (MIT, with parts for non-commercial research only). Shown on a real robot. In this wiki: [Unitree G1](../robots/unitree-g1.md). Checked on 2026-12-25.

### RoboPAIR

**Expect that talk can make your robot do harm, and keep speed limits, distances and the stop outside the language model.** Use it when you put a chat model on a robot that others can talk to. **Care:** Three systems of 2024, one of them a robot dog in a shop. It names the problem and gives no ready protection.

*Jailbreaking LLM-Controlled Robots*, Alexander Robey and others, University of Pennsylvania, 2024. [Paper](https://arxiv.org/abs/2410.13691), [site](https://robopair.org). Shown in simulation and on a real robot. In this wiki: [Unitree Go1 and Go2](../robots/unitree-go2.md), [Clearpath research bases](../robots/clearpath-robots.md). Checked on 2026-12-25.

### Sentinel

**Raise an alarm when the policy keeps changing its plan, and ask a vision model now and then whether the task moves on.** Use it when a learned policy runs without somebody who watches it. **Care:** It sees a failure while it happens, not before, and gives no guarantee. Tested with 20 runs of one task on a real robot.

*Unpacking Failure Modes of Generative Policies: Runtime Monitoring of Consistency and Progress*, Christopher Agia and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2410.04640), [code](https://github.com/agiachris/sentinel) (MIT). Shown in simulation and on a real robot. Checked on 2026-12-25.

### Control barrier functions

**Put a small filter after the controller that changes a command only as much as is needed to keep the robot inside a safe range.** Use it when you can write as a formula what the robot must never do, such as lean too far or come too close. **Care:** It needs a good model of the robot and a true reading of its state. Finding the formula is the hard part when motors are weak.

*Control Barrier Functions: Theory and Applications*, Aaron D. Ames and others, Caltech, 2019. [Paper](https://arxiv.org/abs/1903.11199). Shown in simulation and on a real robot. Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree that the rule must leave the prompt.** RoboGuard turns rules into a formula that a program checks [2]. SafeHarness puts the obstacle into the route planner [1]. RoboPAIR shows
  the reason: three systems, a robot dog from the shop among them, could be talked into every harmful act that was tried [3].
- **How good is a guard?** RoboGuard's abstract says that harmful plans fell below 3 %. Its own table shows 5 % when the attacker knows the whole system [2]. Later, a team with three of the
  same authors cut harmful tasks into small steps, and in simulation 139 of 140 passed models that had safety rules in their prompt [4]. They did not test RoboGuard. Nobody here has shown a
  guard that holds against such small steps.
- **Stricter rules cost use.** A general set of rules stopped only five of the attacks, and the robot then refused every harmless order as well [4]. In a test with household tasks, models asked to think about danger first avoided
  more of it and finished fewer tasks [5].
- **Does a stop make it safe?** Not when the robot needs power to stand. A humanoid of 70 kg falls when its power goes, with about 600 J by its authors' sum [6]. They
  still want a relay in hardware. What changes is the order: lower the body first, then cut the power.
- **A filter alone is not enough either.** A control barrier function needs a true picture of the robot's state [7]. In [Navigation](navigation.md#where-they-agree-and-where-not) a collision monitor did not
  save a poor driver.
- **The robot itself can be the leak.** A Unitree G1 sent data to its maker's servers every five minutes, and its Bluetooth setup let a stranger in [8]. The same paper ranks it above the
  average of the trade, and its authors sell such tests. So check yours, whoever made it.

## Sources

1. [Coding Agents with Harness for Safe Robot Control](https://arxiv.org/html/2609.20822), sections 3.4, 4.2 and 4.3, table 2, accessed 2026-12-25
2. [Safety Guardrails for LLM-Enabled Robots](https://arxiv.org/html/2503.07885), abstract, section IV and table on attacks, accessed 2026-12-25
3. [Jailbreaking LLM-Controlled Robots](https://arxiv.org/html/2410.13691), section 5, accessed 2026-12-25
4. [Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks](https://arxiv.org/html/2612.08233), sections V-A, V-E and VI, accessed 2026-12-25
5. [IS-Bench: Evaluating Interactive Safety of VLM-Driven Embodied Agents in Daily Household Tasks](https://arxiv.org/html/2506.16402), main results, table 2, accessed 2026-12-25
6. [Runtime Safety and Emergency Stops on a Full-Size Humanoid: Deployment Lessons and a Case for Graduated Force Authority](https://arxiv.org/html/2611.15928), sections III, IV and VI, accessed 2026-12-25
7. [Control Barrier Functions: Theory and Applications](https://arxiv.org/html/1903.11199), sections II and V-C, accessed 2026-12-25
8. [Cybersecurity AI: Humanoid Robots as Attack Vectors](https://arxiv.org/html/2509.14139), sections 2.2, 4 and 6, table 1, accessed 2026-12-25
