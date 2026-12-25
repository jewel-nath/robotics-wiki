---
type: tool
name: WALL-OSS
summary: "X Square Robot's open 4B vision-language-action model from China, trained on more than 20 kinds of robot; version 0.5 is in LeRobot. Runs on one RTX 5090, trains on 48 GB. The code is Apache-2.0, but the cards of the weights name no licence, so ask before you sell anything with it."
tags: [vla, lerobot, bimanual]
keywords: [wall-oss, wall-x, wallx, wall-oss-0.5, x-square-robot, vision-language-action, qwen2.5-vl, flow-matching, fast-tokenizer, rtx-5090]
kind: model
area: learning
support:
license: Apache-2.0
weights_license: "not stated on the model cards; LeRobot's documentation says Apache-2.0"
links: {repo: "https://github.com/X-Square-Robot/wall-x", docs: "https://huggingface.co/docs/lerobot/wall_oss_05", site: "https://x2robot.com/en/oss"}
version: {tested: , latest: Wall-OSS-0.5, as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# WALL-OSS

A vision-language-action model by the company X Square Robot: a 3B model for pictures and words with a part for motion, 4B together [1]. **Licences:** the code is Apache-2.0 [2]. **The weights are unclear:** neither the makers' cards nor
LeRobot's copy name a licence [1][3], while LeRobot's documentation says Apache-2.0 [4]. **Last commit 2026-12-09**; version 0.5 is of May 2026 [2].

## When to use it

- **Use it** to compare with [π0.5](pi0.md) on your own robot when you have a large card. In their own tests on 15 tasks its makers count 60.5 % average progress of the task after fine-tuning, against 43.0 % for π0.5 and 33.4 % for [DreamZero](dreamzero.md) [5]. That is progress, not success.
- **Shown on real robots:** robots of its makers, 17 tasks without fine-tuning and 15 with it [5]. Others tested Wall-X, the name of its program, on an [SO-101](../../robots/so-101.md): see
  [the test](../../papers/policies.md#vla-models-on-so-101).
- **Take something else** for a product, until the licence is clear, and for a small card: [SmolVLA](smolvla.md) or [X-VLA](x-vla.md).

## Setup

| Need | By its makers |
|---|---|
| To train | one card with at least 48 GB [6] |
| To run | an RTX 5090 (32 GB): about 21 answers a second with three pictures of 224 pixels, 15 with 448, with their own fast program [5]. It takes about 8 to 12 GB of the card [7] |

```bash
pip install 'lerobot[wall_oss_05]'       # LeRobot 0.7.1 or newer: policy type wall_oss_05, checkpoint lerobot/wall-oss-0.5
```

## Traps

- **Two policy types:** `wall_oss_05` is for version 0.5, `wall_x` for the older weights [4]. They do not mix.
- **Fine-tune first.** LeRobot calls the checkpoint a base and warns against judging it before [4], although the makers advertise work without fine-tuning.
- **The older `wall_x` with FAST tokens runs code from the Hub;** since LeRobot 0.7.1 you must say `--policy.trust_remote_code=true`. Read the code first.

## Alternatives

[X-VLA](x-vla.md), [π0.5](pi0.md), [GR00T](gr00t.md), [SmolVLA](smolvla.md).

## Sources

1. [Hugging Face: x-square-robot/wall-oss-0.5 model card, no licence field](https://huggingface.co/x-square-robot/wall-oss-0.5), accessed 2026-12-25
2. [Wall-X repository: README, LICENSE, history](https://github.com/X-Square-Robot/wall-x), accessed 2026-12-25
3. [Hugging Face: lerobot/wall-oss-0.5, no licence field](https://huggingface.co/lerobot/wall-oss-0.5), accessed 2026-12-25
4. [LeRobot documentation: Wall-OSS-0.5](https://github.com/huggingface/lerobot/blob/main/docs/source/wall_oss_05.mdx), accessed 2026-12-25
5. [Wall-OSS-0.5 (arXiv 2605.30877)](https://arxiv.org/abs/2605.30877), accessed 2026-12-25
6. [Wall-X: workspace/README.md, training](https://github.com/X-Square-Robot/wall-x/blob/main/workspace/README.md), accessed 2026-12-25
7. [Wall-X: deployment on an RTX 5090](https://github.com/X-Square-Robot/wall-x/blob/main/workspace/rtx5090/DEPLOY.md), accessed 2026-12-25
