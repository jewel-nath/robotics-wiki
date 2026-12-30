# Components

What ends up in the robot. Each folder has a list of its models with their figures, today's price and the robots that use them.

<!-- index:start -->
| Folder | About | Kinds, with their number of models | Models | Pages |
|---|---|---|---|---|
| [Microcontrollers](microcontrollers/README.md) | small chips and boards that run one program and drive pins | [Microcontroller chip](microcontrollers/README.md#microcontroller-chip) 4, [Microcontroller board](microcontrollers/README.md#microcontroller-board) 59, [Board with a screen](microcontrollers/README.md#board-with-a-screen) 15, [Robot controller](microcontrollers/README.md#robot-controller) 14 | 92 | 13 |
| [Computers](computers/README.md) | run Linux, cameras, maps and AI models | [Single-board computer](computers/README.md#single-board-computer) 33, [GPU module](computers/README.md#gpu-module) 36, [Carrier board](computers/README.md#carrier-board) 10, [Mini PC](computers/README.md#mini-pc) 13, [AI accelerator](computers/README.md#ai-accelerator) 14 | 106 | 11 |
| [Motors](motors/README.md) | turn or push something | [Bus servo](motors/README.md#bus-servo) 53, [PWM servo](motors/README.md#pwm-servo) 19, [Gear motor](motors/README.md#gear-motor) 23, [Hub motor](motors/README.md#hub-motor) 13, [Joint motor](motors/README.md#joint-motor) 23, [BLDC motor](motors/README.md#bldc-motor) 6, [Coreless motor](motors/README.md#coreless-motor) 2, [Swerve module](motors/README.md#swerve-module) 1 | 140 | 14 |
| [Motor drivers](motor-drivers/README.md) | stand between the brain and the motors | [DC motor driver](motor-drivers/README.md#dc-motor-driver) 21, [BLDC motor driver](motor-drivers/README.md#bldc-motor-driver) 12, [Servo adapter](motor-drivers/README.md#servo-adapter) 21 | 54 | 7 |
| [Sensors](sensors/README.md) | measure the robot or the world around it | [Camera](sensors/README.md#camera) 31, [Smart camera](sensors/README.md#smart-camera) 28, [Depth camera](sensors/README.md#depth-camera) 24, [2D lidar](sensors/README.md#2d-lidar) 18, [3D lidar](sensors/README.md#3d-lidar) 8, [IMU](sensors/README.md#imu) 18, [Distance sensor](sensors/README.md#distance-sensor) 28, [Colour sensor](sensors/README.md#colour-sensor) 3, [Presence and gesture sensor](sensors/README.md#presence-and-gesture-sensor) 7, [Optical flow sensor](sensors/README.md#optical-flow-sensor) 4, [Encoder](sensors/README.md#encoder) 9, [Force sensor](sensors/README.md#force-sensor) 6, [GPS receiver](sensors/README.md#gps-receiver) 7, [Touch sensor](sensors/README.md#touch-sensor) 7, [Current sensor](sensors/README.md#current-sensor) 7, [Air and climate sensor](sensors/README.md#air-and-climate-sensor) 9 | 214 | 27 |
| [Power](power/README.md) | store, change, share and cut the electricity | [Battery](power/README.md#battery) 17, [BMS](power/README.md#bms) 5, [Voltage converter](power/README.md#voltage-converter) 23, [Power supply](power/README.md#power-supply) 3, [Fuse](power/README.md#fuse) 6, [Emergency stop](power/README.md#emergency-stop) 8, [Connector and wire](power/README.md#connector-and-wire) 9 | 71 | 6 |
| [Communication](communication/README.md) | carry data between boards, or by radio | [CAN](communication/README.md#can) 15, [RS485](communication/README.md#rs485) 6, [Sensor plugs](communication/README.md#sensor-plugs) 24, [Camera link](communication/README.md#camera-link) 6, [Wi-Fi and Bluetooth](communication/README.md#wi-fi-and-bluetooth) 2, [LoRa](communication/README.md#lora) 4, [RC receiver](communication/README.md#rc-receiver) 3, [Mobile network](communication/README.md#mobile-network) 2 | 62 | 5 |
| [Displays and audio](displays-audio/README.md) | what people see, hear and press | [Screen](displays-audio/README.md#screen) 9, [LED](displays-audio/README.md#led) 3, [Speaker](displays-audio/README.md#speaker) 5, [Microphone](displays-audio/README.md#microphone) 19, [Button](displays-audio/README.md#button) 3, [Joystick](displays-audio/README.md#joystick) 3 | 42 | 3 |
| [Mechanical](mechanical/README.md) | wheels, bearings, frames, fasteners and grippers | [Wheel](mechanical/README.md#wheel) 13, [Caster](mechanical/README.md#caster) 3, [Gearbox](mechanical/README.md#gearbox) 1, [Bearing](mechanical/README.md#bearing) 5, [Belt and pulley](mechanical/README.md#belt-and-pulley) 2, [Extrusion](mechanical/README.md#extrusion) 2, [Frame part](mechanical/README.md#frame-part) 6, [Gripper](mechanical/README.md#gripper) 4, [Screw](mechanical/README.md#screw) 3, [Sheet](mechanical/README.md#sheet) 3 | 42 | 4 |
<!-- index:end -->

## Not sure which kind you need?

Start with a guide: [base and motors](../guides/choose-a-base-and-its-motors.md), [joint motor](../guides/choose-a-joint-motor.md),
[lidar and depth camera](../guides/choose-a-lidar-and-a-depth-camera.md), [computer](../guides/choose-a-robot-computer.md),
[microcontroller](../guides/choose-an-mcu-and-firmware-stack.md), [lift](../guides/choose-a-lift.md) or
[battery, fuses and emergency stop](../guides/size-the-power-and-the-emergency-stop.md).

## Do you draw a case or a mount?

[CAD files of components](cad/README.md) has the maker's STEP file for many of them, and for boards the holes, the outline and the heights as numbers.

## How these lists are kept

- The folders, and the kinds that belong in each: `component_folders` and `component_kinds` in [tools/words.yaml](../../tools/words.yaml).
- The models: `models.yaml` in each folder, one row for each. A page is written only where there is more to say than a row holds.
- The makers: [sources/makers.yaml](../../sources/makers.yaml). A new company gets its entry there first.
- Template: [templates/part.md](../../templates/part.md). Name a file `<maker>-<family>.md`: `espressif-esp32-s3.md`.
- The keys of the figures, with their units, are one fixed list, `spec_keys` in the same file, so that models can be compared.
- Every price is dated and sourced.
- "Used in" comes from the `stack` of the robots' pages.
