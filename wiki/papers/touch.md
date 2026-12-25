---
type: paper-topic
name: Touch
summary: "How a robot feels: magnets in a printed lattice, a camera behind gel, a thin pressure pad, a microphone in the finger, or only the motor signals, and how to use touch in a policy."
tags: [grasping, 3d-printed, low-cost, action-policy, safety]
keywords: [tactile, tactile-sensor, magnetic-skin, gelsight, visuotactile, pressure-pad, velostat, contact-microphone, proximity, capacitive, slip, collision-detection, conductive-filament]
picks: [eflesh, anyskin, reactive-diffusion-policy]
evidence: researched
last_verified: 2026-12-25
---

# Touch

Two questions are answered here: what to put on the finger, and how to make a policy use it. The second one is harder. What you can buy is on the
page [touch sensors](../components/sensors/touch-sensor.md).

## Try this first

- **You have a printer and some evenings:** eFlesh. It needs magnets for under $5, a magnetometer board and flexible filament [1].
- **You will train on touch for months:** AnySkin, because the sensor wears out before the project ends.
- **Your arm reports its motor torque:** use that first, as CoPRE does. It costs nothing, and feels bumps rather than light touches.
- **Whatever you choose, do not only add the signal to the policy.** Give it a fast loop of its own, as in Reactive Diffusion Policy.

<!-- index:start -->
## The papers

### eFlesh

**Print a springy lattice in any shape, drop small magnets into it during the print, and read how it bends with a magnetometer board.** Use it when you have a printer and want a soft fingertip or foot that feels. **Care:** Magnets, steel and motors nearby disturb it, and so does a second sensor of the same kind.

Read first. *eFlesh: Highly customizable Magnetic Touch Sensing using Cut-Cell Microstructures*, Venkatesh Pattabiraman and others, New York University, 2025. [Paper](https://arxiv.org/abs/2506.09994), [code](https://github.com/notvenky/eFlesh) (MIT), [site](https://e-flesh.com). Shown on a real robot. Checked on 2026-12-25.

### AnySkin

**Make the magnetic skin always alike and let it hold on by itself: then a worn skin is changed, and the trained policy still works.** Use it when you train with touch and do not want to start again when the skin wears out. **Care:** With a new skin, success still fell by about 13 to 16 %. Magnets and steel nearby disturb it.

Read first. *AnySkin: Plug-and-play Skin Sensing for Robotic Touch*, Raunaq Bhirangi and others, New York University, 2024. [Paper](https://arxiv.org/abs/2409.08276), [code](https://github.com/raunaqbhirangi/anyskin) (MIT), [site](https://any-skin.github.io). Shown on a real robot. In this wiki: [Bumpers, touch and tactile skins](../components/sensors/touch-sensor.md). Checked on 2026-12-25.

### Reactive Diffusion Policy

**Let a slow policy plan once or twice a second, and a small fast one correct the motion from touch 20 to 30 times a second.** Use it when a task needs steady pressure, such as wiping or peeling. **Care:** Each training teaches one task. The fast part reacts to touch and force, not to pictures.

Read first. *Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation*, Han Xue and others, Shanghai Jiao Tong University, 2025. [Paper](https://arxiv.org/abs/2503.02881), [code](https://github.com/xiaoxiaoxh/reactive_diffusion_policy) (MIT), [site](https://reactive-diffusion-policy.github.io). Shown on a real robot. In this wiki: [Diffusion Policy](../robot-learning/policies/diffusion-policy.md). Checked on 2026-12-25.

### FlexiTac

**Lay a sheet of Velostat between two flexible circuit boards: a thin pad with a feeling point every 2 mm, for about $30 with its reader.** Use it when you want to cover a flat finger or a larger area and know where the pressure is. **Care:** It feels pressure, not a pull sideways. The files name no licence, and the paper shows no test of wear.

*FlexiTac: A Low-Cost, Open-Source, Scalable Tactile Sensing Solution for Robotic Systems*, Binghao Huang and Yunzhu Li, Columbia University, 2026. [Paper](https://arxiv.org/abs/2604.28156), [drawings and parts](https://github.com/FlexiTac/FlexiTac) (no licence, so ask before you use it), [site](https://flexitac.github.io). Shown on a real robot. Checked on 2026-12-25.

### GenTact-Prox

**Let a program lay out a printed skin for the shape of your robot; conductive plates in it feel a hand before it touches.** Use it when an arm works near people and should slow down before it hits something. **Care:** It felt things up to 18 cm away. How shape and surroundings change that was not tested. No commercial use of its files.

*Design, Mapping, and Contact Anticipation with 3D-printed Whole-Body Tactile and Proximity Sensors*, Carson Kohlbrenner and others, University of Colorado Boulder, 2026. [Paper](https://arxiv.org/abs/2603.04714), [drawings and parts](https://github.com/HIRO-group/GenTact) (CC-BY-NC-4.0), [site](https://hiro-group.ronc.one/gentacttoolbox). Shown on a real robot. Checked on 2026-12-25.

### CoPRE

**Train a small model on motion without contact to predict the motor torque: what is left over is a touch, without any extra sensor.** Use it when a cheap arm reports its motor torque and should notice a bump. **Care:** It found nine of ten pushes from 3.5 N on one arm and 5.5 N on another. Each robot needs its own data; new loads are untested.

*CoPRE: Improving Sensitivity in Proprioceptive Contact Detection for Low-Cost Robot Arms*, Yuxiao Zhu and others, Duke University, 2026. [Paper](https://arxiv.org/abs/2609.27381), [code](https://github.com/copre-arm/copre) (MIT), [site](https://copre-arm.github.io). Shown on a real robot. Checked on 2026-12-25.

### M3D-skin

**Print a pressure sensor in one go from conductive and ordinary TPU, and set its range with the pattern and density of the infill.** Use it when you own a printer with several materials and want a sensor inside the part itself. **Care:** The authors name wear, lag after a press, and the range as open. Expect to calibrate each one.

*M3D-skin: Multi-material 3D-printed Tactile Sensor with Hierarchical Infill Structures for Pressure Sensing*, Shunnosuke Yoshimura and others, University of Tokyo, 2025. [Paper](https://arxiv.org/abs/2510.12419). Shown on a real robot. Checked on 2026-12-25.

### GelSlim 4.0

**Make the lens of a camera fingertip flat, so that a laser cuts it for cents, and test the building instructions on beginners.** Use it when you want to build a camera-based touch sensor yourself and repair it cheaply. **Care:** Parts cost about $65. The 17 beginners built some parts of it, not all. The files name no licence.

*GelSlim 4.0: Focusing on Touch and Reproducibility*, Andrea Sipos and others, University of Michigan, 2024. [Paper](https://arxiv.org/abs/2409.19770), [drawings and parts](https://github.com/MMintLab/gelslim_hardware) (no licence, so ask before you use it), [site](https://www.mmintlab.com/research/gelslim-4-0). Shown on a real robot. Checked on 2026-12-25.

### ManiWAV

**Put a contact microphone into one finger of the gripper: it hears touch, rubbing and material that the camera misses.** Use it when the camera cannot see whether the tool touches, as in wiping a board. **Care:** Cloth and very slow touches make too little sound, and the robot's own motors can drown it.

*ManiWAV: Learning Robot Manipulation from In-the-Wild Audio-Visual Data*, Zeyi Liu and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2406.19464), [code](https://github.com/real-stanford/maniwav) (MIT), [site](https://maniwav.github.io). Shown on a real robot. In this wiki: [UMI gripper](../robots/umi-gripper.md). Checked on 2026-12-25.

### DIGIT

**Film the back of a soft gel with a tiny camera: each touch becomes a picture that an ordinary camera network can read.** Use it when you need the shape or texture under the fingertip, not only the force. **Care:** The authors' $15 is for one of 1,000 pieces. The drawings may not be used commercially, and their repository is archived.

*DIGIT: A Novel Design for a Low-Cost Compact High-Resolution Tactile Sensor with Application to In-Hand Manipulation*, Mike Lambeta and others, Facebook, 2020. [Paper](https://arxiv.org/abs/2005.14679), [drawings and parts](https://github.com/facebookresearch/digit-design) (CC-BY-NC-4.0). Shown on a real robot. In this wiki: [Bumpers, touch and tactile skins](../components/sensors/touch-sensor.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree that touch as one more input is not enough.** The policy goes on looking at the picture. Reactive Diffusion Policy gives touch a fast
  second network [2], the [force-controlled gripper](hands.md#force-controlled-gripper) does the same for the grip, and [FACTR](data-collection.md#factr)
  blurs the pictures at first.
- **Camera or magnet?** DIGIT's authors rolled a marble between two fingers with it, and dropped it in about a quarter of the tries [3]. AnySkin's authors
  trained the same policy with DIGIT to push in a plug, got a poor result, and were surprised by it [4]. They compare it with their own sensor, so take
  it as a hint: a sharper picture is not always the better signal.
- **Cheap means different things.** DIGIT's $15 holds for 1,000 pieces [3]; the finished one cost $350 in 2024, by the authors of GelSlim [5].
  GelSlim's $65 [5] and FlexiTac's $30 [6] are for one, without your hours.
- **Still open for all:** how many months a sensor lasts on a working robot. Magnets are disturbed by steel and motors [1][4].

## Sources

1. [eFlesh: Highly customizable Magnetic Touch Sensing using Cut-Cell Microstructures](https://arxiv.org/html/2506.09994), abstract and sections 1 and 3, accessed 2026-12-25
2. [Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation](https://arxiv.org/html/2503.02881), sections IV and V, accessed 2026-12-25
3. [DIGIT: A Novel Design for a Low-Cost Compact High-Resolution Tactile Sensor with Application to In-Hand Manipulation](https://arxiv.org/html/2005.14679), sections III and V, accessed 2026-12-25
4. [AnySkin: Plug-and-play Skin Sensing for Robotic Touch](https://arxiv.org/html/2409.08276), sections V and VI, accessed 2026-12-25
5. [GelSlim 4.0: Focusing on Touch and Reproducibility](https://arxiv.org/html/2409.19770), sections I and III, accessed 2026-12-25
6. [FlexiTac: A Low-Cost, Open-Source, Scalable Tactile Sensing Solution for Robotic Systems](https://arxiv.org/html/2604.28156), section 2, accessed 2026-12-25
