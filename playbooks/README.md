# Playbooks

The path from an idea to a working robot, in twelve stages. Each stage is one page: a checklist, a link to the best page or tool for each step, and a gate, the marks to pass before the next one.
**Never built a robot?** Begin with [the first stage](requirements.md) and follow the links "Next".

**How to use them.** Tick a step when you have *seen* its result, not when you have read it. On the website a tick stays in your browser and goes nowhere; in a copy of your own write an `x` between the brackets. When a gate fails,
the page says which earlier stage to open again. **Ticks do not make a robot safe:** they say what was tested, on that day.

One robot runs through all pages as an example: a round one on two wheels, 1.2 kg, with an ESP32, a Raspberry Pi, a lidar and ROS 2, which brings a letter to the door. **Nobody has built it.** Its numbers come from the
[calculators](../wiki/concepts/README.md), and a script checks them against these pages. **You need no program for them:** on the website each calculator has fields for your own numbers.

<!-- index:start -->
| # | Stage | Covers | Done when |
|---|---|---|---|
| 1 | [Idea and requirements](requirements.md) | goal, use cases, budget, limits, robots to copy from, and what exists already | One page says in numbers what the robot does, what it costs and what it does not do, and somebody else understood it |
| 2 | [Architecture](architecture.md) | block diagram, which computer does what, power, safety | A block diagram, the sums for motors, battery, fuse and wire, a drawing of the stop, and a list of parts within the budget |
| 3 | [Mechanics](mechanics.md) | skeleton, CAD, design for printing, assembly | The printed body holds every part, stands on all its feet, does not tip, and the scale shows no more than planned |
| 4 | [Electronics](electronics.md) | schematic and circuit board, wiring, list of parts | Everything is wired on the table, the red button is tested, and the meter finds no short and no swapped wire |
| 5 | [Firmware](firmware.md) | microcontroller, its connections, RTOS, micro-ROS, motor control | Each wheel holds its speed, counts the right way, and stops by itself within half a second when no command comes |
| 6 | [Software](software.md) | ROS 2, seeing, driving, arms | One command starts everything at the desk, the scan on the screen is the room, and each order for the wheels comes from one place |
| 7 | [Simulation](simulation.md) | a model from the CAD, its checks, and ROS 2 with it | The model weighs what the robot weighs, the software drives it to ten goals out of ten, and the predictions for the real robot are written down |
| 8 | [First power-on](bringup.md) | power step by step, calibration, all hardware together | The robot stands on the floor, drives a metre and a circle that the tape measure confirms, and stops each time the red button is pressed |
| 9 | [Testing](testing.md) | each part, the whole in simulation, with hardware in the loop, in the field | Each requirement of the first page has a measured number beside it, and each one passes or was changed on purpose |
| 10 | [Learning](learning.md) | collect data, train, run it on the robot | The learned policy beats the programmed way over the same twenty starts, inside limits that it cannot change |
| 11 | [Deployment](deployment.md) | daily use, updates, several robots | Somebody else starts, stops, charges and uses it for a week with one page of instructions, and an update was made and taken back |
| 12 | [Showing it](showing.md) | documents and films | A stranger understands it in a minute, starts from the files without asking, and finds every number marked as measured, computed or claimed |
<!-- index:end -->

## Which stages you need

| You start with | Take | Skip or shorten |
|---|---|---|
| an idea of your own | all, in this order | 10, unless a program cannot do the task |
| a robot copied from [the wiki](../wiki/robots/README.md) | 1, to see whether it does your job; its own build guide for 2 to 6; then 8, 9, 11 | in 2 check only the prices and the stop: several published robots have no fuse and no button |
| a kit | 1, then 8 and 9 with the kit's own guide beside them; 11 | 2 to 5: the maker did them. Measure before the first power-on all the same |
| a robot in simulation only | 1, then 6 and 7 side by side; 10 if it shall learn; 12 | 3, 4, 5, 8 and 11. No money, no danger, and the best way to begin |
| an arm on a table | all | in 2 [the joints](../wiki/concepts/size-an-arm-joint.md) in place of the wheels; in 6 [MoveIt 2](../skills/manip-moveit2/SKILL.md) in place of driving. It needs a plan for what falls when the power goes |

**Side by side:** 3 and 4 after the gate of 2; 5, 6 and 7 as soon as there is a board, a computer or a model; 12 from the first photo on. **Never early:** the battery before stage 8 (until then a bench supply with a current limit feeds the robot), the floor before the stop tests, other people before 9.

**With an AI agent** open the page of your stage and say: "Go through this playbook with me, one step at a time. Ask me for each result, and write it into `PROJECT.md`." It reads and computes freely. It asks before anything moves, and it orders and publishes nothing.

## Parts of the example robot

<!-- models:start -->
| Pieces | Part | Why | Price of one |
|---|---|---|---|
| 1 | [Raspberry Pi 5, 8 GB](../wiki/components/computers/raspberry-pi.md), Raspberry Pi | Runs ROS 2, the map and the driving | [$175](https://www.pishop.us/product/raspberry-pi-5-8gb/), 2026-12-23 |
| 1 | [General Driver for Robots](../wiki/components/microcontrollers/espressif-esp32.md), Waveshare | Its ESP32 turns the motors, counts the wheels, feels the turning and stops when nobody commands | [$27.99](https://www.waveshare.com/general-driver-for-robots.htm), 2026-12-24 |
| 2 | [DCGM-N20-12V-EN-200RPM](../wiki/components/motors/dc-gear-motor.md), Waveshare | One for each driven wheel, with an encoder | [$6.99](https://www.waveshare.com/dcgm-n20-12v-en-200rpm.htm), 2026-12-24 |
| 1 | [Wheel 90×10 mm, pair (1439)](../wiki/components/mechanical/wheel-caster.md), Pololu | One pack is a pair. It pushes onto the 3 mm shaft of a small gear motor | [$9.49](https://www.pololu.com/product/1439), 2026-12-25 |
| 1 | [Ball caster, 3/4" metal (955)](../wiki/components/mechanical/wheel-caster.md), Pololu | The third foot | [$4.49](https://www.pololu.com/product/955), 2026-12-25 |
| 1 | [RPLIDAR C1](../wiki/components/sensors/slamtec-rplidar.md), SLAMTEC | Sees walls and legs all round, and plugs into USB | [$69](https://www.seeedstudio.com/RPLiDAR-C1M1-R2-Portable-ToF-Laser-Scanner-Kit-12M-Range-p-5840.html), 2026-12-29 |
| 1 | [U20CAM-720P](../wiki/components/sensors/usb-camera.md), InnoMaker | Only for stage 10. Leave it out at first | [$13.99](https://www.inno-maker.com/product/u20cam-720p/), 2026-12-24 |
| 1 | [LB-012](../wiki/components/power/battery.md), ROBOTIS | 3 lithium cells with protection inside, 9 A | [$68.54](https://robotis.us/products/lipo-battery-11-1v-1800mah-lb-012), 2026-12-24 |
| 1 | [D36V50F5 (4091)](../wiki/components/power/voltage-converter.md), Pololu | 5 V for the computer and nothing else | [$44.95](https://www.pololu.com/product/4091), 2026-12-24 |
| 1 | [ATOF 15 A (0287015.PXCN)](../wiki/components/power/fuse.md), Littelfuse | Buy the 7.5 A one of this series: the price is that of 15 A | [$0.45](https://www.digikey.com/en/products/detail/littelfuse-inc/0287015-PXCN/2519816), 2026-12-24 |
| 1 | [FHAC0002ZXJ](../wiki/components/power/fuse.md), Littelfuse | Holds the fuse, right at the battery's plus | [$12.58](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0002ZXJ/2004063), 2026-12-24 |
| 1 | [GCX3131](../wiki/components/power/emergency-stop.md), AutomationDirect | The red button. It opens the coil of the relay | [$12](https://www.automationdirect.com/adc/shopping/catalog/pushbuttons_-z-_switches_-z-_indicators/emergency_stop_pushbuttons/gcx3131), 2026-12-24 |
| 1 | [782-2C-12D](../wiki/components/power/emergency-stop.md), AutomationDirect | The relay. One contact feeds the motors, the other keeps it closed | [$7.50](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/electro-mechanical_relays/782-2c-12d), 2026-12-25 |
| 1 | [782-2C-SKT](../wiki/components/power/emergency-stop.md), AutomationDirect | Its socket, with screws for the wires | [$5](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/relay_-a-_timer_sockets/782-2c-skt), 2026-12-25 |
| 1 | [GCX3102](../wiki/components/power/emergency-stop.md), AutomationDirect | The green button. It closes the relay | [$5.75](https://www.automationdirect.com/adc/shopping/catalog/pushbuttons_-z-_switches_-z-_indicators/pushbuttons/gcx3102), 2026-12-25 |
| 1 | [1N4001 diodes, 10 pieces (755)](../wiki/components/power/emergency-stop.md), Adafruit | One of the ten lies across the relay's coil | [$1.50](https://www.adafruit.com/product/755), 2026-12-25 |
|  | **Sum** |  | **$472.21, 2026-12-23 to 2026-12-29** |

**Not in the sum:** what the wiki has no price for: the plug that fits the battery, 18 AWG wire, screws and brass inserts, filament, a memory card, a fan for the computer. And the [charger](../wiki/lab-tools/measuring/battery-charger.md) for 3 lithium cells and the tools, which stay on your bench.
<!-- models:end -->

## More

Something does not work? [Find a fault](../wiki/guides/find-a-fault.md). To be sold? [What a robot must meet](../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md) belongs into the first stage, not into the last.

New to all of this? [Education](../wiki/education/README.md) says what to learn first. The template is [templates/playbook.md](../templates/playbook.md); the parts of the example stand in [example-parts.yaml](example-parts.yaml).
