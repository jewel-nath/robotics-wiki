---
type: tool
name: X-VLA
summary: "A 0.9B vision-language-action model that learns a small set of numbers for each new robot and keeps the rest: a middle step between SmolVLA and pi0.5, in LeRobot, with code and weights under Apache-2.0. Fine-tuning takes a card with 24 to 40 GB."
tags: [vla, lerobot, bimanual]
keywords: [x-vla, xvla, vision-language-action, soft-prompt, flow-matching, florence-2, tsinghua, agilex, widowx, airbot, cloth-folding, lora, intel-arc]
kind: model
area: learning
support:
license: Apache-2.0
weights_license: "commercial use allowed (Apache-2.0)"
links: {repo: "https://github.com/2toinf/X-VLA", docs: "https://huggingface.co/docs/lerobot/xvla", site: "https://thu-air-dream.github.io/X-VLA/"}
version: {tested: , latest: X-VLA-0.9B, as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# X-VLA

One network for many robots. Each robot gets its own short row of learned numbers, a "soft prompt", and the large rest is shared; it learned from 290,000 recordings on seven robot platforms [1][2]. **Licences:** code
and weights Apache-2.0 [1][3], so a product may use both. **No releases;** last commit 2026-12-08 [1].

## When to use it

- **Use it** when [SmolVLA](smolvla.md) is too weak, you have two arms or an unusual one, and the Gemma terms of [π0.5](pi0.md) do not suit you.
- **Shown on real robots:** WidowX, a two-armed AgileX that folds cloth after 1,200 recordings, and an AIRBOT arm that it had not seen before [4]. LeRobot's makers ran it on real hardware with the network on another computer [5].
- **Take something else** for one task on one arm: [ACT](../policies/act.md) needs a card with 2 to 6 GB.

## Setup

| Need | What is known |
|---|---|
| To fine-tune | about 24 to 40 GB at batch 8, by LeRobot's rough table; 24 GB is tight even at batch 1 [6] |
| To run | not stated. It also runs on Intel cards (tried on an Arc Pro B60) [1] |
| The makers' first training | 64 A100 cards for about 4 days [4] |

```bash
pip install 'lerobot[xvla,training]'
lerobot-train --policy.path=lerobot/xvla-base --policy.dtype=bfloat16 --policy.action_mode=auto \
  --policy.freeze_vision_encoder=false --policy.freeze_language_encoder=false \
  --dataset.repo_id=$HF_USER/my_dataset --policy.repo_id=$HF_USER/my_xvla --steps=20000 --policy.device=cuda
```

## Traps

- **Do not freeze the seeing and reading part.** LeRobot advises against it for a new robot [2], although that would save memory.
- **Two camps of weights:** `2toINF/X-VLA-*` load with the authors' own code and `trust_remote_code=True`, `lerobot/xvla-*` with LeRobot. The authors measured about 1 % loss after they changed the format [1].
- **The success rates on the card are for simulations** and for the authors' own robots [1]. On your arm count 20 tries of your own.

## Alternatives

[SmolVLA](smolvla.md), [WALL-OSS](wall-oss.md), [π0.5](pi0.md), [GR00T](gr00t.md).

## Sources

1. [X-VLA repository: README, LICENSE, history](https://github.com/2toinf/X-VLA), accessed 2026-12-25
2. [LeRobot documentation: X-VLA](https://github.com/huggingface/lerobot/blob/main/docs/source/xvla.mdx), accessed 2026-12-25
3. [Hugging Face: lerobot/xvla-base and 2toINF/X-VLA-Pt, licence fields](https://huggingface.co/lerobot/xvla-base), accessed 2026-12-25
4. [X-VLA: Soft-Prompted Transformer as Scalable Cross-Embodiment Vision-Language-Action Model (arXiv 2510.10274)](https://arxiv.org/abs/2510.10274), accessed 2026-12-25
5. [LeRobot remote inference: policy support table](https://github.com/huggingface/lerobot/blob/main/src/lerobot/remote_inference/README.md), accessed 2026-12-25
6. [LeRobot documentation: compute hardware guide](https://github.com/huggingface/lerobot/blob/main/docs/source/hardware_guide.mdx), accessed 2026-12-25
