---
type: tool
name: 3D from several pictures
summary: "A folder of plain photos or a video becomes camera places and a 3D scene: COLMAP, which measures and is free for products, against networks such as VGGT, MapAnything, Depth Anything 3, MASt3R and Pi3, most of which forbid products; with memory, speed on a robot, and what Gaussian splatting is good for - a real room as the backdrop of a simulation, not as something to bump into."
tags: [slam, computer-vision, point-cloud, sim-to-real, nvidia-gpu, non-commercial]
keywords: [vggt, vggt-omega, vggt-slam, mapanything, map-anything, dust3r, mast3r, mast3r-slam, pi3, pi3x, depth-anything-3, colmap, pycolmap, glomap, structure-from-motion, sfm, photogrammetry, 3d-reconstruction, gaussian-splatting, 3dgs, gsplat, nerfstudio, splatfacto, nerf, 3dgut, nurec, real-to-sim, uncalibrated]
kind: model
area: perception
support:
license: Apache-2.0
weights_license: "MapAnything: the file named apache allows products, the default one does not. VGGT has a file for products on request; MASt3R, DUSt3R, Pi3 and VGGT-Omega are non-commercial"
links: {repo: "https://github.com/facebookresearch/map-anything", docs: "https://colmap.github.io/", site: "https://map-anything.github.io"}
version: {tested: , latest: 1.1.3, as_of: 2026-12-29}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-29
---

# 3D from several pictures

Walk round a thing or through a room with a phone. From the pictures alone, a program finds where each was taken and builds the scene in 3D. The old way matches corners and computes for minutes to hours (COLMAP). The new way
lets a network answer in one go, without calibration, in seconds.

The licence, version and links in the header are those of MapAnything, the network whose terms suit most builders, and of COLMAP's manual.

## When to use it

| You want | Take | Why |
|---|---|---|
| **Exact camera places** to train or to measure with, and time does not matter | [COLMAP](https://github.com/colmap/colmap) 4.2 | it computes and shows its error; free for products [14]. It wants many overlapping pictures with texture |
| A scene from few pictures, or where COLMAP finds nothing; metres wanted | MapAnything, the file `map-anything-apache` | takes what you know besides: lens, camera places, depth. Free for products [1] |
| The same on a small graphics card | Depth Anything 3 Base or Small | Apache-2.0, no metres [2] |
| **A robot that finds its way** | none of these: [Choose a SLAM system](../../guides/choose-a-slam-system.md) | the networks run at 3 to 8 pictures a second on strong chips and give no promise of scale |
| Obstacles to drive round | [nvblox](../../software/perception/nvblox.md) or [OctoMap](../../software/perception/octomap.md) with a depth camera | they know free space from unknown space |
| A room that looks real, as the backdrop of a simulation | COLMAP, then gsplat | [below](#gaussian-splatting) |
| One thing as a mesh to grasp | a scan or CAD: [FoundationPose](foundationpose.md) wants its mesh in metres | a network's scale is a guess |

What to take is our own judgement; we have not run them.

## Licence first

| Model | Weights: a product? | Good to know |
|---|---|---|
| **MapAnything** 1.1.3 (Meta) | **`map-anything-apache`: yes. `map-anything`, the default in many examples: no,** CC BY-NC [1] | gives metres |
| **Depth Anything 3** | Base, Small: yes. Giant, Nested: no, CC BY-NC; Large: [two labels](depth-from-pictures.md#traps) [2] | needs no lens data; takes camera places if you have them |
| **VGGT** (Meta, best paper of CVPR 2025) | `VGGT-1B-Commercial`: yes, after a form. `VGGT-1B`: no [3] | **read the forbidden uses:** military, and among work that can kill or injure also "transportation technologies, or heavy machinery" |
| VGGT-Omega (2026), its successor | no, research only [4] | access on request |
| DUSt3R, MASt3R, MASt3R-SLAM (Naver, Imperial College) | no, code and weights CC BY-NC-SA. The licences of the training pictures count too, one of them "very restrictive" in Naver's words [5] | DUSt3R started this field, and both are in many projects |
| Pi3, Pi3X | no, CC BY-NC says the README, although the card of Pi3 says BSD [6] | the code is BSD. Pi4 (November 2026), their successor, is CC BY-NC too, code and weights [6] |
| HunyuanWorld-Mirror (Tencent) | **not at all in the EU, the United Kingdom and South Korea** [7] | |
| COLMAP | yes, BSD. Parts that you build in have their own licences | GLOMAP, the quick variant, is closed since January 2026: it lives on as COLMAP's "global mapper" [14] |

## Memory and speed

| What | Measured | By |
|---|---|---|
| VGGT-Omega, 1; 100; 500 pictures of 624 × 416 | 6; 13; 43 GB on an A100 | its authors [4] |
| MapAnything, sparing memory, 2,000 pictures | 140 GB | its authors [1] |
| VGGT-SLAM 2.0: a map from a video, picture by picture | 8.4 pictures a second on an RTX 3090, a desktop card; **3.5 on a Jetson Thor** on a driving robot | its authors [8] |
| MASt3R-SLAM | 7.2 a second on the same RTX 3090 | the authors of VGGT-SLAM [8] |

VGGT-SLAM 2.0 was off by 4 cm on average in the small rooms of [TUM RGB-D](../datasets/tum-rgbd.md), without knowing the lens; MASt3R-SLAM by 6 cm so, and by 3 cm with the lens known [8]. We found no figure for an Orin.

## Setup

```bash
pip install pycolmap                                   # 4.2.1, from Python; or `conda install colmap`
git clone https://github.com/facebookresearch/map-anything && cd map-anything && pip install -e .
```

```python
from mapanything.models import MapAnything
model = MapAnything.from_pretrained("facebook/map-anything-apache").to("cuda")   # not "facebook/map-anything"
```

MapAnything and VGGT write their result in COLMAP's format, so gsplat does not care which one you took [1][3].

## Gaussian splatting

A splat is a cloud of millions of small coloured blobs, trained until it looks like your photos from every side. It draws a real room in real time, and it knows nothing about walls.

| Good for | Not for |
|---|---|
| the backdrop of a [simulation](../../guides/choose-a-simulator.md), so that a policy sees your kitchen and not a drawing | **collision.** In NVIDIA's own guide a cube falls straight through the splat; a hidden mesh beside it, aligned by hand, does the bumping [9] |
| showing a place on a web page | measuring, or a map for Nav2 |
| new camera angles for training pictures | a room that changes: each change means new photos and new training |

| Program | Licence | State on 2026-12-29 |
|---|---|---|
| [gsplat](https://github.com/nerfstudio-project/gsplat) | Apache-2.0 | alive, with NVIDIA's help. The pip version 1.5.3 is from July 2025; what its README praises is only in the repository [10] |
| [Nerfstudio](https://github.com/nerfstudio-project/nerfstudio), method `splatfacto` | Apache-2.0 | easiest start, but asleep: last release November 2024, last change July 2025. Takes about 6 GB on the card, the large version 12 GB [11] |
| [gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting), the original | **no product:** research and evaluation only | many tools are built on it and inherit that. Ask which code runs inside [12] |

**The way:** film slowly and all round; COLMAP for the camera places; train; look at it; build simple boxes or a mesh for the physics. In Isaac Sim, NVIDIA's 3DGRUT turns the file into USD [9]. We found no measured speed on a Jetson: train on a PC.

## Traps

- **White walls break it.** VGGT-SLAM 2.0 lost its map when a room showed only a plain wall [8]. COLMAP finds no corners there either, but it leaves such pictures out, and you see which.
- **It never says "I do not know".** A network gives a pretty scene for any pictures. Put a thing of known length into the scene and measure it in the result.
- **Up to a scale.** VGGT, MASt3R-SLAM and Depth Anything 3 without "metric" give the shape, not the size. MapAnything guesses metres. For a robot, fix the scale with a [printed marker](../../software/perception/apriltag.md).
- **Flat planes on an Orin.** VGGT compiled with TensorRT 10.3 of JetPack 6.2 ran without an error and gave nonsense. NVIDIA confirmed it, also with FP32 on an AGX Orin, and found it mended in 10.16, which comes with JetPack 7.2. On JetPack 6.2.2 it ran 10.16.1 beside the old one, with CUDA's compatibility package; the steps are in the thread [13]. Compare a compiled network with the uncompiled one before you trust it.
- **Things that move leave ghosts.** Film an empty room.
- **A film of a home shows how people live:** [What a robot may record in a home](../../guides/what-a-robot-may-record-in-a-home.md).

## Alternatives

- [RTAB-Map](../../software/perception/rtab-map.md) or [Open3D](../../software/perception/open3d.md) with a depth camera: true scale, less pretty, runs on the robot.
- One or two pictures only: [Depth from one or two pictures](depth-from-pictures.md). Points followed through a video: [point trackers](point-trackers.md).

## Sources

1. [MapAnything: README, models and licences](https://github.com/facebookresearch/map-anything), accessed 2026-12-29
2. [Depth Anything 3: model cards](https://github.com/ByteDance-Seed/Depth-Anything-3#-model-cards), accessed 2026-12-29
3. [VGGT: README](https://github.com/facebookresearch/vggt) and [licence with its forbidden uses](https://github.com/facebookresearch/vggt/blob/main/LICENSE.txt), accessed 2026-12-29
4. [VGGT-Omega: README, memory and licence](https://github.com/facebookresearch/vggt-omega), accessed 2026-12-29
5. [MASt3R: README](https://github.com/naver/mast3r), [DUSt3R: licence](https://github.com/naver/dust3r) and [MASt3R-SLAM: licence](https://github.com/rmurai0610/MASt3R-SLAM), accessed 2026-12-29
6. [Pi3: README](https://github.com/yyfz/Pi3), [card of Pi3](https://huggingface.co/yyfz233/Pi3) and [Pi4: README](https://github.com/yyfz/Pi4), accessed 2026-12-29
7. [HunyuanWorld-Mirror: licence](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/main/License.txt), accessed 2026-12-29
8. [VGGT-SLAM 2.0, table I and sections V.F and VI](https://arxiv.org/abs/2601.19887), accessed 2026-12-29
9. [NVIDIA: a world of splats in Isaac Sim (2025-12-17)](https://developer.nvidia.com/blog/simulate-robotic-environments-faster-with-nvidia-isaac-sim-and-world-labs-marble/), accessed 2026-12-29
10. [gsplat: README](https://github.com/nerfstudio-project/gsplat) and [releases on PyPI](https://pypi.org/project/gsplat/), accessed 2026-12-29
11. [Nerfstudio docs: Splatfacto](https://docs.nerf.studio/nerfology/methods/splat.html) and [releases on PyPI](https://pypi.org/project/nerfstudio/), accessed 2026-12-29
12. [gaussian-splatting: licence](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/LICENSE.md), accessed 2026-12-29
13. [NVIDIA forum: VGGT gives distorted output on an Orin NX (April 2026)](https://forums.developer.nvidia.com/t/tensorrt-engine-produces-distorted-outputs-on-jetson-orin-nx-jetpack-6-2-ampere-but-matches-onnx-on-dgx-spark-jetpack-7-0-grace-blackwell/366014) and [the first report, with the flat planes](https://forums.developer.nvidia.com/t/365536), accessed 2026-12-29
14. [COLMAP: README, licence](https://github.com/colmap/colmap), [changes up to 4.2.1](https://github.com/colmap/colmap/blob/main/CHANGELOG.rst) and [GLOMAP: README](https://github.com/colmap/glomap), accessed 2026-12-29
