---
type: tool
name: Point trackers (TAPIR, TAPNext, CoTracker)
summary: "Networks that follow single points on any surface through a video, even cloth, rope or a drawer: Google DeepMind's TAPIR and TAPNext, Apache-2.0 with their weights, against Meta's CoTracker 3 and CoWTracker, which no product may use; what they are good for on a robot, and why they are still slow on a small Jetson."
tags: [computer-vision, action-policy, non-commercial]
keywords: [tapir, bootstapir, tapnext, tapnext++, tapnet, robotap, tap-vid, cotracker, cotracker3, cowtracker, point-tracking, tracking-any-point, optical-flow, visual-servoing, learning-from-video, k-track, deepmind, meta]
kind: model
area: perception
support:
license: Apache-2.0
weights_license: "TAPIR, BootsTAPIR, TAPNext and TAPNext++: Apache-2.0, products allowed. CoTracker 3 and CoWTracker: non-commercial only"
links: {repo: "https://github.com/google-deepmind/tapnet", docs: "https://github.com/google-deepmind/tapnet#readme", site: "https://tap-next-plus-plus.github.io"}
version: {tested: , latest: , as_of: 2026-12-29}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-29
---

# Point trackers

You mark a point on a picture, such as the corner of a towel, and the network says in every later picture where it is and whether something hides it. It needs no name, no mesh and no training for the thing.

## When to use it

- **To learn from videos:** the paths of points show what moved and how, whoever's hand did it. RoboTAP teaches a robot arm a task from a few demonstrations in this way [1].
- **To steer a hand by sight:** drive until the points on the thing stand where they stood in the demonstration.
- **Something else for** a whole object: a mask with [SAM 2](segment-anything.md), a pose with [FoundationPose](foundationpose.md), a fixed place with a [printed marker](../../software/perception/apriltag.md). Those are quicker or firmer. For a few strong corners on a slow computer the old Lucas-Kanade method in [OpenCV](../../software/perception/opencv.md) is enough.

| Model | A product? | Answers | Hits on RoboTAP |
|---|---|---|---|
| **BootsTAPIR**, online version | yes, Apache-2.0 [1] | after each picture | 69 % |
| **TAPNext** (2025) | yes, Apache-2.0 [1] | after each picture | 64 % |
| **TAPNext++** (2026) | yes, Apache-2.0 [1] | after each picture; finds a point again after it was hidden | 61 % |
| CoTracker 3 (October 2024) | **no,** CC BY-NC [2] | online version: after 8 pictures | 65 %, offline version [3] |
| CoWTracker 2 (December 2026) | **no,** research only [3] | for a whole video; 20 GB for 100 pictures | 74 % |

"Hits" is the average Jaccard, which counts place and visibility together, on real videos of robots; the first three as their makers give it, the others from the makers of CoWTracker 2, whose way of testing may differ a little.

**Speed.** On an Orin Nano CoTracker 3 online does 1.5 to 2 pictures a second at 480 lines, compiled with TensorRT, FP16. With a Kalman filter that guesses between, and the network on every tenth picture only, it is about 5, but then only 67 % of the points lie within 5 pixels, in place of 94 % [4]. TAPNext needs 5 ms for a picture with 256 points, CoTracker 3 about 80 ms, both on an H100, a server's card [5].
For TAPIR or TAPNext on a Jetson we found no measurement.

## Setup

```bash
git clone https://github.com/google-deepmind/tapnet && cd tapnet && pip install .
```

The repository links ready notebooks and a live demo with a camera; the makers got about 17 pictures a second of 480 × 480 on a Quadro RTX 4000 [1]. The weights come as files for PyTorch and JAX.

## Traps

- **CoTracker is in many robot papers, and in no product.** Code and weights are non-commercial. Whoever copies such a project inherits that.
- **"Online" is not "at once".** CoTracker 3 waits for eight pictures: at 30 a second that is a quarter of a second before it even starts (computed), too late for a hand that moves quickly.
- **A point on a smooth white face slides.** Mark corners, prints and edges.
- **Pixels are not metres.** Take the depth at the point from a [depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Alternatives

VGGT also follows points between pictures, with [its own terms](3d-from-pictures.md#licence-first).

## Sources

1. [Google DeepMind: tapnet, README with models, results and licence](https://github.com/google-deepmind/tapnet), accessed 2026-12-29
2. [CoTracker: README and licence](https://github.com/facebookresearch/co-tracker), accessed 2026-12-29
3. [CoWTracker 2: card with results and licence](https://huggingface.co/facebook/cowtracker2), accessed 2026-12-29
4. [K-Track, tables 1 to 3 (December 2025)](https://arxiv.org/abs/2512.10628), accessed 2026-12-29
5. [TAPNext, table 2](https://arxiv.org/abs/2504.05579), accessed 2026-12-29
