# Robotics Wiki: restructure plan

**State:** names and groups approved by the owner on 2026-12-24. The branch `restructure` was merged into `main` and deleted on 2026-12-30; new work goes to the branch `research`. The website's new look has
[a plan of its own](robotics-wiki-website-redesign.md).

**Goal:** somebody who starts a robot finds the right robot to copy, the right component with its price and shop, the tools for the job, and
the AI helpers that make it easier, each in one place.

## What is wrong today

| Found on 2026-12-24 | Effect |
|---|---|
| "Design with AI", "Parts", "Tools" and "Learning" do not say what is inside | visitors guess |
| Two folders for one thing: `wiki/tools/` (20 pages) and `wiki/software/` (52) both hold programs | ROS 2 is in one, its packages in the other |
| 29 part pages; none on power, communication, displays or mechanics | a builder finds a motor, but no battery |
| A maker is free text, such as "TowerPro and many others" | nobody can ask for "motors from Waveshare" |
| 1,839 different tags, 1,329 of them used once | tags cannot filter anything |
| 76 rows of AI tools inside four long pages | no list of MCP servers or skill sets |
| No page for FreeCAD, KiCad, Fusion, Onshape, EasyEDA or a slicer | the main design programs are missing |
| Of 55 live sources, 36 were not checked for more than a week | advice on fast tools grows old unseen |

What works stays: one thing a page, a source behind every number, lists made from the pages, and the lint.

## 1. The new structure

```
wiki/
├─ robots/               one flat folder, because a robot can have two types
├─ components/           what ends up in the robot                       (was parts/)
│  ├─ microcontrollers/  Arduino, ESP32, Pico, STM32, Teensy
│  ├─ computers/         Raspberry Pi, Jetson, mini PC
│  ├─ motors/
│  ├─ motor-drivers/
│  ├─ sensors/
│  ├─ power/
│  ├─ communication/
│  ├─ displays-audio/
│  └─ mechanical/
├─ lab-tools/            what stays on the bench                         (new)
│  └─ measuring/  soldering/  wiring/  hand-tools/  3d-printing/  pcb-assembly/  testing/  safety/
├─ build-with-ai/        how to do each job with an AI agent             (was design-with-ai/)
│  ├─ pcb-design/        from the circuit to the ordered board
│  ├─ 3d-cad/  2d-drawing/  simulation/
│  ├─ firmware/  robot-software/                                         (to write)
│  └─ ai-toolbox/        every MCP server, skill set, plugin and AI app in one list
├─ software/             programs and libraries                          (was tools/ and software/)
│  └─ ros2/  simulation/  perception/  navigation/  manipulation/  firmware/  design/
├─ robot-learning/       policies, models, datasets                      (was learning/)
├─ guides/
└─ applications/
skills/  mcp/  sources/  tools/  templates/  projects/                   stay where they are
```

- **`skills/` and `mcp/` do not move:** agents and the installed plugin find them there. The website shows them under Build with AI.
- **`concepts/` and `playbooks/` were empty** and stayed off the website and the front page. Since 2026-12-25 both are full, and both are there.
- **One folder for a circuit and its board.** A circuit says which parts connect to which. The PCB is the real board of that circuit. They are
  two steps of one job, with the same program, MCP servers and skills, so both are in `pcb-design/`, shown as **PCB Design**.

## 2. How things are sorted

1. **The folder says what a thing is,** and a thing has one folder.
2. **Components end up in the robot, lab tools stay on the bench.** What a machine uses up, such as filament or solder, stays with its machine.
3. **`kind` is the smaller group, `maker` the company.** Both come from fixed lists, so they work as filters: Motors → Waveshare,
   Sensors → 2D lidar.
4. **One model, one row of data. A page only where there is more to say:** traps, wiring, how it compares. So hundreds of models fit without
   hundreds of pages.
5. **Tags come from a fixed list** of about 60 words. Every other word moves to `keywords`, which only the search reads.
6. **A page is named after the family:** `<maker>-<family>.md`. Three names change: `odrive-s1` to `odrive`, `zltech-zllg65` to
   `zltech-zllg`, `raspberry-pi-5` to `raspberry-pi`.

## 3. Robots

`category` becomes `types`: one or two words from this list, the main one first.

| Type | Shown as | Robots on 2026-12-25, second types counted |
|---|---|---|
| `robot-arm` | Robot Arms | 18 |
| `hand-gripper` | Hands & Grippers | 9 |
| `mobile-robot` | Mobile Robots | 19 |
| `mobile-manipulator` | Mobile Manipulators: wheels and arms | 26 |
| `humanoid` | Humanoids | 24 |
| `robot-dog` | Robot Dogs: four legs | 11 |
| `other-walker` | Other Walkers: two or six legs | 4 |
| `drone` | Drones | 5 |
| `companion` | Companions & Desk Pets | 9 |
| `water-robot` | Water Robots | 4 |
| `exoskeleton` | Exoskeletons | 3 |

The first 103 robots all fit, and so do the 17 of research batch 7; and `other` is no longer needed. [Appendix A](#appendix-a-robots-whose-type-changes) names those that change.

**Not types, but filters of their own:** what it is used for (`use_cases`), how it moves (`drive`), arms, cost, openness and how hard it is to
build. `build.difficulty` is filled for 45 of 103 robots, so step 2 fills it for every robot that somebody can build.

## 4. Components

| Folder | Kinds |
|---|---|
| `microcontrollers/` | chip, board, board with a screen, robot controller |
| `computers/` | single-board computer, GPU module, mini PC, AI accelerator |
| `motors/` | bus servo, PWM servo, gear motor, hub motor, joint motor, stepper, BLDC motor, swerve module, linear actuator |
| `motor-drivers/` | DC, BLDC, stepper, servo adapter |
| `sensors/` | camera, depth camera, 2D lidar, 3D lidar, IMU, distance, encoder, force, GPS, touch, current, air and climate |
| `power/` | battery, BMS, converter, fuse, emergency stop, connector and wire |
| `communication/` | CAN, RS485, Wi-Fi and Bluetooth, LoRa, RC receiver, mobile network |
| `displays-audio/` | screen, LED, speaker, microphone, button, joystick |
| `mechanical/` | wheel, caster, gearbox, bearing, belt and pulley, extrusion, screw, sheet |

**A row** lives in `models.yaml` in the folder. This one is made from today's page:

```yaml
- id: waveshare-ddsm115
  maker: waveshare
  model: DDSM115
  kind: hub-motor
  does: A wheel with motor, driver and encoder inside, and no gearbox
  specs: {rated_torque_nm: 0.96, stall_torque_nm: 2.0, speed_rpm: 115, voltage_v: "12-24", mass_g: 765}
  interfaces: [rs485]
  price: {usd: 64.99, as_of: 2026-12-23, url: "https://www.waveshare.com/ddsm115.htm"}
  docs: "https://www.waveshare.com/wiki/DDSM115"
  page: waveshare-ddsm115
```

- **A price stands in one place, the row.** The list and the page both get it from there. Today it is typed into each page's header.
- **`sources/makers.yaml`** holds each company once: its name, website, shop and country.
- **The robots that use a component** still come from the robots' own pages.

**The picture comes with the row** (owner, 2026-12-24). Whoever writes or checks a row has the product's page open, and takes its picture in
the same visit: `pictures/components/<id>.webp` with an entry in `pictures/credits.yaml`, or `how: none` with the reason. The way to do it is
in [the website plan](robotics-wiki-website-redesign.md#components-lab-tools-and-programs).

**Which price.** In USD, without shipping and tax, with its date. First the maker's own shop, then a distributor that ships worldwide, such
as DigiKey, Mouser, Adafruit, Pololu or RobotShop. A marketplace such as AliExpress comes last and is marked as one.

## 5. Lab tools

The checklist is a private list of 236 items for a robotics lab. 179 of them are bench tools
([Appendix C](#appendix-c-the-bench-tools) names them):

| Folder | Holds | Items |
|---|---|---|
| `measuring/` | multimeter, oscilloscope, logic analyser, power supply, battery charger, debugger | 28 |
| `soldering/` | iron, hot air, hot plate, microscope, fume extractor | 11 |
| `wiring/` | stripper, crimping tool, heat gun, sleeves | 5 |
| `hand-tools/` | hand and power tools, cutting, threads, calipers, glue | 55 |
| `3d-printing/` | printers, filament, laser cutter, CNC, scanner | 20 |
| `pcb-assembly/` | stencil, reflow, pick and place, EMC checks | 20 |
| `testing/` | force, heat, battery tests, gamepad and VR for driving a robot | 25 |
| `safety/` | battery bag, extinguisher, glasses, respirator | 15 |

The others are components (24), robots (4), workstations for a guide on which PC to buy (5), and furniture and office things that stay out (24).

- **The same row as a component,** with `level`: `budget`, `good` or `pro`. Each tool gets up to three picks.
- **Prices follow the same rule** as components: international shops, USD, dated. No local price or shop is copied from the private list.
- **The picture comes with the row,** as for components, in `pictures/lab-tools/`.
- **Sets answer "what do I need for this job?"** The first five: a first soldering bench, build an SO-101 arm, put SMD parts on a board, build
  a battery pack, test a motor. A set names rows, and its total is added up from them.

## 6. Build with AI

**Each job is a folder with three short pages** in place of one long one:

| Page | Answers |
|---|---|
| `README.md` | the short answer, every way compared, which is better for whom |
| `steps.md` | how to do it, step by step, and the faults to look for |
| `tests.md` | what was really built, measured or claimed |

`pcb-design/steps.md` goes in this order: the circuit, the layout, the checks, the order.

**The AI toolbox is made from the [source registry](../sources/README.md),** so a tool has one record, and everything in the toolbox can be
checked by the same script. An entry gets one new block, and the registry's `kind` learns two words, `plugin` and `app`:

```yaml
    toolbox: {job: [ros2], does: Lets an agent read and drive a ROS robot through rosbridge, works_with: [ros2], price: free, proof: claimed}
```

**The picture comes with the entry,** in `pictures/programs/`: the program at work, otherwise its logo
([the website plan](robotics-wiki-website-redesign.md#components-lab-tools-and-programs)).

`proof` uses the four words of the AI pages: measured, made, checked, claimed. The page lists the tools by job: CAD and drawings, PCB design,
firmware and debugging, ROS 2, simulation, driving real robots, robot learning, 3D printing, test instruments, parts and datasheets, pictures
and films. The first entries are the 76 rows of today's four pages and [Appendix B](#appendix-b-first-list-for-the-ai-toolbox).

## 7. Software and robot learning

| New folder | From `area` | Pages |
|---|---|---|
| `software/ros2/` | `ros2` | 16 |
| `software/simulation/` | `sim` | 9 |
| `software/perception/` | `perception` | 18 |
| `software/navigation/` | `nav` | 7 |
| `software/manipulation/` | `manip`, `control` | 7 |
| `software/firmware/` | `firmware` | 14 |
| `software/design/` | new: CAD, PCB and slicing programs | 0 |

TensorRT, the only page left, goes to `robot-learning/frameworks/`. The five folders inside `learning/` move as they are.

## 8. Keeping it fresh

MCP servers and skill sets change every week. On 2026-12-24 the script compared 13 fast sources with their repositories: 7 had changed, and
one of them, Copperpour, had 22 new commits in a day.

**Nothing runs by itself** (owner, 2026-12-24): a job on a schedule could use up tokens unseen. There are two occasions.

**1. The weekly check, when the owner asks for it.** The script does the comparing and uses no tokens. The agent then reads only the lines
that changed, says what each change means, and changes nothing without a yes (`/review-sources`).

**2. Before use, one source only.** This rule goes into `AGENTS.md`, the lookup skill and every skill that drives an outside tool:

> Before you work with an MCP server, a skill set or an AI app from this wiki, check that one source. Nothing new: go on. A newer version: read
> its release notes, say what changed, and stay on the version tested here until somebody has tried the new one. No network: say that it was not
> checked.

| What | Look again after | How |
|---|---|---|
| MCP servers, skill sets, plugins, AI apps | 7 days, and before use | script |
| Programs and libraries | 30 days | script |
| AI models, datasets, source lists | 90 days | script |
| Prices of components and lab tools | 90 days, and before anybody buys | open the row's link |
| Robots | 180 days | script, `--pages` |

[check_sources.py](../tools/check_sources.py) already compares commits, releases, licences and archived repositories. It learns four things:

| New | Does |
|---|---|
| `--due` | checks only what is older than the days above |
| `--changed` | prints one line for each source that changed, and nothing for the rest, so that a check costs few tokens |
| `--before-use ID` | one source: the version tested here, the newest one, and links to the release notes between them |
| versions from PyPI and npm | for tools that are not released on GitHub |

Every row of the toolbox shows the date of its last check, so a reader sees how old it is.

## 9. Steps

One step at a time. Each ends with the lint, a local build of the website and one commit. **A push publishes the website, so every push waits
for the owner's word.** The last column says where the work stands: `open`, or the date and the commit.

| # | Step | Done when | State |
|---|---|---|---|
| 0 | Commit the five files that wait from earlier work, and see that no other session is changing the wiki | `git status` is clean | 2026-12-24, `7d09266` |
| 1 | **Move and rename:** 140 pages and the 867 links to them, by script; then the scripts, templates, `AGENTS.md`, the lookup skill and the AI test. Each old web address leads to the new one | the lint has 0 errors, the website 0 broken links, and the AI test is as good as before | 2026-12-24, `987569d` and `aa428bc` |
| 2 | **Headers:** `types` for the robots; fixed lists for types, kinds, makers, uses and tags | the lint refuses a word that is on no list, and no robot is `other` | 2026-12-24, `b8100f3`, `1f15249`, `d7d2e37` and `475c9b2` |
| 3 | **Rows:** `models.yaml`, `makers.yaml` and the lists made from them; the figures of the 29 pages move into rows | each price stands in one place | 2026-12-24, `bd73a1f` and `9dbc710` |
| 4 | **Checks:** the four additions to the script, and the rule before use | one source is checked in seconds, and a weekly check prints only what changed | 2026-12-24, `3294f98` |
| 5 | **AI toolbox** from the registry | one page lists every tool by job, with licence, date and proof | 2026-12-24, `a874ae2` and `a7a8ee5` |
| 6 | **Build with AI:** four long pages become folders of short ones | every page answers one question | 2026-12-24, `f6b99af` |
| 7 | **Components,** in the batches below | each folder has rows and at least one page | done 2026-12-25: batches 1, 2, 3 and 5, `570b28f`, `801726d`, `0b48c76`, `1346580`, `1f51d8b` |
| 8 | **Lab tools:** the 40 most needed first, and the five sets | a beginner can buy a first bench from one page | done 2026-12-25: 40 tools in 92 picks and all five sets, `4c5915a` and `ebefd41` |
| 9 | **What is missing:** robots, design programs, the pages on firmware and robot software | no type or folder is empty | done 2026-12-25: 17 robots `7f11f2c`; 12 design programs, firmware and robot software `a88c8ad` |
| E | **Education, papers and what an AI agent needs:** the eight steps of [their own plan](robotics-wiki-education-and-papers.md), asked for by the owner on 2026-12-25. After step 9, before step 10 | its steps E1 to E8 are done | done 2026-12-25, E1 to E8, the last `fd09afe` |
| 10 | **`docs/plan.md`,** 761 lines of history: a short roadmap and a list of decisions | a new helper reads it in two minutes | done 2026-12-25, `d3271de`: 109 lines |

The website's new look can be built after step 2, because its filters need the fixed lists.

## 10. Research, in this order

| # | Batch | Why first | State |
|---|---|---|---|
| 1 | USB and Pi cameras, servo adapters, mini PCs, the classic ESP32, the Raspberry Pi and Jetson families | robots in the wiki use them, and they have no page or only one: cameras in 15 robots, adapters in 11, mini PCs in 9, the classic ESP32 in 8 | done 2026-12-24, `570b28f` |
| 2 | Power: batteries, BMS, converters, fuses, emergency stops | every robot needs them, and there is no page | done 2026-12-24, `801726d` |
| 3 | Motors and drivers, one maker after the other: Waveshare, Yahboom, Hiwonder, Feetech, ROBOTIS, DFRobot, Pololu | the owner's own example | done 2026-12-24, `0b48c76` |
| 4 | The AI toolbox: read each entry at its source | changes fastest | 2026-12-24, `a7a8ee5`: 96 tools |
| 5 | Sensors by kind, then communication, displays and mechanics | fills the empty folders | done 2026-12-25, `1346580` (sensors), `1f51d8b` (the rest) |
| 6 | Lab tools: the first 40, then the rest | | the first 40 done 2026-12-25, in 92 picks, with all five sets, `4c5915a` and `ebefd41`. Of the rest, 35 are open as [steps T1 to T6](research-list.md#lab-tools) |
| 7 | Robots: drones, water robots, exoskeletons; then kits from Waveshare, Yahboom and Hiwonder | one drone, and none of the other two types | done 2026-12-25, `7f11f2c` |
| 8 | FreeCAD, KiCad, Fusion, Onshape, EasyEDA, OpenSCAD, build123d and a slicer | the main design programs have no page | done 2026-12-25, `a88c8ad` |

The wiki's rules hold for all of it: a source and a date for every number, a maker's claim marked as one, our own words, and nothing private.

## Decisions made on the way

| Date | Decision |
|---|---|
| 2026-12-24 | The fixed lists of words stand in `tools/words.yaml`, each word once |
| 2026-12-24 | The robots stay in one table, sorted by type and then by cost, because the website filters that table. A second table names every robot of a type |
| 2026-12-24 | A section without a page is left off the website by rule, so `concepts/` and `playbooks/` come back with their first page. Both did on 2026-12-25, and no section is empty now |
| 2026-12-24 | A robot without `build.difficulty` cannot be built from what is published: it is only sold finished, or key files are missing. 49 of 103 are such robots |
| 2026-12-24 | A component's header loses maker, model, figures and price to its rows in `models.yaml`. The page shows them in a table that the script writes. The guides keep the dated prices of their own sums |
| 2026-12-24 | The figures of a row are the maker's own; `figures_from` names anybody else. What a row's `docs` or `url` links to was opened, never guessed |
| 2026-12-24 | The list of all models is 48 KB with 109 models. So each folder has a list of its own since step W7 of the website, and the list of components names only the folders |
| 2026-12-24 | After step 3 the restructure waits for the website's new look, steps W0 to W9 of its [plan](robotics-wiki-website-redesign.md). Step 4 comes after W9 |
| 2026-12-24 | The days after which a source is due stand once, as `check_days` in `tools/schema.yaml`. A robot is due 180 days after its `last_verified` |
| 2026-12-24 | The registry has a new kind, now called `app`: a program made for an AI agent to work with, or with an agent inside. It is due after 7 days, a plain `tool` after 30. Ten entries got it, text-to-cad among them |
| 2026-12-24 | A `package` in the registry names what people install from PyPI or npm. Its version then counts as the newest, also when the tool has releases on GitHub; the release notes still come from there |
| 2026-12-24 | `--changed` compares with the baseline, not with the pin: a version we stay on by choice is no news every week. `--before-use` compares with the pin |
| 2026-12-24 | `--changed` and `--before-use` end with 0 for nothing new, 1 for something to read, 2 for a wrong command and 3 when something was not checked. Sources outside GitHub (KiCad, its package index, Blender) are named as not checked each time |
| 2026-12-24 | The rule before use stands in `AGENTS.md`, the lookup skill and the skills that drive an MCP server, a skill set or an AI app. The robot model script that `sim-mujoco` names has it beside its link |
| 2026-12-24 | The kind that step 4 had called ai-app is `app`, and `plugin` is new. Both are due after 7 days. `plugin` is for what its maker gives out as plugins for one agent (Google DeepMind's, OpenAI's). OpenHarness was a `skill` because only its FreeCAD skill was used; it is an app |
| 2026-12-24 | Every live registry entry of the kinds `skill`, `mcp`, `plugin` and `app` has a `toolbox` block, and the lint asks for it. Rejected and retired ones stay out of the page |
| 2026-12-24 | `price` had three words at first: `free`, `free-paid-parts` and `paid`. It is that of the tool alone, without the AI agent |
| 2026-12-24 | `proof` in the toolbox is about what was tried here: more than `claimed` needs a skill in `used_in` that says what was run. For Google DeepMind's plugins it is `claimed`, because only two of their scripts were run |
| 2026-12-24 | A `toolbox` block may have a `name`, because an id such as `robotics-antigravity-plugin` tells a reader little. `works_with` holds plain names and is not checked against a list |
| 2026-12-24 | A tool with several jobs stands in the table of each. On the website it has one card, which each of its jobs shows |
| 2026-12-24 | The picture of a program is 960 x 600 and shown whole, with see-through edges. The credit names the licence of the repository it is from, and `NOTICE` lists them |
| 2026-12-24 | A service that places, routes or reviews with AI, and an AI feature with a name of its own in a CAD program, is an `app` in the toolbox. Plain programs, board languages without an agent and research papers stay out |
| 2026-12-24 | `license` of a closed tool is `proprietary`, and `none` when an open repository has no licence. A closed tool's page is its `url`, so the script names it as not checked, and a person opens it |
| 2026-12-24 | A tool that lives inside a larger repository (ESP-IDF, Isaac Sim, Isaac Lab) has that repository as its `url`, so the script sees new releases and licences |
| 2026-12-24 | A maker's own server comes before a volunteer's for the same thing: Saleae's, Keysight's and Espressif's took the place of three from Appendix B |
| 2026-12-24 | No price on the maker's pages and no fee named in its guide: `not-stated`, a fourth word for `price`, because unknown is not free (Keysight, Nordic) |
| 2026-12-24 | The three pages of a job have three types, `ai-design`, `ai-steps` and `ai-tests`, and the lint asks for all three files. A job counts once, by its `README.md` |
| 2026-12-24 | A tool of the toolbox is named on a job's page with a link to its row, and with what matters for that job only. Its price stands there when the page knows more than the row's one word. A plain program keeps its link and licence on the page |
| 2026-12-24 | Every row of the toolbox has an anchor, its ID, in the first table that names the tool: `ai-toolbox/README.md#copperpour` |
| 2026-12-24 | What is right for every job, such as the four words for proof, stands once, on the page of Build with AI |
| 2026-12-24 | A line with a `#` in `tools/moved.yaml` is a heading that went to another page. The website leads its old address there with a script; without one the visitor stays on the first page of the job, with the row of links. GitHub cannot do it |
| 2026-12-24 | `care` in a `toolbox` block, at most 90 letters: only for what moves real hardware, writes to a chip, puts voltage on a board, or trains on a design on its free plan. 26 tools have one, each taken from `notes` or from what the tool does |
| 2026-12-24 | Research batch 1: an adapter that has a program of its own (OpenRB-150, Waveshare's General Driver) is a `robot-controller`, like OpenCR. What only passes the servo bus on, and what drives servos and nothing else, is a `servo-adapter`. All rows of servo adapters stand on one page, those of the U2D2 and of Waveshare's board too |
| 2026-12-24 | A camera's `fov_deg` holds width x height only. Many makers give the angle from corner to corner: that stands in the note, with the word. `resolution_px` is for plain cameras too. The kind of shutter stands in `does` or the note |
| 2026-12-24 | A Compute Module is a `single-board-computer`, with "needs a carrier board" in its note. One row for each module, named after its version, not for all of a maker's 32 |
| 2026-12-24 | A robot's `stack` names the row where its maker names the model, and the page where only the kind is known, such as `usb-camera` for a camera without a name |
| 2026-12-24 | Research batch 2: six new keys in `spec_keys`: `battery_v`, `capacity_ah`, `energy_wh` and `cells` for batteries and BMS, `output_v` for converters, `max_voltage_v` for fuses, contacts and plugs. `voltage_v` of a converter is its input. The energy of a battery stands in its row only when its maker names it |
| 2026-12-24 | `power/` has no kind for a charger and none for a power monitor. The rules for charging stand on the page of the batteries, and monitors such as the INA219 belong to `current-sensor` in `sensors/`, batch 5. A box that shares out fused branches is a `fuse`; a battery board that feeds a Raspberry Pi is a `converter` |
| 2026-12-24 | A robot's `stack` has no field for power, and none was added: "Used in" stays empty for this folder. The pages name the robots in "Seen in", and ten robot pages link back in their text |
| 2026-12-24 | A maker's row that covers several versions of one board, such as LLT's BMS, has the lowest price and says so in its note. A price that only a copy by somebody else has is left empty |
| 2026-12-24 | Research batch 3: a servo that Waveshare sells under its own name (ST3235, ST3025) is a row of Feetech, with Waveshare's price, like the STS3215. Where only the figures are the same (CF35-12, SC09, RSBL85-12), the page or the note says so, and the row takes no price from it |
| 2026-12-24 | One name with two voltages is two rows, because the wrong supply destroys it: STS3095 for 7.4 V and for 12 V |
| 2026-12-24 | When a maker contradicts itself, the row takes the figure that is safe for the hardware, and the note names the other. Two of Hiwonder's servos (HTS-21H, HX-12H) have no row, because their pages show the figures of a servo for another voltage |
| 2026-12-24 | A maker's "rated torque" that its own voltage and current cannot give stays out of the row, and the note says why (Yahboom's 520 and TT motors). `encoder_counts` of a gear motor has all four edges and the gear ratio in it; when the maker gives only lines, it is computed, and the note says so |
| 2026-12-24 | A board that drives motors, reads their encoders and has a motion sensor is a `robot-controller`, also when it stands beside a computer (Yahboom's ROS control board, Hiwonder's RRC Lite). One that only holds the speed of motors is a `dc-driver`. Waveshare's board for its hub motors is a `servo-adapter`: the drivers are in the wheels |
| 2026-12-24 | Dynamixel Y and P are `joint-motor`, like Damiao's: they have a rated torque and are made for arm joints. All other Dynamixels are `bus-servo` |
| 2026-12-24 | Research batch 5, sensors: a sensor for a line on the floor or for an edge is a `distance-sensor`, because it tells near from far by reflected light. An amplifier for load cells is a `force-sensor`: nobody buys it for anything else. The end switch and the bumper are `touch-sensor`; a switch that people press stays `button` |
| 2026-12-24 | Two new keys in `spec_keys`: `force_n`, and `position_error_m` for GPS without corrections. `max_voltage_v` and `rated_current_a` now hold also what a current sensor may touch and measure. An I2C address stands in the note, because it often decides |
| 2026-12-24 | The supply and the size in a row are those of the board that is sold, not of the chip on it. Where the board passes its supply on to the signal pins, the note says so. Percent errors, addresses and the versions of one model stand in the note |
| 2026-12-24 | Each of the eight small kinds of sensor has one family page, named after its kind. The 2D lidars of all makers without a page of their own share `2d-lidar.md`. Every page on distance, touch, force, lidar and air says that these are no certified safety devices |
| 2026-12-24 | An optical flow sensor, such as SparkFun's PAA5160E1, has no fitting kind and got no row; no kind was added. The MicroStrain modules of two robots have none either, because their maker's pages could not be opened |
| 2026-12-25 | Research batch 5, communication, displays and mechanics: four new keys in `spec_keys`: `bit_rate_mbps`, `band_mhz`, `bore_mm` and `load_kg`. `channels` now also counts the buses of an adapter, the outputs of an RC receiver and the microphones of an array, and `power_w` of a loudspeaker or its amplifier is the power of the sound. Whether a CAN adapter knows CAN FD and SocketCAN, where its resistor is and whether it is isolated stand in the note, because no number says it |
| 2026-12-25 | Ten family pages for 20 kinds, neighbours together: `can`, `rs485`, `rc-receiver`, `radio-module` (Wi-Fi, LoRa, mobile network); `screen` (with LEDs), `microphone-speaker`, `button-gamepad`; `wheel-caster`, `bearing-belt-gearbox`, `frame-fastener`. No kind is empty |
| 2026-12-25 | A gamepad is a `joystick`: people hold it to give two directions. The gamepad of the lab tools list can link to it. Slide rails, drawer slides and turntables are a `bearing`. A sheet that a service cuts to a drawing is a `sheet` without a price, because its price comes from the drawing |
| 2026-12-25 | A set of four wheels or a pair is one row, with the mass of one and the price of all, and the note says so. A price that a shop shows only in another currency stays out of the row and stands in the note (VEX, ruthex, CANable) |
| 2026-12-25 | mjbots' pi3hat is in the `mcu` field of Upkie, which already named it in words. The other parts of this batch have no fitting field in `stack`: the robots' pages link to them in their text |
| 2026-12-25 | No row for a strain wave gear and none for a 30 or 40 mm profile: no page with both the maker's figures and a price could be read. The pages say so |
| 2026-12-25 | Research batch 6, first part, lab tools: 16 tools with 42 picks. `tool_folders` and `tool_kinds` in `tools/words.yaml` name the folders and tools of section 5 and Appendix C. A tool has at most one pick for each `level`, and each row says in `when` when to take it. The page type is `lab-tool`, because `tool` is the software's |
| 2026-12-25 | "Solder with flux and wick" and "cutters with pliers and tweezers" stay one tool each, as in Appendix C, but nobody sells them as one thing. So such a kind has `pieces`: each piece has a row, a price and levels of its own, and a set takes one of each |
| 2026-12-25 | A set names tools and not rows, so that one level changes every pick, as the website plan asks. Where a tool has no pick of a level, the nearest cheaper one counts, or else the next dearer one. `not_in_sum` names what is needed besides. All five sets are in `wiki/lab-tools/sets.yaml`; one that waits for a tool has no page and stands in no list. `sets/` is therefore a ninth folder in `lab-tools/`, with no rows in it |
| 2026-12-25 | The set for testing a motor names the USB-CAN adapter as a row of the components: the first use of `component` in a set. Gamepads, heat-set inserts and bus adapters get no second row |
| 2026-12-25 | Six new keys in `spec_keys`: `display_counts`, `bandwidth_mhz`, `sample_rate_msps`, `adc_bits`, `temperature_c` and `diameter_mm`. The measuring category of a meter, the mains voltage of an iron and the standard of glasses stand in the note, because no single number says them |
| 2026-12-25 | Eight pages, each where a reader must choose or can get hurt: multimeter; DC power supply; oscilloscope with logic analyser; debugger with USB-to-UART; soldering station with solder and flux; fume extractor; heat gun with heat-shrink; safety glasses. The USB-C power meter, PCB holder, wire stripper and cutters are rows only |
| 2026-12-25 | A maker's or an official body's own document decides what protects people. The British HSE says that small fans with a carbon mat take out only a small part of the solder smoke: the FA-400 is still the cheap pick, and its row and page say so. A shop's "CAT IV" for the BM235 gives way to the manual |
| 2026-12-25 | No pick for a leaded solder: the page says when somebody may want it. No row for an ST-LINK, because no shop could be read that sells it alone with a price in dollars |
| 2026-12-25 | Research batch 6, second part, lab tools: the other 24 tools of the first 40, with 50 picks, so all five sets show. Five kinds are new in `tool_kinds`: `component-kit`, `breadboard-jumper-wires`, `crimping-tool`, `metric-hex-keys` and `caliper`, with the names and folders of Appendix C |
| 2026-12-25 | Breadboard with jumper wires, and ESD mat with strap, have `pieces` like solder with flux and wick: they are bought one by one, and a set takes one of each. A steel box for packs is a pick of `lipo-bag`, because it does the same job better |
| 2026-12-25 | Three tools have one pick only: a hot plate, a cell resistance tester and a tachometer, because no second one was found that is better for its higher price or has a price in dollars. The extinguisher has one too, for the reason below |
| 2026-12-25 | The set for the SO-101 has a multimeter in place of the USB-C power meter: the servos of the arm are fed through a round plug and not through USB, and mixing up 5 V and 12 V is the common mistake |
| 2026-12-25 | What a bag, a box and an extinguisher for lithium batteries can do is told with the words of fire services and test bodies. No row and no page calls one of them tested for lithium batteries. The first advice stays that of the page on batteries: everybody out, and call the fire service. The Lith-Ex of AVD stands on the page only, without a row, because no price in dollars was found |
| 2026-12-25 | One new key in `spec_keys`: `work_area_mm`, for what a printer prints and what lies on a hot plate. Cut levels, the range of a tachometer and the size of wires stand in the note or in `when` |
| 2026-12-25 | Seven pages: battery charger; battery spot welder; battery testers; LiPo bag and extinguisher; FDM printer with PLA; hot air with hot plate; thermal camera. The other new tools are rows only |
| 2026-12-25 | A shop that shows prices in the money of the visitor's country is read with its own address for US dollars (`?currency=USD`), which then is the row's link. A price for a limited time is used, and the note says that it is a sale price |
| 2026-12-25 | A shop that answered with a refusal or a bot check gave no price: Seeed, GetFPV, Ace Hardware, DigiKey, Prusa and others. A maker's page that could not be opened (HOTA, ZKETECH) is replaced by the shop's page, and `figures_from` says so |
| 2026-12-25 | Research batch 7, the missing robots: 17 new pages, so 120 robots. Drones: Holybro X500 V2, Flix, LiteWing, ModalAI Starling 2. Water robots: BlueROV2, BlueBoat, OpenMantaClaus, LoCO AUV. Exoskeletons: OpenExo, EduExo Pro, AirExo-2. Kits: Waveshare UGV Rover and RoArm-M2, Yahboom ROSMASTER X3 and M3 Pro, Hiwonder MentorPi and PuppyPi. BlueROV2 and OpenExo are full profiles, the others short cards |
| 2026-12-25 | A new word for `drive`: `thrusters`, for robots that propellers push through the water. Without it they would stand among those that do not move |
| 2026-12-25 | A prosthesis takes the place of a limb and is not worn over one, so the Open Source Leg is no `exoskeleton`. No type was added for one robot: the page of OpenExo names it and says why it is not in the list |
| 2026-12-25 | AirExo-2 has no motors and records how a person moves. It is worn on the arms, so it is an `exoskeleton`, and the page says at once that it helps a robot and not its wearer |
| 2026-12-25 | Agilicious got no page: its licence allows only researchers to whom the university gives access, and its repository has not changed since March 2023. MeCO, an underwater robot of the makers of LoCO, waits: its repository of documents has not changed since July 2024 |
| 2026-12-25 | "No licence file" is told as it is. Yahboom's two robots are `closed-reference`, like its cars before, because the lessons are public and nothing says that the code may be used. Flix is `partial` for the same reason, although all its files are there |
| 2026-12-25 | A robot whose price stands only in Swiss francs or Australian dollars has an empty `cost` and the price in the text (EduExo Pro, OpenMantaClaus). A shop that refused the script gives no price (ModalAI, Holybro); for the X500 another shop's price stands |
| 2026-12-25 | For a kit in several versions the frontmatter has the cheapest price, and the text says what is not in it. Often that is the computer or the battery |
| 2026-12-25 | Pages on robots that fly, swim or are worn have a part called Safety. What comes from a source is marked with its number, and the rest is called our own advice. No page calls an exoskeleton safe to wear |
| 2026-12-25 | OpenExo's price and mass were read once, in the preprint. The second reading was refused by bioRxiv. In a normal browser it opened later that day, and both are right |
| 2026-12-25 | Research batch 8, design programs: 12 pages in `software/design/`. Beside the eight of the list: CadQuery, SolidWorks, and two that make a URDF out of CAD, onshape-to-robot and RobotCAD, because robots of this wiki got their models that way. build123d and CadQuery have a page each: a reader finds both names in tests and in agents' answers |
| 2026-12-25 | OrcaSlicer, PrusaSlicer and Bambu Studio share one page, `slicers.md`: they are one family, and the reader's question is which one to take. Its version is that of OrcaSlicer; the two others stand in its table. Its `area` is `cad` |
| 2026-12-25 | A page on a commercial program has a part "Price and terms", from the maker's own terms opened that day. Autodesk's site refused the script, so the terms of Fusion came from another company's reading at first. In a normal browser Autodesk's own pages opened later that day and say the same; they are the page's sources now. The new Fusion plans of January 2027 stand there too |
| 2026-12-25 | Altium, tscircuit, atopile, Freerouting, Blender and Cura got no page: the first four are compared on the page of PCB design, Blender has a skill, and Cura is a line in `slicers.md` |
| 2026-12-25 | A program that has a picture shows it in the head of its page, like a component (`tool_page` in `tools/build_site.py`). The 71 older pages of Software have no picture, so they stay pages of text, and the list of Software stays without pictures until most have one |
| 2026-12-25 | The two new jobs are `firmware` and `robot-software`; `job` in `tools/schema.yaml` got the second word. Both are `researched`: the wiki's own skills for firmware and ROS 2 were never run, so nothing on the six pages says that it was tried here |
| 2026-12-25 | In the tests of the two jobs, "made" with the word "authors" is a paper's own result on real hardware. A test on a simulated board, and a benchmark that only starts the nodes, is "checked". A robot whose parts passed and which never drove by itself is "checked, not made" |
| 2026-12-25 | The steps for firmware have a part on the first power-on and four tests of the stop. The person switches the motor power, never the agent, and the page says that a watchdog is no emergency stop |
| 2026-12-25 | Firmware and robot software have no picture of a result yet, because nothing was made here. A board and TurtleBot3 stand for them (`jobs` in `tools/site/tiles.yaml`) |
| 2026-12-25 | Two new entries in the AI toolbox, found on the way: EasyEDA's own skill for its command line, and OpenRUA. RobotCAD brings an MCP server of its own, but it is a CAD workbench first, so it has a page and no row |
| 2026-12-25 | The new robots show their makers' pictures, not our renders. Water pictures and one drone keep their ground, because cutting them out tore their edges |

## Appendix A: robots whose type changes

| Robot | Main type | Second type |
|---|---|---|
| Crazyflie | `drone` | |
| TriFinger | `hand-gripper` | |
| Cassie, Open Duck Mini | `other-walker` | |
| Upkie | `other-walker` | `mobile-robot` |
| Solo and Bolt | `robot-dog` | `other-walker` |
| Sesame | `robot-dog` | `companion` |
| Pixel, Reachy 2, ROBOTIS AI Worker | `humanoid` | `mobile-manipulator` |
| Wheeled robots with a lift (Galaxea R1, RB-Y1 and others) | `mobile-manipulator` | `humanoid` |
| MABEL, PR2 (added 2026-12-24: two arms and a moving head on a lifting torso) | `mobile-manipulator` | `humanoid` |
| Fetch and Freight | `mobile-manipulator` | `mobile-robot` |
| Pepper | `companion` | `humanoid` |
| Vector | `companion` | `mobile-robot` |

All others keep their group: arm to `robot-arm`, gripper to `hand-gripper`, mobile base to `mobile-robot`, social to `companion`, and the other
legged robots to `robot-dog`.

## Appendix B: first list for the AI toolbox

Found on 2026-12-24, with licence and last push read from GitHub that day. **Nothing here was installed or tried.** Four are named in the wiki
already: ros-mcp-server and isaac-sim-mcp on the simulation page, the server inside ESP-IDF on its page, and dimos on MOSS's page.

| Tool | Job | Licence | Last push |
|---|---|---|---|
| [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) | ROS 2 | Apache-2.0 | 2026-12-23 |
| [ros2_mcp](https://github.com/wise-vision/ros2_mcp) | ROS 2 | MPL-2.0 | 2026-12-10 |
| [ros2-engineering-skills](https://github.com/dbwls99706/ros2-engineering-skills) | ROS 2 | Apache-2.0 | 2026-12-23 |
| [ros2-agent-kit](https://github.com/fujitatomoya/ros2-agent-kit) | ROS 2 | Apache-2.0 | 2026-12-20 |
| [Espressif's document server](https://mcp.espressif.com/) and the [server inside ESP-IDF 6](https://developer.espressif.com/blog/2026/04/esp-idf-tools-mcp-server/) | firmware | not read | official |
| [platformio-mcp](https://github.com/jl-codes/platformio-mcp) | firmware | MIT | 2026-11-07 |
| [embedded-debugger-mcp](https://github.com/Adancurusul/embedded-debugger-mcp) | debugging | MIT | 2026-12-08 |
| [stm32-mcp](https://github.com/shieldyguy/stm32-mcp) | firmware | MIT | 2026-10-27 |
| [mujoco-agent](https://github.com/agent-next/mujoco-agent), once mujoco-mcp | simulation | MIT | 2026-10-19 |
| [benchtop-mcp](https://github.com/4kwang17/benchtop-mcp) | simulation | MIT | 2026-12-16 |
| [isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) | simulation | MIT | 2026-10-13 |
| [dimos](https://github.com/dimensionalOS/dimos) | driving real robots | Apache-2.0 | 2026-12-23 |
| [MAVLinkMCP](https://github.com/ion-g-ion/MAVLinkMCP) | drones | MIT | 2026-08-31 |
| [reachy-mini-mcp](https://github.com/jackccrawford/reachy-mini-mcp) | driving real robots | MIT | 2026-07-29 |
| [lerobot-mcp](https://github.com/noah-wardlow/lerobot-mcp) | robot learning | Apache-2.0, says PyPI | 2026-09-25 |
| [mcp-3D-printer-server](https://github.com/DMontgomery40/mcp-3D-printer-server) | 3D printing | GPL-2.0 | 2026-12-23 |
| [Kiln](https://github.com/codeofaxel/Kiln) | 3D printing | AGPL-3.0 | 2026-12-23 |
| [sheetsdata-mcp](https://github.com/octoco-ltd/sheetsdata-mcp) | parts and datasheets | MIT | 2026-12-23 |
| [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | pictures and films | GPL-3.0 | 2026-12-21 |

**Quiet for more than 180 days,** so look twice: [unitree-go2-mcp-server](https://github.com/lpigeon/unitree-go2-mcp-server) (2026-06-10),
[saleae-logic2-mcp](https://github.com/hsoffar/saleae-logic2-mcp) (2026-03-09), [scope-mcp](https://github.com/Netlist-Studio/scope-mcp)
(2026-02-23), [robot_MCP](https://github.com/IliaLarchenko/robot_MCP) for the SO-101 (2025-08-12). **Without a licence:**
[esp-mcp](https://github.com/horw/esp-mcp) and [arduino-mcp](https://github.com/niradler/arduino-mcp), both quiet for a year.

**What became of it** (2026-12-24, each read at its source): all of the table is in the toolbox. Of those below it, only unitree-go2-mcp-server is,
marked as quiet. Left out: saleae-logic2-mcp and scope-mcp, because Saleae and Keysight now have servers of their own; robot_MCP, because LeRobot
changed since its last update; esp-mcp and arduino-mcp, because they have no licence and others do the same.

## Appendix C: the bench tools

The 179 items by folder. "Two" means a basic and a professional one, or a second smaller one: in the wiki that is one tool with several picks.

| Folder | Tools |
|---|---|
| `measuring/` | multimeter (two), AC/DC clamp meter, LCR meter, USB-C power meter, test leads and clips, adjustable DC power supply (two), battery charger, battery spot welder, electronic load, voltage pen and socket tester, insulated electrician's tools, insulation tester, variac or isolation transformer, breadboards and jumper wires, component kit, servo and motor tester, oscilloscope, logic analyser (two), USB-to-UART adapter, CAN-USB adapter (two), JTAG/SWD debugger (two), USB isolator, signal generator |
| `soldering/` | soldering station, hot air station (two), hot plate, solder with flux and wick, PCB holder, fume extractor, digital microscope, HDMI inspection microscope, ESD mat and strap, bench light with magnifier |
| `wiring/` | wire stripper, crimping tools, heat gun, heat-shrink set, cable ties with sleeves and tapes |
| `hand-tools/` | precision screwdrivers, cutters with pliers and tweezers, hot glue gun, caliper, micrometer, steel rule and tape, combination square, scriber and centre punch, angle gauge, feeler and radius gauges, dial indicator, thread pitch gauge, precision scale, platform scale, metric and inch hex keys, screwdriver and bit set, spanners, sockets, pliers, circlip pliers, mallet and hammer, pin punches, cordless drill, drill press, rotary tool, angle grinder, jigsaw, mitre saw, bench grinder, hacksaw, files, deburring tool, drill bits, step drills and countersinks, hole saws, tin snips, tube cutter, metric and inch taps, metric dies, thread repair kit, torque screwdriver, torque wrench, rivet gun, bench vice, drill press vice, clamps, arbor press, bearing puller, thread locker, retaining compound, epoxy, super glue, grease |
| `3d-printing/` | enclosed FDM printer, large or multi-material printer, resin printer, wash and cure station, filament dryer, PLA, PETG, TPU, carbon-fibre filament, hardened nozzle, spare build plate, resin, heat-set inserts and tool, print finishing kit, CNC router, end mills, PCB milling supplies, laser cutter, mini lathe, 3D scanner |
| `pcb-assembly/` | solder paste, stencil printer, vacuum pick-up pen, SMD resistor and capacitor books, SMD storage, reflow oven, pick-and-place machine, ultrasonic cleaner, conformal coating, pogo-pin fixture, handheld and bench spectrum analysers, near-field probes, EMC fix kit, DC LISN, transient limiter, RF current clamp, EMC antenna, ESD gun, vector network analyser |
| `testing/` | battery capacity tester, cell resistance tester, DC power logger, battery cycler, thermal camera (two), thermocouple logger, sound level meter, lux meter, force gauge and its stand, load cell kit, motor test bench, tachometer, USB data logger, motion tracking, laser distance meter, camera calibration board, test area kit, tripod, calibration weights, payload weights, gamepad, 3D mouse, VR headset |
| `safety/` | CO2 and powder extinguishers, fire blanket, smoke detector, LiPo bag, steel battery box, lithium battery extinguisher, battery charging cabinet, safety glasses, gloves, ear defenders, respirator, first-aid kit, eyewash, shop vacuum |
