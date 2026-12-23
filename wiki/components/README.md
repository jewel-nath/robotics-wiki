# Components

What ends up in the robot, with the robots that use each one. Not sure which kind you need? Start with a guide:
[base and motors](../guides/choose-a-base-and-its-motors.md), [joint motor](../guides/choose-a-joint-motor.md),
[lidar and depth camera](../guides/choose-a-lidar-and-a-depth-camera.md), [computer](../guides/choose-a-robot-computer.md),
[microcontroller](../guides/choose-an-mcu-and-firmware-stack.md), [lift](../guides/choose-a-lift.md) or
[battery, fuses and emergency stop](../guides/size-the-power-and-the-emergency-stop.md).

<!-- index:start -->
## Microcontrollers

| Component | Kind | Maker | Bus or plug | Cost from | Used in | Verified |
|---|---|---|---|---|---|---|
| [Arduino Mega 2560 Rev3](microcontrollers/arduino-mega-2560.md) | Microcontroller board | Arduino | UART, I2C, SPI, USB | $49.90 (2026-11-27) | [BCN3D Moveo](../robots/bcn3d-moveo.md), [InMoov](../robots/inmoov.md), [Thor](../robots/angellm-thor.md) | 2026-11-27 |
| [Espressif ESP32-S3](microcontrollers/espressif-esp32-s3.md) | Microcontroller chip | Espressif | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth, SDIO | $19.95 (2026-11-27) | [Aero Hand Open](../robots/aero-hand-open.md), [Coglet](../robots/coglet.md), [MOSS](../robots/moss.md), [ROSMO](../robots/rosmo.md), [Sesame](../robots/sesame.md), [Stack-chan](../robots/stack-chan.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](../robots/yahboom-microros-cars.md) | 2026-11-27 |
| [PJRC Teensy 4.1](microcontrollers/pjrc-teensy-4-1.md) | Microcontroller board | PJRC | UART, I2C, SPI, CAN, USB, ethernet, SDIO | $31.50 (2026-11-27) | — | 2026-11-27 |
| [Raspberry Pi RP2040](microcontrollers/raspberry-pi-rp2040.md) | Microcontroller chip | Raspberry Pi | UART, I2C, SPI, USB | $4 (2026-11-27) | [Coglet](../robots/coglet.md), [Kayra](../robots/kayra.md), [Nori A3](../robots/nori-a3.md) | 2026-11-27 |
| [ROBOTIS OpenCR 1.0](microcontrollers/robotis-opencr.md) | Robot controller | ROBOTIS | UART, I2C, SPI, CAN, USB | $247.14 (2026-11-27) | [OpenManipulator-X](../robots/openmanipulator-x.md), [ROBOTIS OP3](../robots/robotis-op3.md), [TurtleBot3](../robots/turtlebot3.md) | 2026-11-27 |
| [ST NUCLEO-F446RE](microcontrollers/st-nucleo-f446re.md) | Microcontroller board | STMicroelectronics | UART, I2C, SPI, CAN, USB | $18.82 (2026-11-27) | — | 2026-11-27 |
| [Waveshare ESP32-S3-Touch-LCD-1.54](microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md) | Board with a screen | Waveshare | USB, I2C, UART, SPI, Wi-Fi, bluetooth | $18.99 (2026-12-24) | — | 2026-12-24 |

## Computers

| Component | Kind | Maker | Bus or plug | Cost from | Used in | Verified |
|---|---|---|---|---|---|---|
| [NVIDIA Jetson Orin and Thor](computers/nvidia-jetson-orin.md) | GPU module | NVIDIA | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | $399 (2026-12-23) | [Booster T1](../robots/booster-t1.md), [F1TENTH](../robots/f1tenth.md), [Haller](../robots/haller.md), [MABEL](../robots/mabel.md), [MOSS](../robots/moss.md), [OpenAMRobot 2.0](../robots/openamrobot.md), [ROBOTIS AI Worker](../robots/robotis-ai-worker.md), [ToddlerBot](../robots/toddlerbot.md), [Unitree G1](../robots/unitree-g1.md), [Unitree Go1 and Go2](../robots/unitree-go2.md), [Unitree H1 and H1-2](../robots/unitree-h1.md), [XLeRobot-Pro](../robots/xlerobot-pro.md), [YOR](../robots/yor.md) | 2026-12-23 |
| [Raspberry Pi 5](computers/raspberry-pi.md) | Single-board computer | Raspberry Pi | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, UART, I2C, SPI, GPIO | $175 (2026-12-23) | [AlohaMini and AlohaMini2](../robots/alohamini.md), [LeKiwi](../robots/lekiwi.md), [MABEL](../robots/mabel.md), [MOSS](../robots/moss.md), [Nori A3](../robots/nori-a3.md), [OHHO OmniBot](../robots/ohho-omnibot.md), [OpenAMRobot 2.0](../robots/openamrobot.md), [Stanford Pupper v3](../robots/pupper-v3.md), [XLeRobot](../robots/xlerobot.md), [YOR](../robots/yor.md) | 2026-12-23 |

## Motors

| Component | Kind | Maker | Bus or plug | Cost from | Used in | Verified |
|---|---|---|---|---|---|---|
| [Damiao DM-J joint motors](motors/damiao-dm-j.md) | Joint motor | Damiao | CAN | $120 (2026-12-23) | [MABEL](../robots/mabel.md), [Pixel](../robots/cmu-pixel.md) | 2026-12-23 |
| [Feetech STS3215](motors/feetech-sts3215.md) | Bus servo | Feetech | TTL bus | $16.99 (2026-12-23) | [AM-ARM200](../robots/am-arm200.md), [AhaRobot](../robots/aharobot.md), [AlohaMini and AlohaMini2](../robots/alohamini.md), [Haller](../robots/haller.md), [LeKiwi](../robots/lekiwi.md), [MOSS](../robots/moss.md), [Nori A3](../robots/nori-a3.md), [OHHO OmniBot](../robots/ohho-omnibot.md), [Open Duck Mini v2](../robots/open-duck-mini.md), [Robonine parallel gripper for SO-ARM100 and SO-ARM101](../robots/robonine-parallel-gripper.md), [SO-101](../robots/so-101.md), [SO-ARM 102](../robots/so-arm-102.md), [XLeRobot](../robots/xlerobot.md), [XLeRobot-Pro](../robots/xlerobot-pro.md) | 2026-12-23 |
| [Hobby PWM servos (SG90, MG90S, MG996R)](motors/pwm-servo.md) | PWM servo | TowerPro | PWM | $5.95 (2026-12-23) | [BCN3D Moveo](../robots/bcn3d-moveo.md), [InMoov](../robots/inmoov.md), [Kayra](../robots/kayra.md), [Open Duck Mini v2](../robots/open-duck-mini.md), [Petoi Nybble and Bittle](../robots/petoi-nybble-bittle.md), [Sesame](../robots/sesame.md), [Stack-chan](../robots/stack-chan.md), [Thor](../robots/angellm-thor.md) | 2026-12-23 |
| [Hoverboard hub motor](motors/hoverboard-hub-motor.md) | Hub motor | — | hall | — | [AhaRobot](../robots/aharobot.md), [XLeRobot](../robots/xlerobot.md) | 2026-12-23 |
| [REV 3 in MAXSwerve module](motors/rev-maxswerve.md) | Swerve module | REV Robotics | CAN, PWM, USB | $275 (2026-12-23) | [MABEL](../robots/mabel.md), [YOR](../robots/yor.md) | 2026-12-23 |
| [ROBOTIS Dynamixel X series](motors/robotis-dynamixel-x.md) | Bus servo | ROBOTIS | TTL bus, RS485 | $27.49 (2026-12-23) | [ALOHA and ALOHA 2](../robots/aloha.md), [Hello Robot Stretch](../robots/hello-robot-stretch.md), [Interbotix LoCoBot](../robots/locobot.md), [Interbotix X-Series arms](../robots/interbotix-x-series-arms.md), [Koch v1.1](../robots/koch-v1-1.md), [LEAP Hand](../robots/leap-hand.md), [MABEL](../robots/mabel.md), [Microban](../robots/microban.md), [OpenManipulator-X](../robots/openmanipulator-x.md), [ROBOTIS AI Worker](../robots/robotis-ai-worker.md), [ROBOTIS OP3](../robots/robotis-op3.md), [RUKA](../robots/ruka.md), [Reachy Mini](../robots/reachy-mini.md), [Stack-chan](../robots/stack-chan.md), [ToddlerBot](../robots/toddlerbot.md), [TurtleBot3](../robots/turtlebot3.md), [YOR](../robots/yor.md) | 2026-12-23 |
| [Small DC gear motors (TT, N20, 37 mm)](motors/dc-gear-motor.md) | Gear motor | — | PWM, quadrature encoder | $16.50 (2026-12-23) | [FastBot](../robots/fastbot.md), [MOSS](../robots/moss.md), [Makerspet Mini, Loki, Fido and Snoopy](../robots/makerspet.md), [NanoSaur](../robots/nanosaur.md), [OpenBot](../robots/openbot.md), [ROSMO](../robots/rosmo.md), [Robot Soccer Kit](../robots/robot-soccer-kit.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](../robots/yahboom-microros-cars.md) | 2026-12-23 |
| [Waveshare DDSM115 direct-drive wheel](motors/waveshare-ddsm115.md) | Hub motor | Waveshare | RS485 | $64.99 (2026-12-23) | — | 2026-12-23 |
| [ZLTECH ZLLG hub servo motors](motors/zltech-zllg.md) | Hub motor | ZLTECH (Shenzhen ZhongLing) | hall, quadrature encoder | $110 (2026-12-23) | [OpenAMRobot 2.0](../robots/openamrobot.md) | 2026-12-23 |

## Motor drivers

| Component | Kind | Maker | Bus or plug | Cost from | Used in | Verified |
|---|---|---|---|---|---|---|
| [ODrive motor controllers (S1, Pro, Micro)](motor-drivers/odrive.md) | BLDC motor driver | ODrive Robotics | CAN, USB, UART, step dir, RS485 encoder, SPI encoder, hall | $149 (2026-12-23) | [AhaRobot](../robots/aharobot.md), [XLeRobot](../robots/xlerobot.md) | 2026-12-23 |
| [Small DC motor drivers (DRV8833, TB6612FNG, L298N, BTS7960)](motor-drivers/dc-motor-driver.md) | DC motor driver | Texas Instruments, Toshiba, STMicroelectronics, Infineon | PWM | $4.95 (2026-12-23) | [FastBot](../robots/fastbot.md), [MABEL](../robots/mabel.md), [MOSS](../robots/moss.md), [YOR](../robots/yor.md) | 2026-12-23 |
| [ZLTECH ZLAC8015D](motor-drivers/zltech-zlac8015d.md) | BLDC motor driver | ZLTECH (Shenzhen ZhongLing) | CAN, RS485 | — | [OpenAMRobot 2.0](../robots/openamrobot.md) | 2026-12-23 |

## Sensors

| Component | Kind | Maker | Bus or plug | Cost from | Used in | Verified |
|---|---|---|---|---|---|---|
| [CEVA BNO085 IMU](sensors/ceva-bno085.md) | IMU | CEVA | I2C, SPI, UART | $29.50 (2026-12-23) | [Berkeley Humanoid Lite](../robots/berkeley-humanoid-lite.md), [Hello Robot Stretch](../robots/hello-robot-stretch.md), [MABEL](../robots/mabel.md), [Stanford Doggo](../robots/stanford-doggo.md), [Stanford Pupper v3](../robots/pupper-v3.md), [ToddlerBot](../robots/toddlerbot.md) | 2026-12-23 |
| [LDROBOT LD19](sensors/ldrobot-ld19.md) | 2D lidar | LDROBOT | UART | $95.99 (2026-12-23) | [Makerspet Mini, Loki, Fido and Snoopy](../robots/makerspet.md), [ROSMO](../robots/rosmo.md) | 2026-12-23 |
| [Livox Mid-360](sensors/livox-mid-360.md) | 3D lidar | Livox | ethernet | $979 (2026-09-21) | [Pixel](../robots/cmu-pixel.md), [Unitree G1](../robots/unitree-g1.md) | 2026-12-23 |
| [Luxonis OAK-D cameras](sensors/luxonis-oak-d.md) | Depth camera | Luxonis | USB | $269 (2026-12-23) | [InMoov](../robots/inmoov.md), [TurtleBot](../robots/turtlebot.md) | 2026-12-23 |
| [Orbbec Gemini 330 depth cameras](sensors/orbbec-gemini-330.md) | Depth camera | Orbbec | USB | $264 (2026-12-23) | [OpenAMRobot 2.0](../robots/openamrobot.md) | 2026-12-23 |
| [RealSense D400 depth cameras](sensors/realsense-d400.md) | Depth camera | RealSense | USB | $399 (2026-12-23) | [ALOHA and ALOHA 2](../robots/aloha.md), [AgiBot X1](../robots/agibot-x1.md), [Agility Digit](../robots/agility-digit.md), [F1TENTH](../robots/f1tenth.md), [Fourier GR-1 and GR-2](../robots/fourier-gr-1.md), [Haller](../robots/haller.md), [Hello Robot Stretch](../robots/hello-robot-stretch.md), [Interbotix LoCoBot](../robots/locobot.md), [Kinova Gen3, Gen3 lite and Gen2](../robots/kinova-gen3.md), [MABEL](../robots/mabel.md), [MOSS](../robots/moss.md), [NanoSaur](../robots/nanosaur.md), [Pixel](../robots/cmu-pixel.md), [ROBOTIS AI Worker](../robots/robotis-ai-worker.md), [Unitree A1, Aliengo and Laikago](../robots/unitree-a1.md), [Unitree G1](../robots/unitree-g1.md), [XLeRobot](../robots/xlerobot.md), [XLeRobot-Pro](../robots/xlerobot-pro.md) | 2026-12-23 |
| [SLAMTEC RPLIDAR](sensors/slamtec-rplidar.md) | 2D lidar | SLAMTEC | UART, USB | $79.99 (2026-12-23) | [Haller](../robots/haller.md), [Interbotix LoCoBot](../robots/locobot.md), [MOSS](../robots/moss.md), [OpenAMRobot 2.0](../robots/openamrobot.md), [TurtleBot](../robots/turtlebot.md) | 2026-12-23 |
| [Stereolabs ZED cameras](sensors/stereolabs-zed.md) | Depth camera | Stereolabs | USB, GMSL2 | $399 (2026-12-23) | [NanoSaur](../robots/nanosaur.md), [OpenAMRobot 2.0](../robots/openamrobot.md), [ROBOTIS AI Worker](../robots/robotis-ai-worker.md), [YOR](../robots/yor.md) | 2026-12-23 |
<!-- index:end -->

## How this list is kept

- The folders, and the kinds that belong in each: `component_folders` and `component_kinds` in [tools/words.yaml](../../tools/words.yaml).
- The makers: [sources/makers.yaml](../../sources/makers.yaml). A new company gets its entry there first.
- Template: [templates/part.md](../../templates/part.md). Name a file `<maker>-<model>.md`: `espressif-esp32-s3.md`.
- Put units in spec keys (`stall_torque_kgcm`, `voltage_v`) so tables can compare them.
- Every price is dated and sourced.
- "Used in" comes from the `stack` of the robots' pages.
