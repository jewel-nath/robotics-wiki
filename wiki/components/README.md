# Components

What ends up in the robot. Each folder has a list of its models with their figures, today's price and the robots that use them.

<!-- index:start -->
| Folder | About | Kinds, with their number of models | Models | Pages |
|---|---|---|---|---|
| [Microcontrollers](microcontrollers/README.md) | small chips and boards that run one program and drive pins | [Microcontroller chip](microcontrollers/README.md#microcontroller-chip) 4, [Microcontroller board](microcontrollers/README.md#microcontroller-board) 13, [Board with a screen](microcontrollers/README.md#board-with-a-screen) 5, [Robot controller](microcontrollers/README.md#robot-controller) 5 | 27 | 8 |
| [Computers](computers/README.md) | run Linux, cameras, maps and AI models | [Single-board computer](computers/README.md#single-board-computer) 7, [GPU module](computers/README.md#gpu-module) 10, [Mini PC](computers/README.md#mini-pc) 5, [AI accelerator](computers/README.md#ai-accelerator) 2 | 24 | 3 |
| [Motors](motors/README.md) | turn or push something | [Bus servo](motors/README.md#bus-servo) 35, [PWM servo](motors/README.md#pwm-servo) 9, [Gear motor](motors/README.md#gear-motor) 17, [Hub motor](motors/README.md#hub-motor) 13, [Joint motor](motors/README.md#joint-motor) 7, [BLDC motor](motors/README.md#bldc-motor) 3, [Swerve module](motors/README.md#swerve-module) 1 | 85 | 13 |
| [Motor drivers](motor-drivers/README.md) | stand between the brain and the motors | [DC motor driver](motor-drivers/README.md#dc-motor-driver) 12, [BLDC motor driver](motor-drivers/README.md#bldc-motor-driver) 6, [Servo adapter](motor-drivers/README.md#servo-adapter) 13 | 31 | 5 |
| [Sensors](sensors/README.md) | measure the robot or the world around it | [Camera](sensors/README.md#camera) 16, [Depth camera](sensors/README.md#depth-camera) 16, [2D lidar](sensors/README.md#2d-lidar) 15, [3D lidar](sensors/README.md#3d-lidar) 6, [IMU](sensors/README.md#imu) 10, [Distance sensor](sensors/README.md#distance-sensor) 12, [Encoder](sensors/README.md#encoder) 7, [Force sensor](sensors/README.md#force-sensor) 6, [GPS receiver](sensors/README.md#gps-receiver) 5, [Touch sensor](sensors/README.md#touch-sensor) 6, [Current sensor](sensors/README.md#current-sensor) 6, [Air and climate sensor](sensors/README.md#air-and-climate-sensor) 6 | 111 | 19 |
| [Power](power/README.md) | store, change, share and cut the electricity | [Battery](power/README.md#battery) 14, [BMS](power/README.md#bms) 5, [Voltage converter](power/README.md#voltage-converter) 13, [Fuse](power/README.md#fuse) 6, [Emergency stop](power/README.md#emergency-stop) 4, [Connector and wire](power/README.md#connector-and-wire) 4 | 46 | 6 |
<!-- index:end -->

## Not sure which kind you need?

Start with a guide: [base and motors](../guides/choose-a-base-and-its-motors.md), [joint motor](../guides/choose-a-joint-motor.md),
[lidar and depth camera](../guides/choose-a-lidar-and-a-depth-camera.md), [computer](../guides/choose-a-robot-computer.md),
[microcontroller](../guides/choose-an-mcu-and-firmware-stack.md), [lift](../guides/choose-a-lift.md) or
[battery, fuses and emergency stop](../guides/size-the-power-and-the-emergency-stop.md).

## How these lists are kept

- The folders, and the kinds that belong in each: `component_folders` and `component_kinds` in [tools/words.yaml](../../tools/words.yaml).
- The models: `models.yaml` in each folder, one row for each. A page is written only where there is more to say than a row holds.
- The makers: [sources/makers.yaml](../../sources/makers.yaml). A new company gets its entry there first.
- Template: [templates/part.md](../../templates/part.md). Name a file `<maker>-<family>.md`: `espressif-esp32-s3.md`.
- The keys of the figures, with their units, are one fixed list, `spec_keys` in the same file, so that models can be compared.
- Every price is dated and sourced.
- "Used in" comes from the `stack` of the robots' pages.
