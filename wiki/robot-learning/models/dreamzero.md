---
type: tool
name: DreamZero
summary: "NVIDIA's 14B model that foresees the video and the motion together and drives an arm through tasks it never saw. A look at what comes, not a tool for a workshop: it needs two data-centre cards. Code Apache-2.0, but the DROID weights forbid business use; the AgiBot weights are Apache-2.0."
tags: [vla, nvidia-gpu, non-commercial, bimanual]
keywords: [dreamzero, world-action-model, wam, world-model, nvidia, gear, video-model, wan2.1, droid, agibot-g1, yam, zero-shot, roboarena]
kind: model
area: learning
support:
license: Apache-2.0
weights_license: "DreamZero-DROID: non-commercial only (CC-BY-NC-4.0); DreamZero-AgiBot: commercial use allowed (Apache-2.0)"
links: {repo: "https://github.com/dreamzero0/dreamzero", docs: , site: "https://dreamzero0.github.io/"}
version: {tested: , latest: , as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# DreamZero

A "world action model" from NVIDIA's GEAR lab: built on the video model Wan2.1, it paints the next seconds and gives the motions that fit them [1]. **Licences differ, so look twice:** the code is
Apache-2.0 [1], the weights **DreamZero-DROID are CC-BY-NC-4.0** [2], and the weights DreamZero-AgiBot are Apache-2.0 [3]. **No releases;** last commit 2026-04-19 [1].

## When to use it

- **Use it** in a lab with data-centre cards, to see how far a model gets on tasks that nobody showed it.
- **Shown on:** the two-armed AgiBot G1, the DROID [Franka](../../robots/franka-panda.md), and a pair of YAM arms after 55 recordings, about 30 minutes. In their own tests on the AgiBot its authors
  did more than twice as well on new tasks and rooms as with GR00T N1.6 and π0.5 [4].
- **Take something else** for nearly every robot of one's own: [Cosmos 3 Edge](cosmos.md) is the small relative that runs on a Jetson Thor, [SmolVLA](smolvla.md) fits a home computer.
- **Others do not agree on how good it is.** The makers of [WALL-OSS](wall-oss.md) found the opposite in a test of their own with 15 tasks: 33.4 % progress for DreamZero, 43.0 % for π0.5 [5].

## Setup

| Need | By its makers |
|---|---|
| To run | at least two cards; tried on H100 and GB200. One answer takes about 3 s on H100 and 0.6 s on GB200 [1]. The "7 Hz" of the paper is with two GB200 and every speed-up [4] |
| To train | the script expects four cards and trains a small add-on (LoRA) by default; memory not stated [1] |
| Disk | weights about 45 GB, the ready DROID data about 131 GB [1] |

## Traps

- **The licence file in the repository speaks only for the code.** Read the card of the weights that you load.
- **`max_steps` is 10 in the training script,** a check and no training [1].
- **The three camera views must stand in the makers' order,** or what it learned before does not help [1].

## Alternatives

[Cosmos](cosmos.md), [π0.5](pi0.md), [GR00T](gr00t.md). How to read such claims: [World model](../../concepts/world-model.md).

## Sources

1. [DreamZero repository: README, LICENSE, history](https://github.com/dreamzero0/dreamzero), accessed 2026-12-25
2. [Hugging Face: GEAR-Dreams/DreamZero-DROID model card](https://huggingface.co/GEAR-Dreams/DreamZero-DROID), accessed 2026-12-25
3. [Hugging Face: GEAR-Dreams/DreamZero-AgiBot, licence field](https://huggingface.co/GEAR-Dreams/DreamZero-AgiBot), accessed 2026-12-25
4. [Ye et al., World Action Models are Zero-shot Policies (arXiv 2602.15922)](https://arxiv.org/abs/2602.15922), accessed 2026-12-25
5. [Wall-OSS-0.5 (arXiv 2605.30877), the table of the test after fine-tuning](https://arxiv.org/abs/2605.30877), accessed 2026-12-25
