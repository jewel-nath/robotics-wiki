---
type: tool
name: Depth from one or two pictures
summary: "Networks that work out distances from one picture (Depth Anything, Depth Pro, MoGe, Metric3D, UniDepth) or from a stereo pair (ESS, Fast-FoundationStereo, Lite Any Stereo, ZED's own): which sizes a product may use, how far they err, and how fast they run on a Jetson - and why one eye must never decide when to stop."
tags: [depth-vision, computer-vision, jetson, edge-ai, ros2, non-commercial]
keywords: [depth-anything, depth-anything-3, da3, depth-anything-v2, video-depth-anything, depth-pro, moge, metric3d, unidepth, unik3d, foundationstereo, fast-foundationstereo, ess, light-ess, lite-any-stereo, raft-stereo, s2m2, lingbot-depth, neural-depth, zed, monocular, stereo-matching, metric-depth, relative-depth, disparity, depth-estimation, depth-completion, infrared, glass, isaac-ros, tensorrt]
kind: model
area: perception
support:
license: Apache-2.0
weights_license: "each size has its own: Depth Anything 3 Small, Base and Metric Large, ESS and C-Fast-FoundationStereo allow products; DA3 Giant, Depth Anything V2 Base and Large, Depth Pro 2, MoGe and UniDepth do not"
links: {repo: "https://github.com/ByteDance-Seed/Depth-Anything-3", docs: "https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_dnn_stereo_depth/index.html", site: "https://depth-anything-3.github.io"}
version: {tested: , latest: 0.1.1, as_of: 2026-12-29}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-29
---

# Depth from one or two pictures

A network gives every pixel a distance, from a plain camera or from two side by side. The two are not the same thing: **two eyes measure, one eye guesses.**
With one picture the network knows how large chairs and doors usually are; with two it finds the same spot in both and computes the distance.

The licence, version and links in the header are those of Depth Anything 3. The other models have theirs in the tables.

## When to use it

| You have | Take | Why |
|---|---|---|
| A depth camera that works | **its own depth,** no network | It comes in metres, at 30 pictures a second and more, and leaves the graphics chip free |
| A RealSense and a Jetson; holes on dark, smooth or shiny things | its two infrared pictures into ESS or C-Fast-FoundationStereo | fuller depth from the camera you own. NVIDIA has tried FoundationStereo on such pictures and says it works well [1] |
| A ZED | its mode NEURAL | made for the camera, and quick (table below). One user found the points of Fast-FoundationStereo better, at [13 pictures a second of 640 × 384 on an AGX Orin](https://community.stereolabs.com/t/native-nvidia-fast-foundation-stereo-support/11231) |
| A stereo pair without a chip of its own, both pictures taken at the same moment | ESS in Isaac ROS, or Lite Any Stereo V2 | fast enough for driving |
| One camera, and only "nearer or farther" matters: cut out a hand, label data, blur | Depth Anything 3 Small | small, quick, Apache-2.0. **It gives no metres** |
| One camera, and rough metres help | Depth Anything 3 Metric Large with your focal length; for rooms and a small chip Depth Anything V2 Metric Small, "Hypersim" | Apache-2.0 |
| A depth camera that is blind on glass and steel, for grasping | LingBot-Depth: picture and raw depth in, whole depth out | Apache-2.0. We found no speed on a Jetson |

What to take is our own judgement from the figures below; we have not run them.

**May one eye drive the robot?** As a second opinion yes, to stop before a wall never. A team ran DA3 Small on an Orin Nano over the recording of a corridor with much glass and compared the obstacle maps. Obstacles from one eye found 77 % of what
the lidar had, although a depth camera gave each picture its scale; without one it can only be worse. Together with the lidar nothing was lost, and chairs behind glass were added. But of the obstacles that the lidar did not have, half were pure invention in free space [2].

## One picture: licence

| Model | Gives | A product may use | Not for a product |
|---|---|---|---|
| **Depth Anything 3** (November 2025) | near and far; metres only from "Metric" and "Nested" | Small, Base, Mono Large, **Metric Large**: Apache-2.0 | Giant and Nested: CC BY-NC. Large: see Traps [3] |
| Depth Anything V2 (2024) | near and far; own files in metres for rooms or streets | Small: Apache-2.0 | Base, Large: CC BY-NC [4] |
| Video Depth Anything (2025) | the same, calm from picture to picture | Small, also in metres: Apache-2.0 | Base, Large: CC BY-NC [5] |
| Depth Pro 2 (November 2026) | metres, sharp edges, finds the focal length itself | none | all: research only. The card of the first Depth Pro says the same; the licence in its repository is freer. Take the stricter one [6] |
| MoGe-2, MoGe-3 (August 2026) | metres and a 3D point for each pixel | the code only: MIT | all weights: CC BY-NC-SA [7] |
| Metric3D v2 | metres | the code only: BSD. The weights name no licence: ask [8] | |
| UniDepth V2, UniK3D | metres, UniK3D for fisheye too | none | CC BY-NC, CC BY-NC-SA [8] |

**Depth Anything 3 is the newest** of its family: we found no fourth on 2026-12-29.

**How wrong is it?** Apple measured eleven models on the same pictures. The average error, with the focal length known, from the best to the worst: in rooms (iBims) 8 to 16 % of the distance; in rooms with glass and shiny things (Booster) 19 to 54 %; on household things close up (HAMMER) 13 to 84 % [6]. At 2 m a room
error of 10 % is 20 cm (computed). A [RealSense D435](../../components/sensors/realsense-d400.md) stays under 1 cm up to a metre, measured by a university [9]. DA3 Metric Large errs by 7 to 13 % on five public sets of rooms, houses and streets, by its makers' own count [3].

## Two pictures: licence and speed

| Network | Product? | Good to know |
|---|---|---|
| **ESS 4.1** | yes, NVIDIA's model licence | TensorRT only. Says for each pixel how sure it is. Bad on glass and on wires, says its card [10] |
| **C-Fast-FoundationStereo** (June 2026) | yes, NVIDIA Open Model Agreement | the file for products. The code in the research repository is for research only; NVIDIA's TAO toolkit has free code for it [1] |
| Fast-FoundationStereo, FoundationStereo from GitHub | no, research only | in their authors' own test FoundationStereo errs least of all, and Fast the least of those that are quick [1] |
| FoundationStereo small, from NGC | yes, NVIDIA Open Model License | too slow for a moving robot, see below. In Isaac ROS its large file, 960 × 576, wants more than 16 GB of graphics memory [1] |
| **Lite Any Stereo V2** (June 2026) | code and weights are tagged MIT; the README names no terms of the training pictures | S, M, L and H, from quick to exact [11] |
| RAFT-Stereo | code MIT | the older standard. On shiny and clear things 18 % of its pixels were wrong, of Fast-FoundationStereo's 7 % [1] |
| [S2M2](https://github.com/junhong-3dv/s2m2) | no, research and teaching only | |

Speeds on a Jetson. Input size, precision and program differ from row to row, so compare inside a row's source only:

| Board | Network, input | Speed | Measured by |
|---|---|---|---|
| Orin Nano Super 8 GB | ESS, 960 × 576 | 32 a second, whole ROS graph | NVIDIA [10] |
| the same | Light ESS, 480 × 288 | 80 a second, whole ROS graph | NVIDIA [10] |
| AGX Orin; Thor T5000 | ESS, 960 × 576 | 68; 102 a second, whole ROS graph | NVIDIA [10] |
| AGX Orin | Fast-FoundationStereo, exact version, 736 × 320, TensorRT | 128 ms, network alone | one user [12] |
| a Jetson Orin, module not named | the quick version, 640 × 448, TensorRT FP16 | 114 ms; 74 ms with `max_disp` 64 instead of 192 (see Traps) | one user, in a proposal that was withdrawn at once [1] |
| Orin NX 8 GB, full power | Lite Any Stereo V2 M; H, 1248 × 384 | 101 ms; 344 ms, network alone | its authors [11] |
| the same | Fast-FoundationStereo, 1248 × 384 | 918 ms, network alone | the same authors, not compiled [11] |
| AGX Orin | FoundationStereo small, 736 × 320, FP16 | 1 a second | NVIDIA [1] |
| Orin NX 16 GB | FoundationStereo small, **128 × 96**, TensorRT | 10 a second | [ToddlerBot's makers](../../robots/toddlerbot.md); the size is in [their code](https://github.com/hshi74/toddlerbot/blob/main/toddlerbot/depth/README.md) |
| Orin Nano 8 GB; Orin NX 16 GB | ZED, NEURAL, one camera | 30 a second, with 88 %; 59 % of the graphics chip | Stereolabs, SDK 5.0.1; 5.6 is up to 22 % quicker [13] |
| Orin Nano 8 GB | one eye: DA3 Small | 22 a second, whole chain, 5.1 GB of memory | the team with the corridor [2] |
| Orin NX 16 GB | one eye: DA3 Small, 518 × 518, TensorRT FP16 | 43 a second at most, 23 with a camera | the maker of a ROS 2 node [14] |

**The same network took 0.1 s and 0.9 s on two Orins.** The size of the picture and TensorRT count as much as the board, so never repeat a speed without them: [TensorRT](../frameworks/tensorrt.md).

## Setup

- **ROS 2 on a Jetson or PC with NVIDIA, for two eyes:** `isaac_ros_ess` and `isaac_ros_foundationstereo` of Isaac ROS 5.2 (Lyrical, JetPack 7.2.1), with ready launch files for RealSense and ZED [1][10].
- **Without Isaac ROS:** Fast-FoundationStereo's scripts write an ONNX file, and `trtexec --onnx=... --saveEngine=... --fp16` compiles it on the robot [1]. That flag belongs to TensorRT 10; version 11 has dropped it.
- **One eye in ROS 2:** [ros2-depth-anything-v3-trt](https://github.com/ika-rwth-aachen/ros2-depth-anything-v3-trt) (Apache-2.0) turns Metric Large into depth and points; its 50 pictures a second are from a Quadro RTX 6000, a desktop card.
- **On a PC, to try:** `pip install depth-anything-3`, then `DepthAnything3.from_pretrained("depth-anything/DA3METRIC-LARGE")`.

## Traps

- **"Depth" without "metric" has no unit.** DA3 Small, Base and Mono give an order, not centimetres, and the scale jumps from picture to picture. Tie it to something measured: a lidar, a few good pixels of a depth camera, the height above the floor.
- **DA3 Metric Large needs your focal length:** metres = focal length in pixels × output ÷ 300 [3]. We read its code so that the focal length of the picture as the network gets it counts: shrunk to half the width, it is half as long. Check with a tape measure.
- **Labels disagree. Take the stricter one and ask the authors.** `DA3-LARGE-1.1` is Apache-2.0 on Hugging Face and CC BY-NC in the README [3]. Isaac ROS says that Fast-FoundationStereo is not for products, which holds for the file it points to and not for C-Fast-FoundationStereo [1].
- **Licences change under you.** MoGe-2's page said MIT in June 2025; on 2026-12-11 the weights moved to a new page as CC BY-NC-SA [7]. Keep the licence file with the weights that you ship.
- **Two loose webcams are no stereo camera.** They do not take their pictures at the same moment. Turning at 1 radian a second, 10 ms between the pictures shift everything by 4.5 pixels: with eyes 6 cm apart, a thing at 2 m is then seen at 1.5 or at 3 m (computed for a focal length of 447 pixels).
  Buy a pair with a common trigger, and [calibrate it](../../../skills/perception-camera/references/calibration.md).
- **Quick settings make it blind close up.** `max_disp` is the largest shift it looks for. With a D435's eyes and 640 pixels of width, 192 sees from 9 cm on, 64 only from 26 cm (computed).
- **Glass stays hard.** Both Fast-FoundationStereo and Lite Any Stereo V2 fail on some mirrors and panes, by the authors' own pictures [11]. No network here is a safety sensor.
- **It takes the chip from the others.** DA3 Small with YOLOv8, and SAM 2 now and then, filled 6.5 GB of an Orin Nano's 8 [2].

## Alternatives

- **A depth camera:** [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).
- **LingBot-Depth** ([repository](https://github.com/Robbyant/lingbot-depth)) mends the depth of an Orbbec, RealSense or ZED. Its makers grasped a transparent box in 10 of 20 tries, which was impossible with the raw depth of a Gemini 335; a steel cup in 17 instead of 13. Take v0.5, which mends a fault.
  ByteDance's Camera Depth Models do the same for single camera types, but their weights are CC BY-NC.
- **A map from the depth:** [nvblox](../../software/perception/nvblox.md). **A whole scene from many pictures:** [3D from several pictures](3d-from-pictures.md).

## Sources

1. NVIDIA: [Fast-FoundationStereo](https://github.com/NVlabs/Fast-FoundationStereo), [its paper, tables 1 and 2](https://arxiv.org/abs/2512.11130), with [the user's note on a Jetson](https://github.com/NVlabs/Fast-FoundationStereo/pull/18), [C-Fast-FoundationStereo](https://huggingface.co/nvidia/c-fast-foundationstereo), [FoundationStereo small](https://huggingface.co/nvidia/c-foundationstereo-s) and [the ROS package](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_dnn_stereo_depth/isaac_ros_foundationstereo/index.html), accessed 2026-12-29
2. [Pushparaju and others: Bootstrap Perception Under Hardware Depth Failure, tables I and II (March 2026)](https://arxiv.org/abs/2603.28890), accessed 2026-12-29
3. [Depth Anything 3: README, code](https://github.com/ByteDance-Seed/Depth-Anything-3), [paper, section 7.4](https://arxiv.org/abs/2511.10647) and [card of Large 1.1](https://huggingface.co/depth-anything/DA3-LARGE-1.1), accessed 2026-12-29
4. [Depth Anything V2: README, metric files](https://github.com/DepthAnything/Depth-Anything-V2), accessed 2026-12-29
5. [Video Depth Anything: README](https://github.com/DepthAnything/Video-Depth-Anything), accessed 2026-12-29
6. Apple: [Depth Pro 2, table 8](https://arxiv.org/abs/2611.26603), [its card](https://huggingface.co/apple/DepthPro2-S), [the card of Depth Pro](https://huggingface.co/apple/DepthPro) and [the licence in its repository](https://github.com/apple/ml-depth-pro/blob/main/LICENSE), accessed 2026-12-29
7. [MoGe: README](https://github.com/microsoft/MoGe) and [history of the old MoGe-2 page](https://huggingface.co/Ruicheng/moge-2-vitl/commits/main), accessed 2026-12-29
8. Licences of [Metric3D](https://github.com/YvanYin/Metric3D), [UniDepth](https://github.com/lpiccinelli-eth/UniDepth) and [UniK3D](https://github.com/lpiccinelli-eth/UniK3D), accessed 2026-12-29
9. [Rustler and others: Empirical comparison of four stereoscopic depth cameras (IEEE Access, 2025)](https://arxiv.org/abs/2501.07421), accessed 2026-12-29
10. NVIDIA: [Isaac ROS DNN Stereo Depth 5.2, speeds](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_stereo_depth) and [card of ESS](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/isaac/models/dnn_stereo_disparity), accessed 2026-12-29
11. [Lite Any Stereo V2, table XI and figure 9](https://arxiv.org/abs/2606.24457), [code](https://github.com/TomTomTommi/LiteAnyStereo) and [weights](https://huggingface.co/tomtomtommi/LiteAnyStereoV2), accessed 2026-12-29
12. [ros2-fast-stereo: README](https://github.com/PraveenElango/ros2-fast-stereo), accessed 2026-12-29
13. [Stereolabs docs: depth modes, speed on each Jetson](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-modes), accessed 2026-12-29
14. [Depth Anything 3 ROS 2 wrapper of GerdsenAI: README](https://github.com/GerdsenAI/GerdsenAI-Depth-Anything-3-ROS2-Wrapper), accessed 2026-12-29
