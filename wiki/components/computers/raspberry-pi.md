---
type: part
name: Raspberry Pi 5
summary: The small Linux computer inside most open robots, four 2.4 GHz cores with 1 to 16 GB of memory at $45 to $385 after the price rises of 2026; enough for ROS 2, Nav2 and as the link between a robot and a stronger PC, not for running large learned policies.
tags: [raspberry-pi, raspberry-pi-5, raspberry-pi-4, raspberry-pi-zero-2-w, sbc, arm, linux, ubuntu, ros2, nav2, lerobot, usb-power]
category: compute
subcategory: single-board-computer
maker: Raspberry Pi
model: Raspberry Pi 5
specs: {cpu: "4x Cortex-A76, 2.4 GHz", ram_gb: "1, 2, 4, 8 or 16", usb: "2x USB 3 (5 Gbit/s), 2x USB 2", supply_v: 5, supply_a: 5, usb_current_a: 1.6, ethernet: "1 Gbit/s", pcie: "2.0 x1"}
interfaces: [usb, ethernet, wifi, bluetooth, csi, dsi, pcie, uart, i2c, spi, gpio]
cost: {usd: 175, qty: 1, as_of: 2026-12-23, source: "https://www.pishop.us/product/raspberry-pi-5-8gb/"}
where_to_buy:
  - {seller: PiShop.us, url: "https://www.pishop.us/product/raspberry-pi-5-8gb/", as_of: 2026-12-23}
  - {seller: Adafruit, url: "https://www.adafruit.com/product/5813", as_of: 2026-12-23}
datasheet: "https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf"
alternatives: [nvidia-jetson-orin]
evidence: researched
last_verified: 2026-12-23
---

# Raspberry Pi 5

A credit-card computer that runs Linux, ROS 2 and everything people write for it. One robot in six in this wiki carries a Raspberry Pi. It
talks to servos, cameras and lidar on board, while a PC with a graphics card does the learning.

## Specs

| Spec | Value | Source |
|---|---|---|
| Processor | four Cortex-A76 cores at 2.4 GHz | [1] |
| USB | two USB 3 ports, 5 Gbit/s each at the same time, and two USB 2 | [1] |
| Supply | 5 V, 5 A over USB-C. All USB devices together get 1.6 A, **only 0.6 A when the supply gives less than 5 A** | [1][2] |
| Draw | about 0.8 A for the board alone at work | [2] |
| Made until | at least January 2036 | [1] |

**Prices rose three times in 2026, because memory is short.** On 2026-12-23:

| Memory | PiShop.us | Adafruit | Enough for |
|---|---|---|---|
| 4 GB | $110 [3] | $130 [4] | servos, cameras and a link to a PC, as in [LeKiwi](../../robots/lekiwi.md) |
| 8 GB | $175 [5] | $200 [6] | ROS 2 with a lidar, SLAM and Nav2 |
| 16 GB | $385 [7] | $385 [8] | seldom worth it: a Jetson Orin Nano costs $399 |

The 16 GB board cost $120 at its launch in January 2025 [9]. The Zero 2 W, for robots of a hand's size, is $17.25 [10].

## Using it

- **System:** Ubuntu 24.04 for ROS 2 Jazzy without tricks. Raspberry Pi OS needs [Docker](../../software/ros2/docker.md) for ROS 2.
- **Power from a battery:** a converter that holds 5.1 V at 5 A. Most do not tell the Pi that they can give 5 A, and then it cuts its USB
  ports to 0.6 A. Set `usb_max_current_enable=1` in its boot file when you are sure of the converter.
- **Cooling:** fit the fan. Inside a closed body it slows down without one.
- **Storage:** a small SSD on the PCIe port or USB. Memory cards wear out when a robot logs data.

## Traps

- **Cameras and a lidar vanish when a motor starts.** It is nearly always the supply. Give the Pi its own converter, not the servos' rail.
- **Two depth cameras are too many** for its USB power and processor. One works.
- **No graphics card.** A ZED camera, Isaac ROS and most learned policies want NVIDIA. Run the policy on a PC over the network.
- **Do not cut its power while it writes.** Shut down first, or make the file system read-only.

## Alternatives

- [NVIDIA Jetson Orin](nvidia-jetson-orin.md): when a network must run on board.
- **A mini PC** with an Intel or AMD chip: three to five times as fast, and it eats 19 V and 15 to 60 W.
- **No computer on board:** an [ESP32-S3](../microcontrollers/espressif-esp32-s3.md) with micro-ROS, and a PC that thinks.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [Raspberry Pi 5 product brief](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf), accessed 2026-12-23
2. [Raspberry Pi documentation: power supply](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply), accessed 2026-12-23
3. [PiShop.us: Raspberry Pi 5, 4 GB](https://www.pishop.us/product/raspberry-pi-5-4gb/), accessed 2026-12-23
4. [Adafruit: Raspberry Pi 5, 4 GB](https://www.adafruit.com/product/5812), accessed 2026-12-23
5. [PiShop.us: Raspberry Pi 5, 8 GB](https://www.pishop.us/product/raspberry-pi-5-8gb/), accessed 2026-12-23
6. [Adafruit: Raspberry Pi 5, 8 GB](https://www.adafruit.com/product/5813), accessed 2026-12-23
7. [PiShop.us: Raspberry Pi 5, 16 GB](https://www.pishop.us/product/raspberry-pi-5-16gb/), accessed 2026-12-23
8. [Adafruit: Raspberry Pi 5, 16 GB](https://www.adafruit.com/product/6125), accessed 2026-12-23
9. [TechRadar: the 16 GB Pi 5 costs three times its launch price](https://www.techradar.com/pro/raspberry-pi-5-price-hike-means-the-16gb-model-now-costs-three-times-what-it-did-at-launch-and-of-course-the-global-ram-shortage-is-to-blame), accessed 2026-12-23
10. [PiShop.us: Raspberry Pi Zero 2 W](https://www.pishop.us/product/raspberry-pi-zero-2-w/), accessed 2026-12-23
