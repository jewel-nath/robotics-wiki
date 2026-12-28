---
type: paper-topic
name: Policies
summary: "How a robot goes from picture and words to motion: which policy to train first, how to test it fairly, what to do when it is slow, and which graphics card each one needs."
tags: [action-policy, vla, lerobot, so-101, nvidia-gpu, benchmark]
keywords: [imitation-learning, diffusion-policy, act, smolvla, pi0, action-chunking, latency, reinforcement-learning, demonstrations, checkpoint, evaluation, success-rate, fine-tuning, robot-learning]
picks: [testing-a-policy, diffusion-policy, smolvla]
evidence: researched
last_verified: 2026-12-25
---

# Policies

A policy is the network that turns what the camera sees into motion. The papers here agree on one thing above all: the recordings and the test decide
more than the kind of network. How to record is in [Collecting Data](data-collection.md); which policy fits your robot is in the guide
[Choose a robot learning policy](../guides/choose-a-robot-learning-policy.md).

## Try this first

1. **One task, some fifty good recordings:** train [ACT](../robot-learning/policies/act.md) first, because it is small and quick to see working. Go on to Diffusion
   Policy when people showed the task in several ways [1].
2. **The robot must follow words:** fine-tune SmolVLA, and test it against ACT on your own arm before you trust the difference.
3. **It must work nearly every time:** let the robot practise with your help, as in HIL-SERL. More recordings alone did not get there [2].
4. **Before any of them,** write down how you will test. Use the same start positions for each policy, and note how each try failed.

<!-- index:start -->
## The papers

### How to test a policy

**Fix the start positions, alternate the policies without telling the tester which one runs, and report tries, steps reached and kinds of failure.** Use it when you must decide which of two policies is better, or whether a change helped. **Care:** It gives no number of tries that is always enough. Its own examples use about 8 to 20 for each policy.

Read first. *Robot Learning as an Empirical Science: Best Practices for Policy Evaluation*, Hadas Kress-Gazit and others, Cornell University and Toyota Research Institute, 2024. [Paper](https://arxiv.org/abs/2409.09491). Shown on a real robot. Checked on 2026-12-25.

### Diffusion Policy

**Let the policy predict a short run of hand positions, not speeds, by removing noise, carry out about half of it, and look again.** Use it when people show the same task in several ways and a simple policy wavers between them. **Care:** Slower than simple networks: 0.1 s for one answer on a GeForce RTX 3080. With few demonstrations it is as poor as any imitation.

Read first. *Diffusion Policy: Visuomotor Policy Learning via Action Diffusion*, Cheng Chi and others, Columbia University, 2023. [Paper](https://arxiv.org/abs/2303.04137), [code](https://github.com/real-stanford/diffusion_policy) (MIT). Shown in simulation and on a real robot. In this wiki: [Diffusion Policy](../robot-learning/policies/diffusion-policy.md). Checked on 2026-12-25.

### SmolVLA

**Fine-tune a small open model on your own arm instead of a large one, and let it compute the next motion while the arm moves.** Use it when the robot must follow words, and you have one graphics card and a low-cost arm. **Care:** Trained before on one kind of arm only, the SO-100. On an SO-101 other people found it no better than ACT.

Read first. *SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics*, Mustafa Shukor and others, Hugging Face, 2025. [Paper](https://arxiv.org/abs/2506.01844), [code](https://github.com/huggingface/lerobot) (Apache-2.0), weights: Apache-2.0. Shown in simulation and on a real robot. In this wiki: [SmolVLA](../robot-learning/models/smolvla.md), [SO-101](../robots/so-101.md). Checked on 2026-12-25.

### VLA models on SO-101

**Run 20 tries of each task and note how each one failed: on this arm moving a pen worked, but picking by colour failed with all four models.** Use it when you choose a model for a low-cost arm and want to know what to expect. **Care:** Four table tasks on one arm, with 100 demonstrations for each. The best model, π0.5, reached 56 % on average.

*Benchmarking Vision-Language-Action Models on SO-101: Failure and Recovery Analysis*, Yi Yu and Xinchuan Qiu, Hiroshima University, 2026. [Paper](https://arxiv.org/abs/2606.08881). Shown on a real robot. In this wiki: [SO-101](../robots/so-101.md), [SmolVLA](../robot-learning/models/smolvla.md), [π0 family](../robot-learning/models/pi0.md), [ACT](../robot-learning/policies/act.md). Checked on 2026-12-25.

### vla.simd

**Run a small policy such as ACT on the robot's own processor: with a program made for it, a Raspberry Pi 5 plans 100 movements in 0.9 s, or 0.4 s with int8.** Use it when the robot has no graphics chip and shall work without a PC. **Care:** Diffusion Policy took 5 s and SmolVLA 8 s on the same board. Warm-up was tested for 90 s only, and int8 not in simulation.

*vla.simd: Efficient CPU Inference for Language-Conditioned Manipulation*, Khanh D. Nguyen and others, 2026. [Paper](https://arxiv.org/abs/2609.24274). Shown in simulation and on a real robot. In this wiki: [Choose a robot computer](../guides/choose-a-robot-computer.md), [ACT](../robot-learning/policies/act.md). Checked on 2026-12-28.

### Real-time chunking

**Compute the next run of motion while the last one still moves, and hold fixed the steps that will be over before the answer is ready.** Use it when a large model makes the robot stop or jerk between two runs of motion. **Care:** Works without new training, but only for diffusion and flow policies, and makes each answer slower. The open code is for a simulation.

*Real-Time Execution of Action Chunking Flow Policies*, Kevin Black and others, Physical Intelligence and UC Berkeley, 2025. [Paper](https://arxiv.org/abs/2506.07339), [code](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) (MIT). Shown in simulation and on a real robot. In this wiki: [π0 family](../robot-learning/models/pi0.md). Checked on 2026-12-25.

### HIL-SERL

**Let the robot practise the real task, take over with a 3D mouse when it goes wrong, and learn from both; help less as it improves.** Use it when one precise task, such as plugging in a part, must work nearly every time. **Care:** Each task is learned anew, in 1 to 2.5 hours for most, and needs a picture classifier that sees success. Long tasks were chained.

*Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning*, Jianlan Luo and others, UC Berkeley, 2024. [Paper](https://arxiv.org/abs/2410.21845), [code](https://github.com/rail-berkeley/hil-serl) (Apache-2.0). Shown on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md). Checked on 2026-12-25.

### ALOHA Unleashed

**Drop the slow half of the recordings before you train: with little data, a shirt was then hung in 55 % of the tries, not 30 %.** Use it when you have recordings of mixed quality for a hard task with two hands. **Care:** Good results took 3,000 to 8,700 demonstrations a task and 64 Google chips for 265 hours. One model does one task.

*ALOHA Unleashed: A Simple Recipe for Robot Dexterity*, Tony Z. Zhao and others, Google DeepMind, 2024. [Paper](https://arxiv.org/abs/2410.13126). Shown in simulation and on a real robot. In this wiki: [ALOHA and ALOHA 2](../robots/aloha.md). Checked on 2026-12-25.

### Robot Utility Models

**Record about 25 tries in each of 40 places, and let a vision model check the result, so that the robot goes back and tries again.** Use it when one job, such as opening a drawer, must work in homes that the robot has not seen. **Care:** The robot must already stand in front of the task. The checker let some failures pass, about 5 % on average.

*Robot Utility Models: General Policies for Zero-Shot Deployment in New Environments*, Haritheja Etukuru and others, New York University and Hello Robot, 2024. [Paper](https://arxiv.org/abs/2409.05865), [code](https://github.com/haritheja-e/robot-utility-models) (MIT). Shown on a real robot. In this wiki: [Hello Robot Stretch](../robots/hello-robot-stretch.md). Checked on 2026-12-25.

### What matters in demonstrations

**Add a wrist camera, shift the training pictures by a few pixels, and choose the checkpoint by trying it, not by its loss.** Use it when you train a first policy from recordings of people and do not know which setting to change. **Care:** Most comparisons are in simulation. The checkpoint with the lowest loss was 10 to 100 % worse than the best one.

*What Matters in Learning from Offline Human Demonstrations for Robot Manipulation*, Ajay Mandlekar and others, Stanford and UT Austin, 2021. [Paper](https://arxiv.org/abs/2108.03298), [code](https://github.com/ARISE-Initiative/robomimic) (MIT). Shown in simulation and on a real robot. In this wiki: [robomimic](../robot-learning/frameworks/robomimic.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Data before network.** With about 1,000 recordings from 40 places, four kinds of policy came out close together [3]. ALOHA Unleashed says the same
  in another way: with a quarter of the data, leaving out the slow half was worth 25 points [1].
- **SmolVLA against ACT is open.** Its makers report 78 % against 48 % on an SO-100, over three tasks [4]. Another team, on an SO-101 with four tasks and 20 tries
  each, got 33 % and 34 % [5]. The tasks differ, and SmolVLA learned all three at once in the first test. So neither number is yours.
- **Position or speed?** Diffusion Policy works better when it gives positions, and two older policies became worse with them [6]. Do not change both the policy and
  the kind of command at once.
- **Is imitation enough for tight parts?** In the test of HIL-SERL, a diffusion policy put a memory module into its slot in 27 % of the tries, and practice with a person's
  help reached 100 of 100 [2]. That is one lab, with a camera that knows when the task is done.
- **The loss does not choose.** The checkpoint with the lowest loss was 10 to 100 % worse than the best one [7]. Save several, and try them on the robot.

## Which computer it takes

As the authors report it; nobody here measured it.

| Paper | To train | To run |
|---|---|---|
| Diffusion Policy | | 0.1 s for one answer on a GeForce RTX 3080 [6] |
| SmolVLA | one graphics card for fine-tuning; the makers used four for the base model | a consumer graphics card, or a processor alone, they say, without a figure for it [4] |
| HIL-SERL | one RTX 4090 beside the robot, 1 to 2.5 hours for most tasks | the same computer [2] |
| Robot Utility Models | two A100, 24 to 48 hours | the processor of the robot [3] |
| ALOHA Unleashed | 64 chips of Google (TPU v5e), 265 hours | 0.043 s for one second of motion on an RTX 4090 [1] |
| Real-time chunking | nothing new | made for models such as π0, whose first step alone takes 46 ms on an RTX 4090 [8] |

## Sources

1. [ALOHA Unleashed: A Simple Recipe for Robot Dexterity](https://arxiv.org/html/2410.13126), sections 3.1, 4.1 and 4.3 and appendix A, accessed 2026-12-25
2. [Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning](https://arxiv.org/html/2410.21845), sections 4.1, 4.3 and 4.5, accessed 2026-12-25
3. [Robot Utility Models: General Policies for Zero-Shot Deployment in New Environments](https://arxiv.org/html/2409.05865), sections 2.3 and 3.2 to 3.6, accessed 2026-12-25
4. [SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics](https://arxiv.org/html/2506.01844), sections 4.1 to 4.5, tables 3 and 4, accessed 2026-12-25
5. [Benchmarking Vision-Language-Action Models on SO-101: Failure and Recovery Analysis](https://arxiv.org/html/2606.08881), table 3 and section 5, accessed 2026-12-25
6. [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/html/2303.04137), sections 3.4 and 4.2, accessed 2026-12-25
7. [What Matters in Learning from Offline Human Demonstrations for Robot Manipulation](https://arxiv.org/html/2108.03298), sections 4.3 to 4.5, accessed 2026-12-25
8. [Real-Time Execution of Action Chunking Flow Policies](https://arxiv.org/html/2506.07339), sections 2 and 6, accessed 2026-12-25
