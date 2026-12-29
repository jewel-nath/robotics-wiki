---
type: application
name: Education, learning boards and kits
summary: Boards, kits and small robots that teach electronics, programming and robotics - from the micro:bit and ESP32 boards with a screen to open robots under $500 - with what studies found about learning with robots, why labs full of devices stay unused, prices and shops in Bangladesh, and project ideas in three budget tiers.
tags: [esp32, bangladesh, beginner-friendly]
keywords: [education, stem, learning-kit, school, university, micro-bit, esp32-s3, unihiker, cyberpi, lego-spike, xrp, otto, open-hardware, physical-ai, teacher-training, robot-olympiad, wro, showcase]
scope: Boards, kits and small robots for learning electronics, code and robotics at school, university or home, with Bangladesh's numbers first; toys for small children, plain programming courses and large research robots are out; desk pets have their own page.
segments: [school-boards, boards-with-a-screen, game-handhelds, robot-kits, open-robots, physical-ai-kits, competitions]
counts: {products: 23, projects: 14, ideas: 11}
related: [so-101, lekiwi, openbot, rosmo, sesame, stack-chan, makerspet, petoi-nybble-bittle, turtlebot3, reachy-mini, espressif-esp32-s3, make-or-buy-a-controller-board, choose-a-licence-for-an-open-robot, choose-a-low-cost-arm, import-electronics-into-bangladesh]
evidence: researched
last_verified: 2026-12-24
---

# Education, learning boards and kits

Want to learn robotics yourself? [Education](../education/README.md) has the stages, the courses and what to build. This page is about the products. A kit for children is a toy by law or it is not: [what it must meet in the EU](../guides/what-a-robot-must-meet-before-it-is-sold.md#machine-or-toy).

For teachers, students and builders who want to teach robotics, or to make the thing it is taught with. Prices keep
their source's currency and year, and were read between 2026-12-14 and 2026-12-24. Robots with a page of their own here
are linked; the others link to their maker.

## Short answer

- **Devices alone teach nothing.** Ten years after laptops went to 531 schools in Peru, marks had not changed [1]. In
  Bangladesh the state's own check found 97 % of the devices given to 23,331 schools and colleges lying idle, for want
  of teachers [2]. So plan the lesson, the teacher and the repair before the board.
- **Robots in lessons do help, moderately.** A review of 21 studies found a clear gain in learning and interest [3]. The
  hardware need not be dear.
- **To start learning alone:** an ESP32-S3 board and a sensor kit, about ৳3,000 to 3,500 in Bangladesh, or a
  [Sesame](../robots/sesame.md) or [OpenBot](../robots/openbot.md) if you want it to move.
- **For a class of children:** the micro:bit, because lessons, parts and answers exist for it. **For physical AI:** one
  [SO-101](../robots/so-101.md) arm for a group.
- **≤ $100, the best project ideas:** a lab doctor that finds and repairs what lies broken in a school, an offline
  lesson box, a robot made of local material.
- **≤ $500:** one shared arm for a school; robots in one lab that others use over the internet.
- **≤ $1,500:** a trial in one school that measures what was learned. Hardly anybody has done that here.
- **Not as the main idea:** another line follower, another sensor kit, another board without lessons.

## Problems

| Problem | Scale | Who suffers |
|---|---|---|
| Labs stay unused | 97 % of the devices given to 23,331 institutions from 2012 to 2015 were idle in 2018 [2]. The next programme put labs into 4,176 institutions; the same office found them badly used for want of supervision, trained teachers, power, internet and a curriculum [4] | pupils and the taxpayer |
| Nobody is employed to teach it | ICT has been compulsory since 2013, and no government secondary school has a post for an ICT teacher [5]. Of 40,000 schools and colleges 22,000 had not one ICT teacher (2022) [2] | 8.64 million secondary pupils [6] |
| Many schools have no lab | 40.25 % of secondary institutions have a computer lab [7] | pupils outside the cities first |
| Teachers without training | nearly 40 % of secondary teachers have no professional training [6] | teachers left alone with a new subject |
| Graduates cannot use what they learned about | 55.3 % of people with a university degree use a computer, and 32.9 % of them in villages (2024-25) [7]; 906,000 graduates were out of work in 2023 [8] | graduates, employers |
| AI is not in the curriculum | 11 countries had an approved AI curriculum for schools in 2022 ([UNESCO](https://www.unesco.org/en/articles/k-12-ai-curricula-mapping-government-endorsed-ai-curricula)) | every school |

## Existing products

| Name | Maker (country) | Problem | Robotics | AI | IoT | Price | Status |
|---|---|---|---|---|---|---|---|
| micro:bit V2 | Micro:bit Educational Foundation (UK) | first code at school | through add-on boards | teach it a movement in the browser, run it on the board ([CreateAI](https://microbit.org/news/2024-11-20/microbit-CreateAI-launch)) | Bluetooth | $24.95 with cable and battery box ([SparkFun](https://www.sparkfun.com/products/17288)) | Active; 10 million made by December 2024 [9] |
| [UNIHIKER K10](../components/microcontrollers/dfrobot-unihiker.md) | DFRobot (CN) | AI lessons from age 8 | plug-in ports; four motors and six servos on an extra board | faces, pictures, QR codes and spoken commands on the board | Wi-Fi | $28.90 ([DFRobot](https://www.dfrobot.com/product-2904.html)) | Active |
| [UNIHIKER M10](../components/microcontrollers/dfrobot-unihiker.md) | DFRobot (CN) | Python in the browser, on a small Linux computer with a touch screen | two motors on an extra board | small models in Python, with a USB camera | Wi-Fi, a server for data on the board | $89.90 ([DFRobot](https://www.dfrobot.com/product-2691.html)) | Active |
| CyberPi Go Kit | Makeblock (CN) | code with blocks, then Python | joystick, motion sensor | runs on the computer in "Live" mode | Wi-Fi | $49.99 ([STEMfinity](https://stemfinity.com/products/makeblock-cyberpi-go-kit)) | Active |
| Quarky Intellio | STEMpedia (IN) | AI with LEGO-compatible parts | servo ports | camera; faces and gestures in PictoBlox | Wi-Fi | from $49 ([CNX](https://www.cnx-software.com/2025/12/08/quarky-intellio-lego-compatible-ai-augmented-reality-iot-learning-platform/)) | Crowdfunded in December 2025 |
| Plug and Make Kit | Arduino (IT) | no breadboard, no solder | knob, distance and movement nodes | — | Wi-Fi, cloud | $87.36 at its start in 2024 ([CNX](https://www.cnx-software.com/2024/07/12/beginner-friendly-arduino-plug-and-make-kit-features-arduino-uno-r4-wifi-and-modulino-i2c-modules/)) | Active |
| SPIKE Prime and Essential | LEGO Education (DK) | build and code in class | motors and sensors in bricks | — | Bluetooth | no longer sold by LEGO | **Retired:** sales ended 30 June 2026, the app until 30 June 2031 [10] |
| XRP Kit | SparkFun and partners (US) | a first robot for each pupil | small car, arm, line and distance sensors | — | Wi-Fi | $119.95 ([SparkFun](https://www.sparkfun.com/experiential-robotics-platform-xrp-kit.html)) | Active |
| [Bittle and Nybble](../robots/petoi-nybble-bittle.md) | Petoi (US, CN) | walking robots at home and at school | robot dog and cat with servos | voice, camera add-ons | Wi-Fi, Bluetooth | $319 kit, 2026 | Active |
| [TurtleBot3](../robots/turtlebot3.md) | ROBOTIS (KR) | ROS 2 at university | wheeled robot with lidar | — | Wi-Fi | $783.50, 2026 | Active |
| [Reachy Mini](../robots/reachy-mini.md) | Pollen, Hugging Face (FR, US) | AI developers meet a robot | moving head | models from the Hugging Face Hub, on your computer or on board | Wi-Fi | from $399, 2026 | Active |
| [StackChan](../robots/stack-chan.md) | M5Stack (CN) | an open desk robot | two servos | voice agent | Wi-Fi | $99, 2026 | Active |
| Chain Captain | M5Stack (CN) | a controller with plug-in nodes | sensor and actuator nodes on one chain | — | Wi-Fi | $35 ([CNX](https://www.cnx-software.com/2026/11/20/m5stack-chain-captain-an-esp32-s3-multifunctional-controller-with-1-54-inch-color-display-audio-motion-sensing-ir-tx-rx/)) | New in November 2026 |
| ESP32-S3-BOX-3 | Espressif (CN) | voice and screen for developers | — | offline wake word and commands | Wi-Fi | $47.50 for the 3B ([Adafruit](https://www.adafruit.com/product/5883), search summary) | Active; board files open |
| PyGamer | Adafruit (US) | learn by writing games | thumbstick, motion sensor | — | none | $44.95 ([Adafruit](https://www.adafruit.com/product/4242)) | Out of stock |
| Kode Dot | Kode (unknown) | a pocket device for makers | plug-in port | — | Wi-Fi | €169, from $199 ([Geeky Gadgets](https://www.geeky-gadgets.com/kode-dot-esp32-p4-specs/)) | Raised over $3 million, then changed its chip; to be sent from February 2027, not guaranteed |
| Cheap Yellow Display | many sellers (CN) | the cheapest ESP32 with a touch screen | — | — | Wi-Fi | about $15 delivered ([guide](https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display)); ৳3,684 to 4,444 on [Daraz](https://www.daraz.com.bd/products/28-esp32-2432s028r-esp32-il9341-tft-lcd-esp-wroom-32-i559158991.html) (search summary) | Active; the community wrote its documents |
| ESP32-S3 kit | Yahboom (CN) | a board with a course | servo and line-tracking ports; a car as an extra | faces, colours, QR codes with the camera | Wi-Fi | $59 to 189 ([Yahboom](https://www.yahboom.store/products/esp32-s3-kit)) | Active |
| ACEBOTT smart home kit | ACEBOTT (CN) | 18 lessons with a story | a door that opens by card, a window that closes in the rain | spoken commands | Wi-Fi, app | ৳9,320 ([BDTronics](https://www.bdtronics.com/iot-smart-home-starter-kit-for-stem-learning-coding-arduino-compatible.html)) | On sale in Bangladesh |
| Robobloq kits | Robobloq (CN), sold by ConfigRbot (BD) | building kits from age 3 | robots built from blocks | unknown | unknown | Tk 7,500 to 13,000, 2021 ([TBS](https://www.tbsnews.net/tech/learning-playing-and-coding-configrbot-robot-kits-191356)) | Not checked since |
| Edublock | ANTT Robotics (BD) | robots programmed from a phone | robot kit | unknown | the phone | not stated | Tried in nine schools in Pabna, 3,150 pupils with 25 teachers, 2021 ([TBS](https://www.tbsnews.net/node/204232)) |
| JRC Board | a start-up (BD) | a school board designed in Bangladesh | socket for a motor driver | — | Wi-Fi | not stated | Announced in 2023 ([Espressif](https://www.espressif.com/en/news/JRC_Board)); no shop found |
| School robotics courses | ISD, Dhaka (BD) | lessons with LEGO and VEX | the kits stay at school | — | — | Tk 15,000 to 25,000 a course, 2025 ([TBS](https://www.tbsnews.net/node/1340136)) | Active |

## Open, student and maker projects

| Name | Who (country) | Problem | Robotics | AI | IoT | Cost | Licence |
|---|---|---|---|---|---|---|---|
| [SO-101](../robots/so-101.md) | TheRobotStudio, Hugging Face | teach a robot by showing | two arms, one leads | policies trained from your examples | — | $230 in parts, 2026 | Apache-2.0 |
| [LeKiwi](../robots/lekiwi.md) | SIGRobotics | the same arm on wheels | three omni wheels and an arm | the same | Wi-Fi | $482, 2026 | Apache-2.0 |
| [OpenBot](../robots/openbot.md) | Intel researchers | a phone as the robot's brain | small car | the phone sees and steers | the phone | $50, 2021 | MIT |
| [ROSMO](../robots/rosmo.md) | the rosmo-robot project | ROS 2 for little money | small car | — | Wi-Fi | $80, 2026 | CERN-OHL-S, Apache-2.0 |
| [Sesame](../robots/sesame.md) | Dorian Todd | a walking robot to print | eight servos, a face | voice through a companion app | Wi-Fi | $60, 2026 | Apache-2.0 |
| [Makerspet](../robots/makerspet.md) | Makerspet | a ROS 2 home robot as a kit | wheels and lidar | — | Wi-Fi | $150, 2026 | Apache-2.0, GPL-3.0 |
| Otto DIY | Otto DIY (CZ) | a dancing robot for beginners | four servos | — | Bluetooth | ৳7,899 as a kit in Bangladesh ([BDTronics](https://www.bdtronics.com/otto-robot-diy-kit.html), search summary) | certified open hardware ([OSHWA](https://certification.oshwa.org/cz000001.html)) |
| Lilka | a community (UA) | learn by building your own console | — | — | Wi-Fi | about $15 in parts (search summary, [docs](https://docs.lilka.dev/)) | GPL-2.0 |
| mPython board 3.0 | Labplus (CN) | an open ESP32-S3 board for schools | plug-in edge | — | Wi-Fi | not found | certified: CERN-OHL-S, GPL-3.0, CC0 ([OSHWA](https://certification.oshwa.org/cn000020.html)) |
| Genesis IoT Discovery Lab | Genesis | any module fits any of eight ports | motor and relay modules | — | Wi-Fi | not announced | CERN-OHL-S ([Espressif](https://developer.espressif.com/blog/2025/06/modular-esp32s3-prototyping-platform-genesis/)) |
| Easyduino | Hanqaqa | study how the common boards are drawn | — | — | — | factory files included | CERN-OHL-P ([GitHub](https://github.com/Hanqaqa/Easyduino)) |
| Tildagon | EMF Camp (UK) | a conference badge that people extend | six keyed slots | — | Wi-Fi | for visitors of the camp | files public, licence not shown ([docs](https://tildagon.badge.emfcamp.org/)) |
| Tiny Engineer | jamro | give your coding agent a body | servos, a face | your own agent drives it | Wi-Fi | parts | CERN-OHL-S, MIT ([GitHub](https://github.com/jamro/tiny-engineer)) |
| Offline robotics kit | "ai bangladesh", Rajshahi (BD) | lessons without internet | motors, sensors | — | a phone app without internet | not stated | an entry for a prize in 2025 ([MIT Solve](https://solve.mit.edu/solutions/102952)) |

## Competitions

| Competition | Task | Recent winners and what set them apart |
|---|---|---|
| Bangladesh Robot Olympiad, then the International Robot Olympiad | pupils build for a theme; creative and movement classes | more than 500 took part in the national round of 2026. Bangladesh has gone every year since 2018 and brought home 94 medals, 15 of them gold [11]; the next final is in Vienna in January 2027 |
| World Robot Olympiad Bangladesh | missions, robot sports, engineering, inventions; ages 8 to 22 by class | regional rounds, then Dhaka, then the world final. Teams of two or three with a coach ([WROBd](https://wrobd.org/)) |
| M5Stack Global Innovation Contest | something useful on M5Stack hardware | 255 entries in 2026; narrow, finished tools won ([M5Stack](https://shop.m5stack.com/blogs/blog/10-award-winning-m5stack-life-hacks-from-the-global-innovation-contest-2026)) |

## Crowded and thin

- **Crowded:** ESP32 boards with a screen, a microphone and a speaker; sensor kits with 37 parts; line followers and
  obstacle cars; block-coding apps.
- **Thin:** lessons in Bangla for a teacher who is not an engineer; repair; measured results; anything that works
  without internet and without a computer for each pupil; robots for girls' schools and madrasahs; boards that are open,
  factory-made and in shops at the same time.

## What works and what failed

**Failed:**

1. **Hardware first, teacher later.** Peru's laptops raised computer skills, not marks; the authors point to missing
   support for teachers [1]. The same story as the idle devices above [2][4].
2. **A closed product line ends when its maker wants.** LEGO ended SPIKE in June 2026. Sets go on working, and the app
   is promised until 2031 [10]. A robot whose brain is in a cloud stops at once:
   [Moxie](desktop-pets.md#what-works-and-what-failed).
3. **Betting on a device you cannot buy again.** The PyGamer is sold out, and Kode Dot changed its processor after
   people had paid.
4. **Expecting robots to teach everything.** The review of 2024 found no clear effect on computational thinking [3]. An
   older one of 17 studies found the opposite: an effect on that, almost none on pupils' attitude to science [12]. Say
   what your lesson is for, and test that.

**Works:**

1. **Robots inside a lesson plan:** a moderate gain over lessons without them [3], and 0.46 of a standard deviation in
   the older review [12].
2. **One simple board, kept for ten years.** 10 million micro:bits [9] mean that every fault has an answer online. Its
   design is published.
3. **Plugs that fit only one way.** No soldering, no loose wires, no burnt boards in the first hour: Grove, Qwiic,
   STEMMA and Gravity all do this. Buy one of them for the whole class: [mixed, two of them can burn a
   board](../components/communication/sensor-plug.md#what-fits-what).
4. **The computer does the heavy work.** In mBlock's "Live" mode the program runs on the computer and the board is its
   hands ([Makeblock](https://support.makeblock.com/hc/en-us/articles/13069286304023)).
   [Firmata](https://github.com/firmata/protocol) does the same for grown-ups. So a cheap board is enough for AI.
5. **A date to finish by.** Contests give pupils a reason to repair the robot once more.

## Gaps

1. **Nobody measures.** We found no Bangladeshi trial that compared classes with and without robots. The largest report
   counts pupils and their interest, not what they learned.
2. **Nobody repairs.** In one school five of 17 laptops arrived broken in 2021, ten more failed within a year, and two
   still worked a little [4]. Spare parts and somebody who may open the case are in no budget.
3. **The teacher gets a device, not a lesson.** A mathematics teacher with 40 minutes needs a page in Bangla, a working
   example and what to do when it fails.
4. **One device for 50 pupils.** Few lessons are planned for groups of ten, with roles for each.
5. **Open and in a shop at once is rare.** Of the boards above only the micro:bit, the mPython 3.0 and the BOX-3 publish
   their design files and come from a factory.

## Project ideas

Tier is a design target, not a price: price the parts list before buying.

| Idea | Problem | Robotics | AI | IoT | Tier | Builds on | Main risk |
|---|---|---|---|---|---|---|---|
| Lab doctor | 97 % idle devices [2] | test jig for laptops, boards, motors and sensors | says in Bangla what is broken and which part to change | list of repairs for each school | ≤ $100 | gap 2 | schools may not let pupils open devices |
| Offline lesson box | no internet, few computers [4] | small robot as the example | short films and tests picked by how a group did | its own Wi-Fi for phones in the room | ≤ $100 | the Rajshahi kit | content is the work, not the box |
| Robot from local material | import tax, no spares | wheels, frame and gripper from sheet and pipe sold in any district town | — | ESP32 | ≤ $100 | [ROSMO](../robots/rosmo.md), [what import costs](../guides/import-electronics-into-bangladesh.md) | loose tolerances |
| The robot that explains itself | pupils copy code without understanding | line follower that shows each sensor and decision on a screen | asks "why did I turn?" | log for the teacher | ≤ $100 | gap 3 | showing too much |
| Teach a movement | AI as a black box | a glove or stick with a motion sensor | record, train in the browser, run on the board, in Bangla | — | ≤ $100 | [CreateAI](https://microbit.org/news/2024-11-20/microbit-CreateAI-launch) | small and unfair examples: make that the lesson |
| Sign and speech helper for class | pupils who hear or see badly | a hand that spells letters | recognises signs from a phone | — | ≤ $100 | [health page](health-and-care.md) | work with the pupils, not for them |
| One arm for a school | dear robots, big classes | an SO-101, moved by hand and played back | a policy trained from 50 examples of the class | — | ≤ $500 | [low-cost arms](../guides/choose-a-low-cost-arm.md) | pinched fingers: slow and weak settings |
| Robots by internet | labs only in cities | four small robots in one lab with cameras | checks a pupil's program before it drives | booking and video | ≤ $500 | [connecting a device](../guides/connect-a-device-to-the-cloud.md) | delay, and somebody must charge them |
| Ten robots, one screen | one device for 50 pupils | ten equal cars | groups compare their settings | teacher sees all ten | ≤ $500 | [Makerspet](../robots/makerspet.md) | ten batteries |
| Measured trial | gap 1 | any of the above | — | tests before, after and three months later | ≤ $1,500 | Peru's study [1] | needs a school year and a partner at a university |
| Workshop on a rickshaw van | no lab at all | tools, printer and robots for one union | — | bookings by phone | ≤ $1,500 | gap 2 | who pays the driver |

### Overdone at showcases

Line followers, obstacle cars, a hand that copies a glove, a sensor kit in a new box, a chatbot in a robot's shell.
**Twists that would stand out:** numbers from real pupils; a robot repaired by pupils in front of the judges; lessons
that a teacher of another subject gave alone; one full class on battery without internet; every file under
[a licence that lets others use it](../guides/choose-a-licence-for-an-open-robot.md).

## What it costs to start in Bangladesh

| What | Price, December 2026 | Where seen |
|---|---|---|
| ESP32 board without a screen | ৳450 to 1,460 | [TechShopBD](https://techshopbd.com/product/esp32-s3-microcontroller-development-board-n16r8-wifi-24ghz) and others |
| Sensor kit with 37 to 45 parts | ৳1,970 to 2,600 | [ElectronicsBD](https://electronics.com.bd/robot-kits/37-in-1-sensor-kit-for-arduino) |
| Arduino starter kit | ৳1,420 to 3,750 | ElectronicsBD, BDTronics (search summary) |
| Packaged robot kit | ৳7,900 to 10,500 | [BDTronics](https://www.bdtronics.com/iot-smart-home-starter-kit-for-stem-learning-coding-arduino-compatible.html) |

Shops change these prices from week to week. **Ordering from abroad** may be cheaper before the tax and not after it:
[the rates and the rules](../guides/import-electronics-into-bangladesh.md).

## Sources

1. [NBER: Laptops in the long run, One Laptop per Child in rural Peru (2025)](https://www.nber.org/papers/w34495), accessed 2026-12-24
2. [The Business Standard: unused laptops, incompetent teachers (2022), on the IMED evaluation of 2018](https://www.tbsnews.net/bangladesh/education/unused-laptops-incompetent-teachers-how-bangladesh-braces-4ir-415774), accessed 2026-12-24
3. [Ouyang and Xu: the effects of educational robotics in STEM education, a multilevel meta-analysis (2024)](https://doi.org/10.1186/s40594-024-00469-4), accessed 2026-12-24
4. [Bonik Barta: teacher skill gap and the digital labs](https://en.bonikbarta.com/bangladesh/xgu3UE2rCwOaR0LN/), accessed 2026-12-24
5. [Prothom Alo: compulsory ICT taught by teachers of other subjects (2026)](https://en.prothomalo.com/youth/education/l8padpf4vl), accessed 2026-12-24
6. [Prothom Alo: teachers and training, from Bangladesh Education Statistics 2025](https://en.prothomalo.com/youth/education/47mlj2iw33), accessed 2026-12-24
7. [Bonik Barta: graduates and computers, from the BBS survey 2024-25 and BANBEIS](https://en.bonikbarta.com/technology/vKVDr3E89TIVCC2C), accessed 2026-12-24
8. [Dhaka Tribune: graduate unemployment reaches 906,000](https://www.dhakatribune.com/bangladesh/415371/graduate-unemployment-reaches-906-000-amid-skills), accessed 2026-12-24
9. [Micro:bit Foundation: 10 million micro:bits (2024)](https://microbit.org/news/2024-12-09/celebrating-10-million-microbits-around-the-world/), accessed 2026-12-24
10. [LEGO Education: SPIKE is retired](https://education.lego.com/en-us/spike-update-2026/), accessed 2026-12-24
11. [BSS: Bangladesh at the 28th International Robot Olympiad (2026-11-18)](https://www.bssnews.net/others/447287), accessed 2026-12-24
12. [Zhang et al.: educational robots, computational thinking and STEM attitudes, a systematic review (2021)](https://doi.org/10.1177/0735633121994070), accessed 2026-12-24
