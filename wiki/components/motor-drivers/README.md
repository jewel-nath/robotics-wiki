# Motor drivers

They stand between the brain and the motors. Which one you need follows from the motor:
[Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md) sizes both.

<!-- index:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day. "Used in" counts a page's whole family and stands at its first model. A model without a link has no page of its own.

## DC motor driver

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [DRV8833 dual carrier (2130)](dc-motor-driver.md) | Pololu | Drives two TT or N20 motors from 1 or 2 lithium cells | supply 2.7-10.8 V, channels 2, rated current 1.2 A, peak current 2 A | PWM | [$10.95](https://www.pololu.com/product/2130), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/2130) | — | [FastBot](../../robots/fastbot.md), [MABEL](../../robots/mabel.md), [MOSS](../../robots/moss.md), [YOR](../../robots/yor.md) |
| [TB6612FNG dual carrier (713)](dc-motor-driver.md) | Pololu | Drives two N20 or small 37 mm motors on 12 V | supply 4.5-13.5 V, channels 2, rated current 1 A, peak current 3 A | PWM | [$4.95](https://www.pololu.com/product/713), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/713) | — | see DRV8833 dual carrier (2130) |
| [L298N](dc-motor-driver.md) | STMicroelectronics | The old chip on many cheap boards; it wastes much of the voltage as heat, so take a newer one | supply up to 46 V, channels 2, rated current 2 A, peak current 3 A | PWM | — | [2026-12-23](https://www.st.com/resource/en/datasheet/l298.pdf) | Loses 1.8 to 3.2 V at 1 A | — |

## BLDC motor driver

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [ODrive S1](odrive.md) | ODrive Robotics | Turns one bare brushless motor into a servo, with a magnet encoder on the board | supply 12-48 V, channels 1, rated current 20 A, peak current 40-80 A | CAN, USB, UART, step dir, RS485 encoder, SPI encoder, hall | [$149](https://shop.odriverobotics.com/products/odrive-s1), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html) | Supply 50.5 V at the very most. 20 A in free air, 40 A on a heat spreader; the peak depends on the voltage | [AhaRobot](../../robots/aharobot.md), [XLeRobot](../../robots/xlerobot.md) |
| [ODrive Pro](odrive.md) | ODrive Robotics | The stronger one, for larger motors with a fan on the driver | supply 15-58 V, channels 1, rated current 20 A, peak current 100 A | — | [$229](https://shop.odriverobotics.com/products/odrive-pro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html) | 20 A in free air, 80 A with a fan; the peak is for 3 s | see ODrive S1 |
| [ODrive Micro](odrive.md) | ODrive Robotics | The small one, for one small brushless motor | supply 12-24 V, channels 1, rated current 3.5 A, peak current 7 A | — | [$89](https://shop.odriverobotics.com/products/odrive-micro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/micro-datasheet.html) | Supply 31 V at the very most | see ODrive S1 |
| [SPARK MAX (REV-11-2158)](../motors/rev-maxswerve.md) | REV Robotics | Drives one motor of a MAXSwerve module | supply 5.5-24 V, channels 1, rated current 60 A | CAN, PWM, USB | [$100](https://www.revrobotics.com/rev-11-2158/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-11-2158/) | Supply 30 V at the very most | — |
| [ZLAC8015D](zltech-zlac8015d.md) | ZLTECH (Shenzhen ZhongLing) | One box for two of ZLTECH's hub motors, with an emergency-stop input | supply 24-48 V, channels 2, rated current 15 A, peak current 30 A | CAN, RS485 | — | [2026-12-23](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech/drivers/ZLAC8015D_Manuals) | — | [OpenAMRobot 2.0](../../robots/openamrobot.md) |

## Servo adapter

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [PCA9685 16-channel servo driver (815)](../motors/pwm-servo.md) | Adafruit | Makes the pulses for 16 hobby servos from two I2C wires | channels 16 | I2C, PWM | [$14.95](https://www.adafruit.com/product/815), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/815) | — | — |
| [U2D2](../motors/robotis-dynamixel-x.md) | ROBOTIS | Links a PC to a bus of Dynamixel servos; it does not feed them | — | USB, TTL bus, RS485 | [$36.92](https://robotis.us/products/u2d2), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/parts/interface/u2d2/) | — | — |
| [Serial bus servo driver board](../motors/feetech-sts3215.md) | Waveshare | Links a PC or a microcontroller to a bus of Feetech servos | supply 9-12.6 V, size 42 × 33 mm | USB, UART, TTL bus | [$4.99](https://www.waveshare.com/bus-servo-adapter-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/bus-servo-adapter-a.htm) | Waveshare's name for it is Bus Servo Adapter (A). Its supply must match the servos | — |
<!-- index:end -->
