---
type: tool
name: V-JEPA 2
summary: "Meta's video model that foresees in features, not pictures. Its robot version, V-JEPA 2-AC, plans a Franka arm to a goal picture without training in that room, slowly: 16 s for each move on an RTX 4090. The video features (V-JEPA 2.1) are the part that most builders can use. Code MIT, encoder weights Apache-2.0."
tags: [computer-vision, nvidia-gpu, python]
keywords: [v-jepa-2, vjepa2, v-jepa-2-ac, v-jepa-2.1, jepa, world-model, meta, fair, video-encoder, features, goal-image, planning, franka, droid, vision-transformer]
kind: model
area: learning
support:
license: MIT
weights_license: "commercial use allowed: Apache-2.0 on the cards of the V-JEPA 2 encoders; the robot version has no card and comes under the repository's MIT"
links: {repo: "https://github.com/facebookresearch/vjepa2", docs: , site: "https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks"}
version: {tested: , latest: V-JEPA 2.1, as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# V-JEPA 2

A network from Meta that watched a great deal of video and learned to foresee what comes next, in features and not in pictures. Three things carry the name [1]:

| Part | What it is | Size |
|---|---|---|
| V-JEPA 2 | the video encoder | 300 million to 1 billion numbers |
| V-JEPA 2.1 (March 2026) | a newer encoder with finer features for each place in the picture | 80 million to 2 billion |
| V-JEPA 2-AC | a [world model](../../concepts/world-model.md) for an arm: what the encoder will see after this motion | on top of the 1 billion encoder |

**Licences:** code mostly MIT, a few files Apache-2.0 [1]; the encoders on Hugging Face Apache-2.0 [2]. The robot version is a plain download without a licence card of its own.
**No releases;** last commit 2026-03-23 [1].

## When to use it

- **Use the encoder** as the eye of your own network, when the task needs motion and not only a still picture.
- **Use V-JEPA 2-AC** to study planning towards a goal picture. **Shown on:** a Franka arm with one RGB camera. Its makers' table gives 100 % for reaching, 60 %
  for gripping a cup and 20 % for gripping a box, in the second of its two labs [1]. Over both labs a box was gripped in 25 %; [the paper's row](../../papers/world-models.md#v-jepa-2) says what it needed for that.
- **Take something else** for a job on your arm: [ACT](../policies/act.md) or [SmolVLA](smolvla.md) are quicker to teach and to run.

## Setup

| Need | What is known |
|---|---|
| To run the robot version | 16 s for each move on an RTX 4090, by the paper [3]. Memory: not stated |
| To train it on robot data | not stated; the makers' settings are for DROID, 256 pixels, 8 frames [1] |
| System | Python 3.12, a card with CUDA "strongly recommended". On macOS the video reader `decord` is missing [1] |

```bash
conda create -n vjepa2-312 python=3.12 && conda activate vjepa2-312
git clone https://github.com/facebookresearch/vjepa2 && cd vjepa2 && pip install .
python -c "import torch; e, p = torch.hub.load('facebookresearch/vjepa2', 'vjepa2_ac_vit_giant')"
```

## How an agent works with it

- **Look before you plan:** the notebook `energy_landscape_example.ipynb` shows for one recorded run which motion the model prefers [1]. If the lowest point is not near
  the true motion on your own recording, it will not plan on your robot either.
- **Encoders load through Hugging Face too:** `AutoModel.from_pretrained("facebook/vjepa2-vitl-fpc64-256")` [1].

## Traps

- **"Without training there" does not mean on any arm.** The robot part learned from [DROID](../datasets/droid.md), so from Franka arms seen from outside.
- **The demo script asks for weights that you download by hand** from `dl.fbaipublicfiles.com` [1].

## Alternatives

[Cosmos](cosmos.md) makes pictures and motions, [TD-MPC2](../policies/td-mpc2.md) learns from a reward. DINO-WM (code MIT, no commit since March 2025) shows the same idea in a small
form: see [World Models](../../papers/world-models.md#dino-wm).

<!-- papers:start -->
## Papers

- **[V-JEPA 2](../../papers/world-models.md#v-jepa-2),** 2025: Learn from ordinary video first, then add 62 hours of robot video, and let the arm search for the motion that leads to a goal picture.
- **[DINO-WM](../../papers/world-models.md#dino-wm),** 2024: Do not learn to see: take the features of a ready vision model, learn only how motion changes them, and plan towards a picture of the goal.
<!-- papers:end -->

## Sources

1. [V-JEPA 2 repository: README, LICENSE, history](https://github.com/facebookresearch/vjepa2), accessed 2026-12-25
2. [Hugging Face: facebook/vjepa2-vitg-fpc64-256, licence field](https://huggingface.co/facebook/vjepa2-vitg-fpc64-256), accessed 2026-12-25
3. [Assran et al., V-JEPA 2 (arXiv 2506.09985)](https://arxiv.org/abs/2506.09985), accessed 2026-12-25
