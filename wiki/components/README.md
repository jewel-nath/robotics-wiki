# Components

What ends up in the robot, with the robots that use each one. Not sure which kind you need? Start with a guide:
[base and motors](../guides/choose-a-base-and-its-motors.md), [joint motor](../guides/choose-a-joint-motor.md),
[lidar and depth camera](../guides/choose-a-lidar-and-a-depth-camera.md), [computer](../guides/choose-a-robot-computer.md),
[microcontroller](../guides/choose-an-mcu-and-firmware-stack.md), [lift](../guides/choose-a-lift.md) or
[battery, fuses and emergency stop](../guides/size-the-power-and-the-emergency-stop.md).

<!-- index:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day. "Used in" counts a page's whole family and stands at its first model. A model without a link has no page of its own.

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

### Bus servo

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [STS3215, 12 V (ST-3215-C018)](motors/feetech-sts3215.md) | Feetech | The joint motor of most low-cost open arms | rated torque 0.98 N·m, stall torque 2.94 N·m, no-load speed 45 rpm, supply 4-14 V, stall current 2.7 A | TTL bus | [$16.99](https://www.waveshare.com/st3215-servo.htm), 2026-12-23 | [2026-12-23](https://www.feetechrc.com/525603.html) | [AM-ARM200](../robots/am-arm200.md), [AhaRobot](../robots/aharobot.md), [AlohaMini and AlohaMini2](../robots/alohamini.md), [Haller](../robots/haller.md), [LeKiwi](../robots/lekiwi.md), [MOSS](../robots/moss.md), [Nori A3](../robots/nori-a3.md), [OHHO OmniBot](../robots/ohho-omnibot.md), [Open Duck Mini v2](../robots/open-duck-mini.md), [Robonine parallel gripper for SO-ARM100 and SO-ARM101](../robots/robonine-parallel-gripper.md), [SO-101](../robots/so-101.md), [SO-ARM 102](../robots/so-arm-102.md), [XLeRobot](../robots/xlerobot.md), [XLeRobot-Pro](../robots/xlerobot-pro.md) |
| [STS3215, 7.4 V](motors/feetech-sts3215.md) | Feetech | The same servo for a lower voltage; with other gears it makes the leader arm of the SO-101 | stall torque 1.91 N·m, no-load speed 52 rpm, supply 4-7.4 V, stall current 2.5 A, counts a turn 4,096 | TTL bus | [$13.89](https://github.com/TheRobotStudio/SO-ARM100), 2026-12-23, marketplace | [2026-12-23](https://www.waveshare.com/st3215-servo.htm), a seller's figures | as for STS3215, 12 V (ST-3215-C018) |
| [STS3250 (ST-3250-C001)](motors/feetech-sts3215.md) | Feetech | A stronger servo in the size of the STS3215, with an aluminium case | rated torque 1.57 N·m, stall torque 4.9 N·m, no-load speed 75 rpm, supply 6-12 V, stall current 4.2 A | TTL bus | — | [2026-12-23](https://www.feetechrc.com/562636.html) | as for STS3215, 12 V (ST-3215-C018) |
| [Dynamixel XL330-M288-T](motors/robotis-dynamixel-x.md) | ROBOTIS | An 18 g smart servo that takes a torque command, for fingers, heads and desk robots | stall torque 0.52 N·m, no-load speed 103 rpm, supply 3.7-6 V, stall current 1.47 A, counts a turn 4,096 | TTL bus | [$27.49](https://robotis.us/products/dynamixel-xl330-m288-t), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/) | [ALOHA and ALOHA 2](../robots/aloha.md), [Hello Robot Stretch](../robots/hello-robot-stretch.md), [Interbotix LoCoBot](../robots/locobot.md), [Interbotix X-Series arms](../robots/interbotix-x-series-arms.md), [Koch v1.1](../robots/koch-v1-1.md), [LEAP Hand](../robots/leap-hand.md), [MABEL](../robots/mabel.md), [Microban](../robots/microban.md), [OpenManipulator-X](../robots/openmanipulator-x.md), [ROBOTIS AI Worker](../robots/robotis-ai-worker.md), [ROBOTIS OP3](../robots/robotis-op3.md), [RUKA](../robots/ruka.md), [Reachy Mini](../robots/reachy-mini.md), [Stack-chan](../robots/stack-chan.md), [ToddlerBot](../robots/toddlerbot.md), [TurtleBot3](../robots/turtlebot3.md), [YOR](../robots/yor.md) |
| [Dynamixel XC330-M288-T](motors/robotis-dynamixel-x.md) | ROBOTIS | The size of the XL330 with metal gears and more torque | stall torque 0.93 N·m, no-load speed 81 rpm, supply 3.7-6 V, stall current 1.8 A, counts a turn 4,096 | TTL bus | [$103.39](https://robotis.us/products/dynamixel-xc330-m288-t), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/) | as for Dynamixel XL330-M288-T |
| [Dynamixel XL430-W250-T](motors/robotis-dynamixel-x.md) | ROBOTIS | The best value of the series, for desk arms and small wheels; no torque command | stall torque 1.4 N·m, no-load speed 57 rpm, supply 6.5-12 V, stall current 1.3 A, counts a turn 4,096 | TTL bus | [$27.50](https://robotis.us/products/dynamixel-xl430-w250-t), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/) | as for Dynamixel XL330-M288-T |
| [Dynamixel XC430-W240-T](motors/robotis-dynamixel-x.md) | ROBOTIS | The size of the XL430 with metal gears; no torque command | stall torque 1.9 N·m, no-load speed 70 rpm, supply 6.5-14.8 V, stall current 1.4 A, counts a turn 4,096 | TTL bus | — | [2026-12-23](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/) | as for Dynamixel XL330-M288-T |
| [Dynamixel XM430-W350](motors/robotis-dynamixel-x.md) | ROBOTIS | A metal smart servo that takes a torque command, for arms and grippers in research | stall torque 4.1 N·m, no-load speed 46 rpm, supply 10-14.8 V, stall current 2.3 A, counts a turn 4,096 | TTL bus, RS485 | [$310.39](https://robotis.us/products/dynamixel-xm430-w350-t), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/) | as for Dynamixel XL330-M288-T |
| [Dynamixel XM540-W270](motors/robotis-dynamixel-x.md) | ROBOTIS | The strongest of the series here, for shoulders and elbows | stall torque 10.6 N·m, no-load speed 30 rpm, supply 10-14.8 V, stall current 4.4 A, counts a turn 4,096 | TTL bus, RS485 | [$482.89](https://robotis.us/products/dynamixel-xm540-w270-t), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/) | as for Dynamixel XL330-M288-T |

### PWM servo

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [SG90](motors/pwm-servo.md) | TowerPro | The 9 g plastic servo for faces, ears and light flaps | stall torque 0.18 N·m, no-load speed 100 rpm, supply 4.8-6 V, mass 9 g | PWM | — | [2026-12-23](https://towerpro.com.tw/product/sg90-7/) | [BCN3D Moveo](../robots/bcn3d-moveo.md), [InMoov](../robots/inmoov.md), [Kayra](../robots/kayra.md), [Open Duck Mini v2](../robots/open-duck-mini.md), [Petoi Nybble and Bittle](../robots/petoi-nybble-bittle.md), [Sesame](../robots/sesame.md), [Stack-chan](../robots/stack-chan.md), [Thor](../robots/angellm-thor.md) |
| [MG90S](motors/pwm-servo.md) | TowerPro | The size of the SG90 with metal gears | stall torque 0.18 N·m, no-load speed 100 rpm, mass 13.4 g | PWM | — | [2026-12-23](https://towerpro.com.tw/product/mg90s-3/) | as for SG90 |
| [MG996R](motors/pwm-servo.md) | TowerPro | The standard-size servo with metal gears, for small legs and arms | stall torque 1.08 N·m, no-load speed 53 rpm, supply 4.8-6 V, stall current 1.4 A, mass 55 g | PWM | — | [2026-12-23](https://towerpro.com.tw/product/mg996r/) | as for SG90 |
| [SG92R](motors/pwm-servo.md) | TowerPro | A 9 g servo like the SG90, as Adafruit sells it | mass 9 g | PWM | [$5.95](https://www.adafruit.com/product/169), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/169), a seller's figures | as for SG90 |
| [MG90D](motors/pwm-servo.md) | TowerPro | A 13 g servo with metal gears, as Adafruit sells it | mass 13 g | PWM | [$9.95](https://www.adafruit.com/product/1143), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/1143), a seller's figures | as for SG90 |
| [Standard servo, metal gears (1142)](motors/pwm-servo.md) | Adafruit | A standard-size servo with metal gears, from a shop that ships worldwide | stall torque 1 N·m | PWM | [$19.95](https://www.adafruit.com/product/1142), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/1142) | as for SG90 |

### Gear motor

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [TT motor, 200 rpm (3777)](motors/dc-gear-motor.md) | Adafruit | The yellow plastic gear motor of the smallest robots, without an encoder | no-load speed 185 rpm, supply 3-6 V, stall current 1.2 A | PWM | [$2.95](https://www.adafruit.com/product/3777), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/3777) | [FastBot](../robots/fastbot.md), [MOSS](../robots/moss.md), [Makerspet Mini, Loki, Fido and Snoopy](../robots/makerspet.md), [NanoSaur](../robots/nanosaur.md), [OpenBot](../robots/openbot.md), [ROSMO](../robots/rosmo.md), [Robot Soccer Kit](../robots/robot-soccer-kit.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](../robots/yahboom-microros-cars.md) |
| [N20 with encoder, 6 V, 1:50 (4638)](motors/dc-gear-motor.md) | Adafruit | A thumb-sized metal gear motor with an encoder, for robots of about 2 kg | supply 6 V, gear ratio 50 | PWM, quadrature encoder | [$12.50](https://www.adafruit.com/product/4638), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/4638) | as for TT motor, 200 rpm (3777) |
| [Micro metal gearmotor HPCB 12 V, 100:1](motors/dc-gear-motor.md) | Pololu | A thumb-sized metal gear motor with long-life brushes | stall torque 0.13 N·m, no-load speed 330 rpm, supply 12 V, stall current 0.75 A, gear ratio 100 | PWM | — | [2026-12-23](https://www.pololu.com/category/60/micro-metal-gearmotors) | as for TT motor, 200 rpm (3777) |
| [37D gearmotor with encoder, 12 V, 30:1 (4752)](motors/dc-gear-motor.md) | Pololu | A 37 mm metal gear motor with an encoder, for the wheels of robots up to about 6 kg | stall torque 1.4 N·m, no-load speed 330 rpm, supply 12 V, stall current 5.5 A, gear ratio 30 | PWM, quadrature encoder | [$60.95](https://www.pololu.com/product/4752), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/4752) | as for TT motor, 200 rpm (3777) |
| [12 V metal gear motor with encoder, 43.8:1 (FIT0186)](motors/dc-gear-motor.md) | DFRobot | A cheaper 37 mm metal gear motor with an encoder | no-load speed 251 rpm, supply 12 V, gear ratio 43.8 | PWM, quadrature encoder | [$16.50](https://www.dfrobot.com/product-634.html), 2026-12-23 | [2026-12-23](https://www.dfrobot.com/product-634.html) | as for TT motor, 200 rpm (3777) |

### Hub motor

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [6.5 inch hoverboard wheel](motors/hoverboard-hub-motor.md) | — | The cheapest strong wheel, new or from a broken hoverboard; it needs a motor controller | speed constant 16 rpm/V, counts a turn 90, wheel 165 mm | hall | — | [2026-12-23](https://docs.odriverobotics.com/v/0.5.6/hoverboard.html), a user's figures | [AhaRobot](../robots/aharobot.md), [XLeRobot](../robots/xlerobot.md) |
| [DDSM115](motors/waveshare-ddsm115.md) | Waveshare | A wheel with motor, driver and encoder inside, and no gearbox | rated torque 0.96 N·m, stall torque 2.0 N·m, rated speed 115 rpm, no-load speed 200 rpm, supply 12-24 V | RS485 | [$64.99](https://www.waveshare.com/ddsm115.htm), 2026-12-23 | [2026-12-23](https://www.waveshare.com/ddsm115.htm) | — |
| [DDSM350-CT](motors/waveshare-ddsm115.md) | Waveshare | A larger wheel of the same kind, on CAN, with an emergency-stop input on its plug | supply 24 V | CAN | — | [2026-12-23](https://docs.waveshare.com/DDSM350-CT) | — |
| [M0601](motors/waveshare-ddsm115.md) | DFRobot | What looks like the DDSM115 under another name | rated torque 0.96 N·m, stall torque 2.0 N·m, rated speed 115 rpm | — | — | [2026-12-23](https://www.dfrobot.com/product-3077.html) | — |
| [ZLLG50-ASM200 V2.0](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | The smallest of the family, and the fastest | rated torque 3 N·m, peak torque 9 N·m, rated speed 270 rpm, supply 24 V, rated current 5 A | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg50-asm200-v2-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg50-asm200-v2-0-motor), a seller's figures | [OpenAMRobot 2.0](../robots/openamrobot.md) |
| [ZLLG65-ASM250-L V3.15](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | The usual 6.5 inch wheel for a robot of 25 to 50 kg | rated torque 5.5 N·m, peak torque 16 N·m, rated speed 200 rpm, supply 24 V, rated current 6.5 A | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), a seller's figures | as for ZLLG50-ASM200 V2.0 |
| [ZLLG65-ASM250-4096 V2.0](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | An older 6.5 inch wheel; other sources give it more torque | rated torque 6 N·m, peak torque 18 N·m, rated speed 160 rpm, supply 24 V, rated current 6 A | hall, quadrature encoder | [$120](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), a seller's figures | as for ZLLG50-ASM200 V2.0 |
| [ZLLG80-ASM250-L V3.0](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | The motor of the ZLLG65-ASM250-L in an 8 inch wheel, so it pulls less | rated torque 5.5 N·m, peak torque 16 N·m, rated speed 200 rpm, supply 24 V, rated current 6.5 A | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg80-asm250-l-v3-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg80-asm250-l-v3-0-motor), a seller's figures | as for ZLLG50-ASM200 V2.0 |
| [ZLLG80-ASM250-4096 V2.18](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | An 8 inch wheel, slower and a little stronger | rated torque 6 N·m, peak torque 18 N·m, rated speed 160 rpm, supply 24 V, rated current 6 A | hall, quadrature encoder | [$120](https://aifitlab.com/products/zhongling-zllg80-asm250-4096-v2-18-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg80-asm250-4096-v2-18-motor), a seller's figures | as for ZLLG50-ASM200 V2.0 |
| [ZLLG55-ASM500-24V V2.18](motors/zltech-zllg.md) | ZLTECH (Shenzhen ZhongLing) | A 5.5 inch wheel for heavy robots | rated torque 8.5 N·m, peak torque 25 N·m, rated speed 170 rpm, supply 24 V, rated current 8.5 A | hall | [$175](https://aifitlab.com/products/zhongling-zllg55-asm500-24v-v2-18-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg55-asm500-24v-v2-18-motor), a seller's figures | as for ZLLG50-ASM200 V2.0 |

### Joint motor

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [DM-J4310-2EC V1.1](motors/damiao-dm-j.md) | Damiao | The smallest of its family, for wrists, elbows and small legs | rated torque 3 N·m, peak torque 7 N·m, rated speed 120 rpm, supply 15-32 V, rated current 2.5 A | CAN | [$120](https://www.seeedstudio.com/Damiao-4310-Actuator-Motor-p-6823.html), 2026-12-23 | [2026-12-23](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | [MABEL](../robots/mabel.md), [Pixel](../robots/cmu-pixel.md) |
| [DM-J4340-2EC](motors/damiao-dm-j.md) | Damiao | More torque in nearly the same size as the DM-J4310, but slow and stiff | rated torque 9 N·m, peak torque 27 N·m, rated speed 36 rpm, supply 15-32 V, rated current 2.5 A | CAN | — | [2026-12-23](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | as for DM-J4310-2EC V1.1 |
| [DM-J4340P-2EC](motors/damiao-dm-j.md) | Damiao | The DM-J4340 with a cross-roller bearing | rated torque 9 N·m, peak torque 27 N·m, rated speed 36 rpm, supply 15-32 V, rated current 3 A | CAN | [$175](https://www.seeedstudio.com/DM4340P-Actuator-p-6663.html), 2026-12-23 | [2026-12-23](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | as for DM-J4310-2EC V1.1 |
| [DM-J8009P-2EC](motors/damiao-dm-j.md) | Damiao | The strong one of the family, for shoulders and legs | rated torque 20 N·m, peak torque 40 N·m, rated speed 100 rpm, supply 15-32 V, rated current 20 A | CAN | — | [2026-12-23](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | as for DM-J4310-2EC V1.1 |

### BLDC motor

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [NEO V1.1 (REV-21-1650)](motors/rev-maxswerve.md) | REV Robotics | The brushless motor that drives the wheel of a MAXSwerve module | stall torque 2.6 N·m, supply 12 V, stall current 105 A, speed constant 473 rpm/V, mass 425 g | — | [$50](https://www.revrobotics.com/rev-21-1650/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-21-1650/) | — |
| [NEO 550 (REV-21-1651)](motors/rev-maxswerve.md) | REV Robotics | The small brushless motor that steers a MAXSwerve module | — | — | [$30](https://www.revrobotics.com/rev-21-1651/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-21-1651/) | — |

### Swerve module

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [3 in MAXSwerve module (REV-21-3005)](motors/rev-maxswerve.md) | REV Robotics | A metal wheel module that drives and steers; sold without motors and controllers | wheel 76 mm, mass 1,720 g, size 133 × 133 × 171.5 mm | — | [$275](https://www.revrobotics.com/rev-21-3005/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-21-3005/) | [MABEL](../robots/mabel.md), [YOR](../robots/yor.md) |

## Motor drivers

### DC motor driver

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [DRV8833 dual carrier (2130)](motor-drivers/dc-motor-driver.md) | Pololu | Drives two TT or N20 motors from 1 or 2 lithium cells | supply 2.7-10.8 V, channels 2, rated current 1.2 A, peak current 2 A | PWM | [$10.95](https://www.pololu.com/product/2130), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/2130) | [FastBot](../robots/fastbot.md), [MABEL](../robots/mabel.md), [MOSS](../robots/moss.md), [YOR](../robots/yor.md) |
| [TB6612FNG dual carrier (713)](motor-drivers/dc-motor-driver.md) | Pololu | Drives two N20 or small 37 mm motors on 12 V | supply 4.5-13.5 V, channels 2, rated current 1 A, peak current 3 A | PWM | [$4.95](https://www.pololu.com/product/713), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/713) | as for DRV8833 dual carrier (2130) |
| [L298N](motor-drivers/dc-motor-driver.md) | STMicroelectronics | The old chip on many cheap boards; it wastes much of the voltage as heat, so take a newer one | supply up to 46 V, channels 2, rated current 2 A, peak current 3 A | PWM | — | [2026-12-23](https://www.st.com/resource/en/datasheet/l298.pdf) | as for DRV8833 dual carrier (2130) |

### BLDC motor driver

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [ODrive S1](motor-drivers/odrive.md) | ODrive Robotics | Turns one bare brushless motor into a servo, with a magnet encoder on the board | supply 12-48 V, channels 1, rated current 20 A, peak current 40-80 A | CAN, USB, UART, step dir, RS485 encoder, SPI encoder, hall | [$149](https://shop.odriverobotics.com/products/odrive-s1), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html) | [AhaRobot](../robots/aharobot.md), [XLeRobot](../robots/xlerobot.md) |
| [ODrive Pro](motor-drivers/odrive.md) | ODrive Robotics | The stronger one, for larger motors with a fan on the driver | supply 15-58 V, channels 1, rated current 20 A, peak current 100 A | — | [$229](https://shop.odriverobotics.com/products/odrive-pro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html) | as for ODrive S1 |
| [ODrive Micro](motor-drivers/odrive.md) | ODrive Robotics | The small one, for one small brushless motor | supply 12-24 V, channels 1, rated current 3.5 A, peak current 7 A | — | [$89](https://shop.odriverobotics.com/products/odrive-micro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/micro-datasheet.html) | as for ODrive S1 |
| [SPARK MAX (REV-11-2158)](motors/rev-maxswerve.md) | REV Robotics | Drives one motor of a MAXSwerve module | supply 5.5-24 V, channels 1, rated current 60 A | CAN, PWM, USB | [$100](https://www.revrobotics.com/rev-11-2158/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-11-2158/) | — |
| [ZLAC8015D](motor-drivers/zltech-zlac8015d.md) | ZLTECH (Shenzhen ZhongLing) | One box for two of ZLTECH's hub motors, with an emergency-stop input | supply 24-48 V, channels 2, rated current 15 A, peak current 30 A | CAN, RS485 | — | [2026-12-23](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech/drivers/ZLAC8015D_Manuals) | [OpenAMRobot 2.0](../robots/openamrobot.md) |

### Servo adapter

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Used in |
|---|---|---|---|---|---|---|---|
| [PCA9685 16-channel servo driver (815)](motors/pwm-servo.md) | Adafruit | Makes the pulses for 16 hobby servos from two I2C wires | channels 16 | I2C, PWM | [$14.95](https://www.adafruit.com/product/815), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/815) | — |
| [U2D2](motors/robotis-dynamixel-x.md) | ROBOTIS | Links a PC to a bus of Dynamixel servos; it does not feed them | — | USB, TTL bus, RS485 | [$36.92](https://robotis.us/products/u2d2), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/parts/interface/u2d2/) | — |
| [Serial bus servo driver board](motors/feetech-sts3215.md) | Waveshare | Links a PC or a microcontroller to a bus of Feetech servos | — | TTL bus | [$10.60](https://github.com/TheRobotStudio/SO-ARM100), 2026-12-24, marketplace | [2026-12-24](https://github.com/TheRobotStudio/SO-ARM100), a user's figures | — |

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
- The models: `models.yaml` in each folder, one row for each. A page is written only where there is more to say than a row holds.
  Folders without that file still show their pages.
- The makers: [sources/makers.yaml](../../sources/makers.yaml). A new company gets its entry there first.
- Template: [templates/part.md](../../templates/part.md). Name a file `<maker>-<family>.md`: `espressif-esp32-s3.md`.
- The keys of the figures, with their units, are one fixed list, `spec_keys` in the same file, so that models can be compared.
- Every price is dated and sourced.
- "Used in" comes from the `stack` of the robots' pages.
