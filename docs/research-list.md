# Research list: what the wiki does not have yet

**The list was made on 2026-12-28** as a check of what is missing. The column "State" says which steps are done; the first open one comes next.

How it was made: the 545 rows and all pages of the wiki were searched by script, and compared with five posts that a reader sent, NVIDIA's
list of modules, the index of Seeed's wiki, and the shops of Yahboom, Hiwonder, DFRobot and M5Stack. Names marked **(seen)** stood
there on that day. The others are from memory: check first that they exist and are still sold.

## 1. Where the gaps are

| Maker | Rows today | What its own site shows |
|---|---|---|
| NVIDIA | 8 | T5000, AGX Orin 64 GB and Industrial, Orin Nano 4 GB have no row, nor do the older Xavier, TX2 and Nano (seen) |
| Seeed Studio | 9 | over 3,000 pages in its wiki, translations included. reCamera, reComputer RK and R, most ReSpeakers and nearly all XIAO boards have no row (seen) |
| DFRobot | 10 | HUSKYLENS 2, UNIHIKER, LattePanda, FireBeetle and flash lidar have no row (seen) |
| Yahboom | 8 | 234 products, cables included; RDK, GMSL cameras, lidars and most robots have none (seen) |
| Hiwonder | 7 | about 240 products, parts included; most robots have none (seen) |
| M5Stack | 0 | at least 250 products (seen) |
| Arduino | 1 | only the Mega 2560: no Uno, Nano or Uno Q |
| Elephant Robotics, SunFounder, Radxa, Orange Pi, Sipeed, D-Robotics, Hailo | 0 | no row and no page |

**Two kinds were planned and are empty:** the [restructure plan](robotics-wiki-restructure.md) lists stepper motors, linear actuators and
stepper drivers, and no row of those kinds exists.

## 2. Rules for this work

1. Read [AGENTS.md](../AGENTS.md) and [Where things go](../templates/README.md) first. A model is a row in `models.yaml`, not a page.
   A page is for a family where a reader must choose or can fall into a trap.
2. **Read a maker's whole catalogue, but do not copy it.** Every family that a robot builder could use gets a row for each version that
   differs in more than colour or cable. Cases, cables, chargers and spare parts stay out.
3. No longer sold? One line on the page of its family, with what replaces it.
4. Every figure has its source, its date and its mark. Prices are in USD, from the maker's shop if it has one.
5. Before a row, look whether it is there. Before a course, paper or model, look in [candidates](../sources/candidates/) whether it was refused.
6. Every new row gets a picture where one can be had.
7. At the end of a step run `uv run tools/build_index.py` and `uv run tools/lint.py`, make one commit on `research`, and set the step to
   done here. A push needs the owner's word.

## 3. Hardware, in this order

| # | Step | What to research | Done when | State |
|---|---|---|---|---|
| H1 | **Every NVIDIA Jetson** | T5000 module, AGX Orin 64 GB module, AGX Orin Industrial, Orin Nano 4 GB (seen). T3000 (32 GB) and T2000 (16 GB), which NVIDIA announced for the first quarter of 2027. Older ones that robots still carry: AGX Xavier, Xavier NX, TX2, Nano: last JetPack, until when supported, what replaces each. Which JetPack, Ubuntu and ROS 2 run on which module. Carrier boards. DGX Spark as the PC beside the robot | one table shows every module; the guide [Choose a robot computer](../wiki/guides/choose-a-robot-computer.md) names T3000 and T2000 | done 2026-12-29 |
| H2 | **Seeed reComputer** | with Jetson: Classic J30 and J40, Super, Mini J401 and J501, Industrial, Robotics J401, J501 and J601, Rugged J401 (seen). With Rockchip: RK3576, RK3588 (seen). With a Raspberry Pi module: R1000, R1100, R2000 and their relatives (seen). For each: module inside, supply voltage, camera ports, CAN, mass, price | a reader finds the right box from three questions: which module, which battery, which cameras | done 2026-12-29 |
| H3 | **Seeed ReSpeaker and voice** | Lite, Flex, Clip, the 44 mm board, XVF3800 with XIAO, USB Mic Array v2 and v3 (seen); the old 4-mic and 6-mic HATs: do they still work on a Pi 5? Direction, echo, distance, driver, ROS 2. Then other makers' microphone arrays | a guide "Choose ears for a robot" with one pick each for a Pi, a Jetson and an ESP32 | done 2026-12-29 |
| H4 | **Cameras that think** | reCamera 2002, Gimbal, HQ PoE and Pro (seen); Grove Vision AI V2 (seen); HUSKYLENS 2 (seen); Hiwonder's K230 and WonderMV (seen); OpenMV; Sipeed MaixCAM; what each runs, how fast, and how a model gets onto it | a new kind for cameras with their own processor, and a guide | done 2026-12-29 |
| H5 | **Seeed, the rest** | the whole XIAO family (ESP32-C3, C6, S3, nRF52840, RP2040, RP2350 and newer), Grove as a system, SenseCAP Watcher, reTerminal; the parts of its robotics page: GMSL2 cameras, HEXFELLOW Y200, HighTorque and MyActuator motors (seen) | every XIAO is in one table with pins, radio, power and price | done 2026-12-29 |
| H6 | **DFRobot** | UNIHIKER M10 and K10, LattePanda Mu, IOTA and Sigma, FireBeetle 2 family, flash lidar 15 m, 8 x 8 ToF matrix, C4002 presence radar, 10DOF IMU, N20 motors with built-in drive (seen); Romeo boards; Gravity as a system | its catalogue is read group by group, and each group has rows or a reason | done 2026-12-29 |
| H7 | **Yahboom** | expansion boards for Pi, Jetson and RDK, lidars, depth and GMSL cameras, IMU, AI vision and voice modules, servos, chassis (seen as groups of its shop) | as H6 | done 2026-12-29 |
| H8 | **Hiwonder** | bus servos HX-10HM, HTS-30HM, HPS; controllers LSC-16, 24 and 32; WonderEcho, WonderLLM; chassis; grippers and hands (seen) | as H6 | done 2026-12-29 |
| H9 | **Other computers and AI chips** | D-Robotics RDK X5 and S100; Radxa, Orange Pi, Khadas; Qualcomm boards and Arduino Uno Q; AMD Kria; Hailo-8 and newer, AI HAT+ 2, Axera AX8850, MemryX, Coral (is it still made?). For each: does ROS 2 run, and who keeps its Linux up to date | the guide says when a board without NVIDIA is the better choice, and when it costs weeks | boards done 2026-12-30; added AI chips written, check open |
| H10 | **Small boards** | Arduino Uno R4, Nano, Giga, Portenta; ESP32-P4 and C5; STM32G4 and H7, Blue Pill; nRF52840 and nRF54; M5Stack Core, Atom, Stamp and StickS3; LilyGO; Elecrow | the first boards of every beginner's tutorial have a row | open |
| H11 | **Stepper motors, their drivers, linear actuators** | NEMA 11 to 23, closed-loop steppers, TMC2209 and TMC5160, A4988 and DRV8825; electric cylinders, solenoids, vacuum pumps, slip rings | the two empty kinds have rows, a page each, and a calculator or rule for the size | open |
| H12 | **Joint motors and drivers** | CubeMars, MyActuator, HighTorque, Steadywin, Encos, Unitree, more of RobStride and Damiao; harmonic, cycloidal and planetary gearboxes to buy; RoboClaw, Cytron, Sabertooth | [Choose a joint motor](../wiki/guides/choose-a-joint-motor.md) compares them by torque, mass and price | open |
| H13 | **Sensors** | cameras: Orbbec Gemini 2, 305 and 335Lg, RoboSense AC1 (seen), GMSL2, event, global shutter, industrial; lidars: Hesai, Ouster, more of RoboSense and Unitree; IMUs: Xsens, VectorNav, MicroStrain, WHEELTEC; mmWave radar, UWB, colour and line sensors, thermal | each kind has a cheap, a usual and a professional choice | open |
| H14 | **Waveshare, Adafruit, SparkFun, Pololu, Raspberry Pi** | they have the most rows already: read the catalogue only for families that are missing | a list of what was added and what was left out | open |
| H15 | **Power** | chargers and charging docks, wireless charging, power stations on a robot, solar, more cells and packs, hot swap | a robot that must charge itself finds its parts here | open |

### Lab tools

From the owner, 2026-12-30. The first 40 tools have their picks. Of the other bench tools in
[Appendix C](robotics-wiki-restructure.md#appendix-c-the-bench-tools), these 35 help most people who build a robot:

| # | Step | Tools | Done when | State |
|---|---|---|---|---|
| T1 | **Safety** (6) | CO2 extinguisher, powder extinguisher, fire blanket, smoke detector, respirator for vapour and dust, first-aid kit | a page says which extinguisher is for which fire, and what to do when a lithium pack burns, from an official body | open |
| T2 | **Measuring** (5) | AC/DC clamp meter, LCR meter, test leads and clips, electronic load, USB isolator | a reader knows which current needs a clamp meter and not the multimeter, and when the isolator saves a computer | open |
| T3 | **3D printing** (5) | PETG, TPU, filament dryer, hardened nozzle, print finishing kit | the list says which plastic for which part of a robot, and which one needs the dryer or the nozzle | open |
| T4 | **Hand tools** (9) | cordless drill, drill bits, files, deburring tool, metric taps, torque screwdriver, thread locker, precision scale, bench vice | somebody can drill, tap and join an aluminium plate with the tools of this list | open |
| T5 | **PCB assembly** (4) | stencil printer, books of SMD resistors and capacitors, handheld spectrum analyser, near-field probes | the set "Put SMD parts on a board" is looked at again: does it need the first two? | open |
| T6 | **Testing** (6) | DC power logger, thermocouple logger, force gauge, camera calibration board, 3D mouse, VR headset | a reader can measure the run time, heat and force of a robot, and knows with which programs the mouse and the headset drive an arm | open |

- **The rules of section 2 hold,** and [those for lab tools](frontmatter.md#lab-tools): up to three picks for each tool, a new kind goes into
  `tool_kinds` in [tools/words.yaml](../tools/words.yaml) first, and every row gets its picture.
- **Prices are in USD, from shops that ship worldwide.** The list behind Appendix C is private: nothing is copied from it, and each pick is chosen anew at its source.
- **The others of Appendix C have no step.** They wait until a robot or a reader needs one.

## 4. Robots

| # | Step | What to research | State |
|---|---|---|---|
| R1 | **Open arms and hands** | Seeed reBot B601-DM, B601-RS and T701, StarAI, AmazingHand (seen), OpenArm, Trossen WidowX AI, HopeJr, LeRobot Humanoid (in a post), K-Bot, Inspire, LinkerHand | open |
| R2 | **Kits that people really buy** | Yahboom: DOFBOT, Dogzilla, Muto, Transbot, JetCobot. Hiwonder: JetArm, JetAuto, JetAcker, ROSOrin, ArmPi, NexArm, TonyPi, AiNex, SpiderPi. Elephant: myCobot, myArm, myAGV, Mercury. SunFounder: PiDog, PiCar-X. Makeblock, JetBot, Donkey Car, Duckietown. One page for a family, not for a kit | open |
| R3 | **Research bases** | Husarion ROSbot, Leo Rover, Rover Robotics, AgileX Limo, Tracer and Ranger, Unitree Go2-W and B2, Deep Robotics Lite3 | open |
| R4 | **New humanoids** | Unitree R1, Noetix Bumi, EngineAI, Atom S and X on Seeed's page (seen), StackForce Mini (seen), Fourier N1, 1X NEO, Figure, Optimus, Apptronik. Closed ones: a short page, as `closed-reference` | open |

## 5. Software, models and lessons

From the five posts. A tick means that the wiki has it, so do not research it again.

| Post | Has | Named only | Missing | Refused earlier |
|---|---|---|---|---|
| 13 repositories to learn from | ✓ PythonRobotics, Robotics and ROS 2 Essentials, LeRobot; ✓ read as lists: robotics-coursework, awesome-robotics, awesome-robotics-libraries, awesome-humanoid-robot-learning | the code of Modern Robotics (the book is here) | robotics-roadmap-2027, Robotics_CPP_Notes, navigation2_tutorials, visual-slam-roadmap, Awesome-LLM-Robotics | |
| 16 repositories for eyes | ✓ OpenCV, SAM 3, Grounded SAM 2, Grounding DINO, FoundationPose, ORB-SLAM3, RTAB-Map, Open3D | FoundationStereo, nvblox | Depth Anything V2, Depth Pro, VGGT, MASt3R, CoTracker | DINOv3 |
| 9 repositories for an arm | ✓ SO-101, LeRobot, ALOHA, ACT, Diffusion Policy, OpenVLA, openpi, GR00T | | gym-hil | |
| Twelve famous circuits | | | [Famous Circuits](https://iamtechartist.com/famous-circuits/), interactive | |
| Robotics engineer in 6 months | ✓ most courses and tools | OpenArm, reBot, LeLab | Robotics Lab (boards in 3D), LeRobot Humanoid, IR-SIM, Seeed's KiCad MCP server, MathWorks' course and examples, ETH's robot learning course of 2026, Cornell CS 4756, DroneBot Workshop | CS223A, CS 287, Control Bootcamp, Introduction to Autonomous Robots |

| # | Step | What to research | State |
|---|---|---|---|
| S1 | **Depth and 3D from pictures** | Depth Anything (which version is the newest), Depth Pro, FoundationStereo, VGGT, MASt3R, CoTracker, nvblox, Gaussian splatting: licence first, then speed on a Jetson | done 2026-12-29 |
| S2 | **NVIDIA's robot software** | Isaac ROS as a page of its own, cuVSLAM, nvblox, DeepStream, Holoscan, Jetson AI Lab: what runs on which module | open |
| S3 | **Models on small chips** | how a network gets onto Hailo, Rockchip (RKNN), RDK, Grove Vision AI and ESP32; Edge Impulse, SenseCraft | open |
| S4 | **Voice on the robot** | Whisper and its small relatives, Piper (the voice, not the arm), wake words, llama.cpp and Ollama; goes with H3 | done 2026-12-29 |
| S5 | **Courses from the posts** | every one in the column "Missing" gets a row or a refusal with its reason. A row must beat one that is there | open |
| S6 | **Robot learning, small gaps** | gym-hil, LeLab, IR-SIM: a line on the page of LeRobot or of the simulators, or a page | open |

**The posts are pointers, not sources.** One gives $249 for the Jetson Orin Nano Super; NVIDIA's own list says $399 since July 2026, as the wiki does.

### Parts in 3D

From the owner, 2026-12-29: the [Electronic Parts 3D Library](https://github.com/sin1n24/electronic-parts-3d) of sin1's studio, 435 parts, version 1.15.0. Its own drawings are CC BY 4.0; the folders converted from the makers'
files are MIT (Adafruit, M5Stack), Apache-2.0 (Waveshare) and CC BY-SA 4.0 (Espressif). The owner saw the trial V1 and likes it (2026-12-29), so V2 comes after H8, V3 with H10, and each new row that is exactly a part of the library gets its shape at once.

| # | Step | What to do | State |
|---|---|---|---|
| V1 | **A part that one can turn** | registry entry at one commit; the 3D stage of the robots for components too; about 20 parts whose number is exactly that of a row; under each its credit, a link to the CAD file and "not checked against the real part". The photo stays the picture of the part | done 2026-12-29 |
| V2 | **The CAD file for whoever draws a case** | a link to STEP or 3MF at every row that has one, with the holes and outer sizes that the library gives; the skill for FreeCAD says how an agent uses them, and to measure the real part first | done 2026-12-30 |
| V3 | **M5Stack and more boards** | with step H10: 64 products of M5Stack, Arduino, Raspberry Pi | open |
| V4 | **Parts together** | one trial picture for one guide, such as the parts of a small driving robot laid out and joined; more only if it explains better than words | open |

Espressif's modules stay a link until the owner decides on CC BY-SA, which [tools/schema.yaml](../tools/schema.yaml) does not list for models.

## 6. Found on the way

What turned up during a step and was not on the list. "Would somebody who builds a robot choose better because of it?" A yes becomes a step N1, N2 and so on, done after the others.

| Found | In step | Why it matters | What happens |
|---|---|---|---|
| [Jetson Orin Nano 2](https://nvidianews.nvidia.com/news/nvidia-announces-jetson-orin-nano-2-robotics-computer-to-redefine-entry-level-edge-ai), with T3000 and T2000 | H1 | they come in the first half of 2027 | on the Jetson page as announced. Look again when they are sold: price, size and connector were not published on 2026-12-29 |
| [Isaac ROS 5](https://nvidia-isaac-ros.github.io/releases/index.html) on ROS 2 Lyrical and JetPack 7.2.1 | H1 | the skill for deployment describes only 4.6 | part of step S2 |
| [IGX Thor](https://www.nvidia.com/en-us/edge-computing/products/igx/) | H1 | a Thor for machines with functional safety | no step: made for industry with a support contract, not for somebody who builds a robot |
| [IB-Robot](https://gitcode.com/openeuler/IB_Robot): LeRobot policies with ROS 2 on Rockchip and other chips | H2 | the only place found that runs ACT and SmolVLA on an RK3588 | part of step S3 |
| [Hailo's measured tables](https://github.com/hailo-ai/hailo_model_zoo), and that HailoRT keeps the Hailo-8 on a branch of its own | H2 | pictures a second for each network; a trap when it is installed | part of steps S3 and H9 |
| RK1820 and RK1828, cards that speed up a Rockchip box | H2 | Seeed names stereo and depth networks that run on them | part of step H9 |
| [Stereolabs ZED Box 2](https://docs.stereolabs.com/docs/products/embedded/zed-box-series) | H2 | a Jetson box for up to eight GMSL cameras | part of step H13, with the cameras |
| [introlab/egonoise](https://github.com/introlab/egonoise) and [its paper](https://arxiv.org/abs/2303.00829): takes a robot's own noise out after 90 s of learning | H3 | a robot hears badly because of its own motors | named in the guide on ears; a row in the papers comes with step S5 |
| [RAI](https://github.com/RobotecAI/rai): agents for ROS 2 | S4 | a language model that calls a robot's actions, with ready tools | named in the guide on voice. Step S6 decides whether it needs a page |
| [Arm's own runtime for YOLO26n](https://docs.ultralytics.com/guides/raspberry-pi/) on a Raspberry Pi 5: 37 ms in place of 67 | H4 | fast enough, it makes a thinking camera unnecessary | part of step S3 |
| MaixSense A010 and A075V, small depth cameras by Sipeed | H4 | depth for about the price of a distance sensor | part of step H13 |
| [ESP32-P4C5-CAM](https://www.hiwonder.com/products/esp32-p4c5-cam) by Hiwonder, and Arduino's Nicla Vision | H4 | small boards with a camera | part of steps H8 and H10 |
| [XIAO Debug Mate](https://www.seeedstudio.com/Seeed-Studio-XIAO-Debug-Mate-p-6588.html): debugger, serial port and current measurement in one | H5 | finds out why a small board does not start, and what it draws asleep | a candidate for the debuggers in the lab tools; looked at in step H14 |
| [XIAO STM32C5](https://www.seeedstudio.com/XIAO-STM32C5-p-7011.html): two CAN FD, one with its transceiver on the board | H5 | a tiny node on a bus of joint motors | has its row. Named again in step H12 |
| [HEXFELLOW](https://www.hexfellow.com/): bases, a wheel module and an arm, with a Python SDK and a ROS wrapper | H5 | a maker of research bases that the list did not name | part of step R3 |
| Stereolabs' ZED R, Orbbec's Gemini 305g and 345Lg: depth cameras on GMSL2 | H5 | new, and proof against water | have their rows. Compared with the others in step H13 |
| Papers behind depth from pictures: [a failing depth camera calibrates a network](https://arxiv.org/abs/2603.28890), [Fast-FoundationStereo](https://arxiv.org/abs/2512.11130), [Lite Any Stereo V2](https://arxiv.org/abs/2606.24457), [LingBot-Depth](https://arxiv.org/abs/2601.17895), [K-Track](https://arxiv.org/abs/2512.10628), [VGGT-SLAM 2.0](https://arxiv.org/abs/2601.19887) | S1 | the first is the best fit for a builder | sources on the new pages; rows in the papers are decided in step S5 |
| CAD files of the RPLIDAR C1 and S3: SLAMTEC rebuilt its site, and [its support page](https://www.slamtec.com/en/support) showed no files on 2026-12-30 | V2 | whoever draws a mount for them needs them | look again with step H13 |
| CAD files of OpenMV's N6 and AE3 at GrabCAD, linked from OpenMV's product pages | V2 | they need a login there | not opened; a link with that note is possible |
| Radxa RoboX D9M: Linux with ROS 2, real-time cores, EtherCAT, six CAN-FD buses, 12 to 48 V on 100 x 100 mm | H9 | one board for a whole arm or a walking robot | "coming soon" on 2026-12-30: look again before the final report |
| How a network gets onto [Rockchip](https://github.com/airockchip/rknn-toolkit2), [RDK](https://github.com/D-Robotics/rdk_model_zoo) and [Qualcomm](https://docs.ultralytics.com/integrations/qnn/) chips, and policies with [vla.cpp](https://github.com/VinRobotics/vla.cpp) | H9 | the step that costs weeks on a board without NVIDIA | part of step S3 |
| PhotonVision, the vision program of school teams, runs on the RUBIK Pi 3 | H9 | a ready detector without own code | look at it in step S3 |
| **Robot dogs,** researched on 2026-12-30 outside this list: 18 robot pages, the guides on [which dog](../wiki/guides/choose-a-robot-dog.md), [its joints](../wiki/guides/choose-the-joints-of-a-small-walking-robot.md) and [its brain](../wiki/guides/choose-the-brain-of-a-small-walking-robot.md), [a leg with a calculator](../wiki/concepts/work-out-a-leg.md), [papers](../wiki/papers/small-walkers.md), seven joint motors | R2, H12 | small dogs learn to walk since 2026, and the list named only Yahboom's and SunFounder's | written, read by nobody else yet. Open: the lines below |
| Mini Pupper 4 and its joint module MD-300-150: price and stock in the shop, and tests by somebody other than the maker | robot dogs | it would be the first choice for learning without building | look again after March 2027 |
| Feetech STS3215 with registers 85 and 41 at 0 in a walking dog; the C044 and Waveshare's ST3215-HS in a leg | robot dogs | the cheapest way to a quick leg, and nobody has published it | only somebody with a bench can answer it |
| Joints whose shops refused to answer on 2026-12-30: Feetech STS3032, HighTorque HTPW-7507, LKMTECH MG4010E, Unitree's own page of the J288 | robot dogs | small joints for legs without a row, or with a shop's figures only | part of step H12 |
| [CHAMP](https://github.com/chvmp/champ), walking by formulas for ROS, and MORS, a dog of 7.4 kg from Moscow with model-based control in ROS 2 | robot dogs | the ways to walk without learning have no page | open |

**Leads for the open steps.** Seen on the way and not checked, with prices of 2026-12-29:

| Step | Look at |
|---|---|
| H7, H8 | Yahboom's voice module and K210 and K230 modules; Hiwonder's WonderEcho and ESP32-P4C5-CAM |
| H9 | RDK S600 and the camera boards of the S100 and S600 at Yahboom's shop; [DX-M1](https://www.dfrobot.com/product-3018.html) and [RK1828](https://www.dfrobot.com/product-3142.html) on M.2, [RDK S100P](https://www.dfrobot.com/product-3153.html) and [RDK X5](https://www.dfrobot.com/product-2944.html) at DFRobot with prices, LattePanda's AI Accelerator Carrier; the AI HAT+ with 13 TOPS; HailoRT keeps the Hailo-8 on a branch of its own; RK1820 and RK1828 cards; Seeed's repository `OSHW-reComputer-Qcom` |
| H10 | Arduino Nicla Vision, M5Stack's vision units |
| H11 | Hiwonder's sliding rail of 500 mm and conveyor belt; DFRobot's push rods FIT0803 to FIT0806, vacuum pump FIT0801, valve DFR0866, stepper driver TB6600 |
| H12 | HighTorque sells stronger motors under the old names since 2026-12-25, in its own shop in USD. RobStride's CAN timeout is off from the factory, and so is MyActuator's when set to 0: the motor goes on with its last command. AIFITLAB is a second shop. Seeed's MotorBridge library. XIAO STM32C5 as a node on a motor bus |
| H13 | MLX90614 infrared thermometer for the heat of a motor, compass BMM350, CS20 and CS30, LakiBeam 1S, TF03, YDLIDAR GS2, ZED Box 2, Gemini 2, 305 and 336, WHEELTEC H30 Mini and H30WP, Slamtec Aurora S, MaixSense A010 and A075V |
| H14 | XIAO Debug Mate, Adafruit's address translator LTC4316, Pimoroni's Breakout Garden |
| H15 | Yahboom's power board for a Raspberry Pi 5, 6 to 24 V in, and its chargers; DFRobot's emergency button FIT0156, solar chargers DFR0535 and DFR0580, wireless charging DFR0362, Seeed's modules for emergency stop and braking, 24 V and 48 V |
| R1 | DFRobot's hands ROB0142 and ROB0143, reBot T701 HT, Star Arm 102, StarAI Viola, Violin and Cello. FashionStar's shop shows the longest torque of a servo, not the rated one |
| R2 | Robot dogs are done since 2026-12-30: PiDog, WAVEGO, XGO with Dogzilla, Mini Pupper; Hiwonder's ROSDog and MechDog and Freenove's dog have no page yet. Hiwonder's prices are lowest without a computer: JetArm, JetAuto, JetRover, JetAcker, ROSOrin, RosPider, ROSDog, JetHexa, MentorPi, LanderPi, TurboPi, ArmPi, NexArm, TonyPi, SpiderPi, PuppyPi, AiNex. WonderDuck, a walking duck with training code and CAD, is open and new. Yahboom's shop has placeholder prices up to $100,000: take the version named. DOFBOT SE, Pi, Ultra, Pro and JetCobot; Dogzilla Lite and Ultra, Muto S2 and RS, Rider-Pi; Transbot SE, ROSMASTER A1, M1, R2, X3, M3 and M3 Pro, Raspbot V2, MicroROS-Pi5 |
| R3 | HEXFELLOW: MAVER X4 and L4, TRIGGER-A3, ARK, wheel module PCW-25, arm ARCHER |
| R4 | Atom S with 10 joints, Atom X with 17, StackForce Mini; HighTorque Mini Pi, Pi+ and Hi |
| T2 | DFRobot's USB isolator FIT0860, which protects a PC |

## 7. Resume here

**Stopped on 2026-12-30, on the owner's word.** H1 to H8, S1, S4, V1 and V2 are done and checked, and so are the boards of H9. Nothing else is half done but this:

### First: check the second part of H9

The page [AI accelerators](../wiki/components/computers/ai-accelerator.md) and its 14 rows are written, with links from six other pages. **No second person has compared them with the sources, and its author was stopped before they gave
a report.** A fresh child checks them, the lead puts in the corrections, sets H9 to done and commits. Look hardest at:

- the table "Which one, or none", because it is a judgement: does each pick follow from the figures?
- the measurements of Sixfab, which sells one of the four cards it compares;
- the prices and whether each card is in stock, above all Hailo's own cards and the AI HAT+ with 26 TOPS;
- "20 TOPS" in place of the 40 on the box for the Hailo-10H;
- what is said on ROS 2, on driver versions, and on Google Coral;
- "no robot policy": the same sentence was wrong for Qualcomm's chips;
- the 12 new pictures.

### Then, in this order

1. H10 together with V3: small boards, with their shapes in 3D.
2. H11, H12, H13, H14, H15. H12 also replaces the five rows of HighTorque with the maker's new generation.
3. R1, R2, R3, R4.
4. S2, S3, S5, S6.
5. T1 to T6, the lab tools.
6. V4, then every step N1, N2 and so on that came up.
7. One report at the end: what is new, what is missing and why, what the owner should look at before it is published.

The leads in section 6 say where each step begins. A large step, such as H13, is cut into parts by maker or by kind.

### How each step runs

1. One child researches and writes; never two at a time.
2. A fresh child opens the sources and compares every new number, price, version and link. It writes corrections and changes nothing itself.
3. The lead puts them in and runs `uv run tools/build_index.py`, `uv run tools/lint.py`, `uv run tools/build_site.py` and `uv run tools/site/search_test.py`.
   0 errors, 0 broken links; of the search questions only "esp32 drone" may fail.
4. The step is set to done with its date, one commit on `research`, a short report, then the next step.

A browser is Playwright's own, never the owner's Chrome. No push without the owner's word, and nothing on `main`: that publishes the site.

### What the owner decides or looks at before publishing

- May Espressif's 3D models be used? They are CC BY-SA 4.0, which the wiki does not allow for models yet.
- The guide [Choose a robot computer](../wiki/guides/choose-a-robot-computer.md) has a new answer when only a ready-made detector runs on the robot.
- [AGENTS.md](../AGENTS.md) has a new line on CAD files and the word "camera" in one line: every agent reads them.
- The Bangla voices named in [the plan](plan.md) must be heard by somebody whose first language is Bangla.
- The parts in 3D were tried in Chromium only: open one in Safari, in Firefox and on a real phone.

### To start

```text
Read AGENTS.md, templates/README.md, docs/frontmatter.md and docs/research-list.md. You lead the research; child agents do it.
Make the branch research from main if it is not there, and check that git status is clean. Then go on at section 7, "Resume here": first the open check of H9, then H10, and so on
until no step is open. The rules in section 2 hold. One commit for each step on research. Do not push.
```
