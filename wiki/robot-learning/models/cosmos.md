---
type: tool
name: Cosmos
summary: "NVIDIA's open world models: they make video of what a robot will see, judge a scene in words, and act as a policy. Cosmos 3 Edge (4B) is the one a builder can run, on a Jetson Thor or a large card, and LeRobot fine-tunes it. Code and weights under OpenMDW-1.1, which allows products."
tags: [nvidia-gpu, jetson, lerobot, vla]
keywords: [cosmos, cosmos3, cosmos-3, nvidia, world-model, world-foundation-model, video-generation, synthetic-data, world-action-model, droid, dreamdojo, cosmos-reason, cosmos-transfer, jetson-thor, openmdw]
kind: model
area: learning
support:
license: OpenMDW-1.1
weights_license: "commercial use allowed (OpenMDW-1.1); the guard model that the generator loads is gated"
links: {repo: "https://github.com/nvidia/cosmos", docs: "https://github.com/nvidia/cosmos/blob/main/COOKBOOK.md", site: "https://research.nvidia.com/labs/cosmos-lab/cosmos3/"}
version: {tested: , latest: Cosmos 3, as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# Cosmos

A family of large [world models](../../concepts/world-model.md). Cosmos 3 (May 2026, Edge in July) joins two halves: one reads pictures and words and answers in words, the other makes video, sound
and robot motion [1]. **Licence:** OpenMDW-1.1 for code and models [1]. It lets you use, change and pass on everything, products included, if you keep the licence and the notices; whoever
sues over patents or copyright in the model loses the rights [2]. **Last commit 2026-12-22** [1].

| Model | Size | Runs on, by NVIDIA [1] |
|---|---|---|
| Cosmos3-Super | 64B | H200, B200, GB200: a data centre |
| Cosmos3-Nano | 16B | RTX Pro 6000 (96 GB), H100 |
| Cosmos3-Edge | 4B | Jetson AGX Orin and Thor, RTX Pro 6000 |

## When to use it

- **Use it** to make more training pictures out of few, to look at what a policy would do before the arm moves, or as a policy that foresees the video of its own motion.
- **Shown on:** `Cosmos3-Edge-Policy-DROID` and the same for Nano drive the DROID setup, a [Franka](../../robots/franka-panda.md) with a Robotiq gripper; other arms need fine-tuning. The base models know the motion
  formats of UR, WidowX 250, [UMI](../../robots/umi-gripper.md), AgiBot and others [3].
- **Take something else** for a first policy ([ACT](../policies/act.md)), on a card with 24 GB or less ([SmolVLA](smolvla.md)), or to measure how well a policy does: a video model
  [ranks policies, it does not measure them](../../papers/world-models.md).

## Setup

| Need | By its makers |
|---|---|
| Run Edge as a policy, 32 motions at once | Jetson AGX Thor 128 GB: 1.5 s, enough for 15 steps a second. Thor T4000, 64 GB: 2.2 s, a little too slow for 15, enough for 5. Thor T2000, 16 GB (announced, not sold before 2027): 5.2 s, only for 5 [4] |
| Run Edge on a PC card | an RTX Pro 6000 (96 GB): 1.7 s for one answer of 16 motions [4]. A card with 24 GB: not stated |
| Fine-tune | LeRobot's recipe for Nano uses 8 graphics cards [5]. Memory: not stated |

```bash
pip install 'lerobot[cosmos3,training]'       # LeRobot 0.7.1 or newer
# policy types: cosmos3_edge (1.4B of 4.6B numbers train) and cosmos3_nano (7.0B of 16.5B)
# start from a base model with: --policy.type=cosmos3_edge --policy.pretrained_path=lerobot/Cosmos3-Edge --policy.load_action_modules=false
```

## How an agent works with it

- **Making video** goes through the library `diffusers` (`Cosmos3OmniPipeline`). First ask for access to `nvidia/Cosmos-1.0-Guardrail` on Hugging Face; a login alone is not enough [1].
- **The cookbook** holds recipes that an agent can run, each marked with the size of the computer that it needs [1].

## Traps

- **The base models are not trained to move your robot.** Their motion part starts empty in LeRobot, so `load_action_modules=false` is needed for the first fine-tuning [5].
- **Do not trust the physics.** NVIDIA itself says that the output is neither exact simulation nor certified for safety [4].
- **Compare speeds only within one table.** NVIDIA's figures for the same board differ by a factor of four with the program and the settings [4].

## Alternatives

[DreamZero](dreamzero.md) moves an arm in the same way with 14B; [V-JEPA 2](v-jepa-2.md) foresees features. **DreamDojo** (NVIDIA, February 2026) learned from 44,000 hours of video of people
and shows a robot's future at 10 pictures a second, by its makers; code Apache-2.0, weights NVIDIA Open Model License, no commit since March 2026, computer not stated in its README [6][7].

## Sources

1. [Cosmos repository: README, LICENSE, COOKBOOK.md, history](https://github.com/nvidia/cosmos), accessed 2026-12-25
2. [OpenMDW-1.1, the text of the licence](https://openmdw.ai/license/1-1/), accessed 2026-12-25
3. [Hugging Face: nvidia/Cosmos3-Edge model card](https://huggingface.co/nvidia/Cosmos3-Edge), accessed 2026-12-25
4. [Hugging Face: nvidia/Cosmos3-Edge-Policy-DROID model card, with NVIDIA's timings](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID), accessed 2026-12-25
5. [LeRobot documentation: Cosmos3](https://github.com/huggingface/lerobot/blob/main/docs/source/cosmos3.mdx), accessed 2026-12-25
6. [DreamDojo repository: README, history](https://github.com/NVIDIA/DreamDojo), accessed 2026-12-25
7. [Hugging Face: nvidia/DreamDojo, licence field](https://huggingface.co/nvidia/DreamDojo), accessed 2026-12-25
