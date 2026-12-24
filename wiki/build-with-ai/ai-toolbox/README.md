# AI Toolbox

MCP servers, skill sets, plugins and AI apps that help an agent to build robots, sorted by the job they do. **A row is not a
recommendation:** most of these tools were not tried here, only read about on their own pages.

Which way of working is better for whom is on the page of each job: [PCB design](../pcb-design/README.md), [3D CAD](../3d-cad/README.md),
[2D drawing](../2d-drawing/README.md) and [simulation](../simulation/README.md).

## How to read it

"Proof" says how far a result was proved. Where the word is a link, it leads to the skill that says what was tried here:

| Proof | Means |
|---|---|
| **Measured** | somebody built it and measured it |
| **Made** | it was built, and it worked |
| **Checked** | it was run here, and passed the software's own checks only |
| **Claimed** | only the maker says so, or somebody else tried it: then the page of the job tells of it |

- **Price** is that of the tool alone. The AI agent that uses it may cost money too. "Free with paid parts" means that some of its
  functions use a service or a plan that can cost money.
- **Last check** is the day when somebody last read its page, its licence and its newest version.
- **What to know before you trust one** (it moves a real robot, sends your files to a service, needs a key, or is quiet) stands under `notes` of its
  ID in [the source registry](../../../sources/registry.yaml). A tool in "Driving real robots" can move a machine, and one in "Firmware and
  debugging" can overwrite a chip: try it in simulation or with the motor power off first.
- **Tested here** is the version that was run for this wiki. Without one, none was.
- **The pictures** on the website are the makers' own: [whose each is, and its licence](../../../pictures/credits.yaml).

## Before you use one

A tool like these runs as you, with your files. They change every week, so check the one you want first, in the wiki's folder:

```bash
uv run tools/check_sources.py --before-use ID
```

The ID stands behind or under the name when it differs from it. Nothing new: go on. A newer version: read its release notes, and stay on the
version tested here until somebody has tried the new one. For a tool that nobody tried here, first go through
[Before you take something from outside](../../../sources/README.md#before-you-take-something-from-outside).

<!-- index:start -->
**96 tools.** One that does several jobs stands at each of them.

## CAD and drawings

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | Skill set | Draws block, state, layer and exploded diagrams as one web page or SVG, and checks their geometry and contrast | Claude Code, Codex, Cursor, draw.io | Free | MIT | [Checked](../../../skills/diagram-figures/SKILL.md) | 2026-12-24 | 2.6.153 |
| [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) `freecad-mcp` | MCP server | Lets an agent build and change a model in the open FreeCAD, look at it, run Python scripts and start a strength check | FreeCAD, any MCP client | Free | MIT | [Checked](../../../skills/cad-freecad-mcp/SKILL.md) | 2026-12-24 | 0.1.28 |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Adam](https://adam.new/) `adam` | AI app | An agent that makes and changes parts and drawings in the CAD program you have; also an MCP server for your own agent | Fusion, Onshape, SolidWorks, Inventor, KiCad, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [Autodesk's AutoCAD server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-AutoCADCivil3DMcp/files/ADSKMCP_AutoCADCivil3DMcp_autodesk_autocad_civil_3d_mcp_html.html) `autocad-mcp` | MCP server | Lets Autodesk's own assistant search, count and select the objects of the drawing open in AutoCAD, on Windows | AutoCAD, Civil 3D, Autodesk Assistant | Paid | proprietary | Claimed | 2026-12-24 | — |
| [Autodesk's Fusion MCP servers](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm) `fusion-mcp` | MCP server | Three servers by Autodesk: one models in the Fusion you have open, one reads project data, one runs Fusion in the cloud | Autodesk Fusion, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) `awesome-copilot` | Skill set | A large collection of add-ons for coding agents. For robots: a skill for FreeCAD scripts and one for parts to print | GitHub Copilot, FreeCAD | Free | MIT | Claimed | 2026-12-24 | — |
| [Backplane](https://github.com/BackplaneWorks/Backplane) `backplane` | AI app | A workspace where your agent edits KiCad, SolidCraft and FreeCAD files while you watch the board and compare versions | KiCad, SolidCraft, FreeCAD, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [build123d-mcp](https://github.com/pzfreo/build123d-mcp) | MCP server | Lets an agent build a part in small Python steps, look at it, measure it, and write STEP, STL, SVG or DXF | build123d, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [CADAM](https://github.com/Adam-CAD/CADAM) `cadam` | AI app | An open web page that turns words or a picture into an OpenSCAD part, with a slider for each size it found | OpenSCAD, a browser | Free with paid parts | GPL-3.0 | Claimed | 2026-12-24 | — |
| [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) `claude-3d-builds` | AI app | Claude makes a 3D object from words, a photo or a sketch; you push it in a physics scene, and get print files and steps | Claude | Paid | proprietary | Claimed | 2026-12-24 | — |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) `cli-anything` | Skill set | Gives desktop programs a command line that an agent can use, with a ready skill for each: FreeCAD, Blender, draw.io, 3MF files | FreeCAD, Blender, draw.io, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [draw.io's server and plugins](https://github.com/jgraph/drawio-mcp) `drawio-mcp` | MCP server | By draw.io itself: an agent makes diagrams that open in the draw.io editor, in the chat or as files in your project | draw.io, Claude, ChatGPT, Claude Code, Codex | Free | AGPL-3.0 | Claimed | 2026-12-24 | — |
| [Excalidraw MCP and skill](https://github.com/yctimlin/mcp_excalidraw) `mcp-excalidraw` | MCP server | Gives an agent a live Excalidraw page: it draws, looks at a picture of its work, corrects it and saves the file | Excalidraw, Claude Code, Codex, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [Interactive Architecture Diagrams](https://github.com/konraddzbik/architecture-diagram-skill) `architecture-diagram` | Skill set | Makes a page that plays a system's data flow step by step, to click through; can be exported to Mermaid and draw.io | Claude Code, Gemini CLI, GitHub Copilot | Free | MIT | Claimed | 2026-12-24 | — |
| [Kiln](https://github.com/codeofaxel/Kiln) `kiln` | MCP server | An agent designs a part in OpenSCAD, checks if it can be printed, and prints it on your printer when you agree | OpenSCAD, Bambu Lab, Prusa, Klipper, OctoPrint, any MCP client | Free with paid parts | AGPL-3.0 | Claimed | 2026-12-24 | — |
| [Meshy](https://www.meshy.ai/) `meshy` | AI app | Turns a picture or words into a mesh for a figure or a cover, not for parts that must fit; agents can use it by MCP | Claude Code, Cursor, Blender, slicers, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [Onshape FeatureScript MCP](https://www.onshape.com/en/features/featurescript-mcp) `onshape-featurescript-mcp` | MCP server | Lets an agent write, test and repair custom features for Onshape in its own language, FeatureScript | Onshape, Claude, ChatGPT, Gemini | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [SolidCraft](https://github.com/tangency-labs/solidcraft) `solidcraft` | AI app | An open CAD program for parts, assemblies and drawings, with an MCP server and a chat panel for the agent you choose | Windows, macOS, Linux, a browser, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [SolidWorks AI companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions) `solidworks-ai-companions` | AI app | AURA answers questions; LEO builds assemblies, adds features to STEP files, starts simulations and repairs errors | SolidWorks | Paid | proprietary | Claimed | 2026-12-24 | — |
| [Tripo](https://www.tripo3d.ai/) `tripo` | AI app | Turns a picture or words into a mesh, and can split it into parts; for looks, not for parts that must fit | Blender, Unity, Unreal, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [Zookeeper in Zoo Design Studio](https://zoo.dev/zookeeper) `zoo-zookeeper` | AI app | An agent inside Zoo's CAD program: from words, a picture or a sketch it makes a part that stays editable as code | Zoo Design Studio, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |

## PCB design

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Copperpour](https://github.com/Copperpour/Copperpour) `copperpour` | MCP server | Lets an agent draw schematics, place and route the open board, run ERC and DRC, find JLCPCB parts and write factory files | KiCad 10, any MCP client | Free | AGPL-3.0 | [Checked](../../../skills/pcb-kicad-mcp/SKILL.md) | 2026-12-24 | 0.21.1 |
| [kicad-happy](https://github.com/aklofas/kicad-happy) | Skill set | Reviews a KiCad design before the order: supply voltages, filters, EMC risks; also finds parts, prices and datasheets | KiCad, Claude Code, Codex, GitHub Copilot | Free | MIT | [Checked](../../../skills/pcb-design-review/SKILL.md) | 2026-12-24 | 3.0.2 |
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Backplane](https://github.com/BackplaneWorks/Backplane) `backplane` | AI app | A workspace where your agent edits KiCad, SolidCraft and FreeCAD files while you watch the board and compare versions | KiCad, SolidCraft, FreeCAD, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [Cuprio](https://cuprio.dev/) `cuprio` | AI app | A hosted board studio for your own agent or for Cuprio's: live parts, routing, a heat estimate, a case and factory files | KiCad, Claude, ChatGPT, Codex, Cursor | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [DeepPCB](https://deeppcb.com/) `deeppcb` | AI app | Routes a board whose parts you have placed; its assistant reads the board and sets the rules you ask for in words | KiCad, Altium, Allegro, OrCAD, Eagle | Paid | proprietary | Claimed | 2026-12-24 | — |
| [DRCY by AllSpice](https://allspice.io/drcy) `drcy` | AI app | Reviews a schematic against the datasheets at each design review, and answers questions about the design | AllSpice | Paid | proprietary | Claimed | 2026-12-24 | — |
| [EasyEDA API skill](https://github.com/easyeda/easyeda-api-skill) `easyeda-api-skill` | Skill set | By EasyEDA itself: teaches an agent the editor's programming interface, and a small bridge runs its code in the editor | EasyEDA Pro, Claude Code, OpenCode | Free | none | Claimed | 2026-12-24 | — |
| [easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent) | Skill set | Leads an agent from one paragraph to a board in EasyEDA Pro: parts, schematic, layout and checks, read back at each step | EasyEDA Pro, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [eda-agent](https://github.com/salitronic/eda-agent) | MCP server | Lets an agent read and change the design that is open in Altium Designer; KiCad and EasyEDA Pro can be used too | Altium Designer, KiCad, EasyEDA Pro, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Flux](https://www.flux.ai/) `flux` | AI app | A circuit board editor in the browser with an agent that plans, draws, places and routes; other agents can use it by MCP | a browser, any MCP client | Paid | proprietary | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [HeyPCB](https://github.com/HeyPCB/heypcb-mcp) `heypcb-mcp` | MCP server | Lets an agent order a board from HeyPCB's design service, or design it itself and check the KiCad files on your computer | KiCad, Claude Code, Codex, Cursor | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [JITX](https://www.jitx.com/) `jitx` | AI app | Your agent writes a fast board as Python; JITX makes schematic and layout from it, and starts field simulations | Python, Altium, Xpedition, Ansys HFSS | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [KiCad MCP Pro](https://github.com/oaslananka/kicad-mcp-pro) `kicad-mcp-pro` | MCP server | Lets an agent review a KiCad design with 25 tools that only read; other profiles let it edit and write factory files | KiCad, any MCP client | Free | AGPL-3.0 | Claimed | 2026-12-24 | — |
| [KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server) `kicad-mcp-server` | MCP server | Lets an agent draw schematics, make symbols, place and route parts, run the rule checks and write factory files | KiCad 9 and 10, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) | Skill set | Eight skills and about 40 scripts that lead an agent from the brief to Gerbers, with 72 mistakes made on a real robot board | KiCad 10, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) `openpe` | AI app | A desktop program for power electronics where you and an agent edit the schematic and the board, and simulate the circuit | KiCad 10 files, Codex, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [PCBL](https://github.com/dberget/pcbl) `pcbl` | AI app | A small language for circuit boards: the agent writes text, a compiler places and routes it, and a separate program checks it | KiCad files, Linux | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Quilter](https://www.quilter.ai/) `quilter` | AI app | Places and routes a finished schematic by itself, offers several layouts, and works around what you drew | KiCad, Altium, Allegro, Xpedition | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [SheetsData](https://github.com/octoco-ltd/sheetsdata-mcp) `sheetsdata-mcp` | MCP server | Finds parts at JLCPCB, Mouser and DigiKey and reads their datasheets for an agent: pins, limits, and the row it used | Claude Code, Cursor, Gemini CLI, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Traceformer](https://traceformer.io/) `traceformer` | AI app | Checks a finished schematic against the datasheets of its parts, and names the page behind each finding | KiCad, Altium | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |

## Firmware and debugging

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Arduino MCP Server](https://github.com/hardware-mcp/arduino-mcp-server) `arduino-mcp-server` | MCP server | Lets an agent compile and upload an Arduino sketch, read and write the serial port, and check a pin's current first | Arduino CLI, Arduino boards, ESP32, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Embedded AI Harness](https://github.com/SensorsIot/Embedded-AI-Harness) `embedded-ai-harness` | Skill set | Leads an agent from an idea to tested firmware: a written spec first, then code, flash and tests on a real ESP32 | ESP32, Claude Code | Free | MIT | Claimed | 2026-12-24 | — |
| [Embedded Debugger MCP](https://github.com/Adancurusul/embedded-debugger-mcp) `embedded-debugger-mcp` | MCP server | Lets an agent stop a chip, read its memory, set breakpoints, flash it, read its log and explain a crash | ST-Link, J-Link, OpenOCD, STM32, ESP32-S3, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Espressif's documentation server](https://mcp.espressif.com/) `espressif-docs-mcp` | MCP server | By Espressif: an agent searches the current documents of the ESP32 family and gets the text with its address | ESP-IDF, Arduino-ESP32, any MCP client | Free | proprietary | Claimed | 2026-12-24 | — |
| [jlink-mcp](https://github.com/Klievan/jlink-mcp) | MCP server | Lets an agent work a debug probe: flash, stop and step a chip, read registers by name, and explain a crash in one call | J-Link, OpenOCD, Black Magic Probe, Claude Code, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Nordic MCP](https://docs.nordicsemi.com/r/bundle/nordic-mcp/page/index.html) `nordic-mcp` | MCP server | By Nordic: gives an agent the documents of its nRF chips, and steps to set up, build, flash and test a project | nRF Connect SDK, Zephyr, VS Code, Claude Code, Cursor | Price not stated | proprietary | Claimed | 2026-12-24 | — |
| [PIO Agent (PlatformIO MCP)](https://github.com/jl-codes/platformio-mcp) `platformio-mcp` | MCP server | Lets an agent set up, build, flash and watch a PlatformIO project, explain a failed build and check the pins | PlatformIO, ESP32, Arduino, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [Saleae's Logic 2 MCP server](https://docs.saleae.com/mcp/guides/getting-started) `saleae-mcp` | MCP server | By Saleae, inside its program Logic 2: an agent starts a recording, decodes I2C, SPI or UART, and saves the data | Saleae Logic 8, Pro 8 and Pro 16, Claude Code, Codex, any MCP client | Free | proprietary | Claimed | 2026-12-24 | — |
| [serial-mcp](https://github.com/qarnet/serial-mcp) | MCP server | Gives an agent a serial port: it keeps what a board sends, waits for a text, answers, and catches the board's start | USB serial adapters, Arduino, STM32, ESP32, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [sigrok MCP Server](https://github.com/KenosInc/sigrok-mcp-server) `sigrok-mcp-server` | MCP server | Lets an agent record with a cheap logic analyser and decode I2C, SPI, UART, CAN and over 100 other protocols | sigrok, logic analysers, Docker, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [stm32-mcp](https://github.com/shieldyguy/stm32-mcp) | MCP server | Lets an agent build an STM32CubeIDE project, flash it, talk to the board over serial and read its memory | STM32CubeIDE, ST-Link, OpenOCD, Claude Code | Free | MIT | Claimed | 2026-12-24 | — |
| [The server inside ESP-IDF](https://github.com/espressif/esp-idf) `esp-idf-mcp` | MCP server | By Espressif: an agent sets the chip, builds the project, flashes it to the board and looks up the serial ports | ESP-IDF 6, ESP32 family, Claude Code, Cursor | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Wokwi's MCP server](https://github.com/wokwi/wokwi-cli) `wokwi-mcp` | MCP server | By Wokwi: an agent starts your firmware on a simulated board, reads its serial output, and presses the buttons | Wokwi, ESP32, Arduino, Raspberry Pi Pico, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |

## ROS 2

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Bagel](https://github.com/Extelligence-ai/bagel) `bagel` | MCP server | Answers questions about a robot's recordings, such as ROS bags and flight logs, and shows the SQL behind each answer | ROS 2 bags, ROS 1 bags, PX4 logs, Claude Code, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Nav2 MCP Server](https://github.com/ajtudela/nav2_mcp_server) `nav2-mcp-server` | MCP server | Lets an agent send a Nav2 robot to a place, through waypoints or to its dock, watch the way and cancel it | Nav2, ROS 2, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Robium](https://github.com/robium-ai/robium) `robium` | Skill set | Skills and ready example robots: an agent starts from one that works in simulation and changes it to your wish | ROS 2, Gazebo, MuJoCo, LeRobot, Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [ROS 2 Engineering Skills](https://github.com/dbwls99706/ros2-engineering-skills) `ros2-engineering-skills` | Skill set | Teaches an agent to look at the running system before it changes ROS 2 code, and finds launch and package mistakes | ROS 2, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [ROS-MCP-Server](https://github.com/robotmcp/ros-mcp-server) `ros-mcp-server` | MCP server | Lets an agent see and use the topics, services, actions and settings of a robot through rosbridge, ROS 1 included | ROS 2, ROS 1, rosbridge, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [ROS2 MCP](https://github.com/wise-vision/ros2_mcp) `ros2-mcp` | MCP server | Lets an agent read, publish and call on a ROS 2 robot without rosbridge, and see maps and point clouds as pictures | ROS 2 Jazzy, ROS 2 Humble, Docker, any MCP client | Free | MPL-2.0 | Claimed | 2026-12-24 | — |
| [ros2-agent-kit](https://github.com/fujitatomoya/ros2-agent-kit) | Skill set | Skills and checks by a ROS 2 maintainer: build packages, repair builds, and send changes that keep the project's rules | ROS 2, Claude Code, Codex, Gemini CLI | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## Simulation

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Adam](https://adam.new/) `adam` | AI app | An agent that makes and changes parts and drawings in the CAD program you have; also an MCP server for your own agent | Fusion, Onshape, SolidWorks, Inventor, KiCad, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |
| [benchtop-mcp](https://github.com/4kwang17/benchtop-mcp) | MCP server | Gives an agent a simulated desk arm for picking, stacking and sorting, and scores the work by playing it again | MuJoCo, Claude Code, Cursor, Node.js | Free | MIT | Claimed | 2026-12-24 | — |
| [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) `claude-3d-builds` | AI app | Claude makes a 3D object from words, a photo or a sketch; you push it in a physics scene, and get print files and steps | Claude | Paid | proprietary | Claimed | 2026-12-24 | — |
| [DimOS](https://github.com/dimensionalOS/dimos) `dimos` | AI app | A robot system for agents: maps, navigation, grasping and memory as tools, for dogs, humanoids, arms and drones | Unitree Go2 and G1, xArm, AgileX Piper, MuJoCo, any MCP client | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [Isaac Lab's agent skills](https://github.com/isaac-sim/IsaacLab) `isaac-lab-skills` | Skill set | The project's own steps for an agent: install Isaac Lab, make a task, train a robot in it, and find why training fails | Isaac Lab, Claude Code, Codex | Free | BSD-3-Clause | Claimed | 2026-12-24 | — |
| [Isaac Sim's agent skills](https://github.com/isaac-sim/IsaacSim) `isaac-sim-skills` | Skill set | NVIDIA's own steps for an agent: import a robot, set up its joints and sensors, connect ROS 2, and find faults | Isaac Sim 6, Claude Code, Codex, Cursor | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [isaac-sim-mcp](https://github.com/omni-mcp/isaac-sim-mcp) | MCP server | Lets an agent build a scene in the open Isaac Sim, place robots and things in it, and run its own Python there | Isaac Sim, Cursor, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [MuJoCo MCP](https://github.com/agent-next/mujoco-agent) `mujoco-agent` | MCP server | Lets an agent load a robot in MuJoCo, set its joints, step the simulation and read the result, with a viewer | MuJoCo, Claude Desktop, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [NVIDIA's agent skills](https://github.com/NVIDIA/skills) `nvidia-skills` | Skill set | A large collection by NVIDIA. For robots: set up and tune a Jetson, train and deploy policies, and make training data | Jetson, Isaac, Claude Code, Codex, Cursor | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [NVIDIA's Isaac Sim MCP server](https://github.com/NVIDIA-Omniverse/kit-usd-agents) `isaac-sim-docs-mcp` | MCP server | Finds the right extension, setting or code example of Isaac Sim for an agent; it does not drive the simulator | Isaac Sim, any MCP client | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [OpenAI's community plugins](https://github.com/openai/community-plugins) `openai-community-plugins` | Plugin | Plugins for Codex, among them Physical Engineering: parts in Python, fit checks, KiCad boards, and which results a change affects | Codex, KiCad, Autodesk Fusion, Siemens NX | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) `openpe` | AI app | A desktop program for power electronics where you and an agent edit the schematic and the board, and simulate the circuit | KiCad 10 files, Codex, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Robium](https://github.com/robium-ai/robium) `robium` | Skill set | Skills and ready example robots: an agent starts from one that works in simulation and changes it to your wish | ROS 2, Gazebo, MuJoCo, LeRobot, Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [ROS-MCP-Server](https://github.com/robotmcp/ros-mcp-server) `ros-mcp-server` | MCP server | Lets an agent see and use the topics, services, actions and settings of a robot through rosbridge, ROS 1 included | ROS 2, ROS 1, rosbridge, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [SolidWorks AI companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions) `solidworks-ai-companions` | AI app | AURA answers questions; LEO builds assemblies, adds features to STEP files, starts simulations and repairs errors | SolidWorks | Paid | proprietary | Claimed | 2026-12-24 | — |
| [Wokwi's MCP server](https://github.com/wokwi/wokwi-cli) `wokwi-mcp` | MCP server | By Wokwi: an agent starts your firmware on a simulated board, reads its serial output, and presses the buttons | Wokwi, ESP32, Arduino, Raspberry Pi Pico, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |

## Driving real robots

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [DimOS](https://github.com/dimensionalOS/dimos) `dimos` | AI app | A robot system for agents: maps, navigation, grasping and memory as tools, for dogs, humanoids, arms and drones | Unitree Go2 and G1, xArm, AgileX Piper, MuJoCo, any MCP client | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [MAVLinkMCP](https://github.com/ion-g-ion/MAVLinkMCP) `mavlinkmcp` | MCP server | Lets an agent arm, fly and land a drone over MAVLink, and check a flight plan before it is sent | PX4, MAVSDK, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Nav2 MCP Server](https://github.com/ajtudela/nav2_mcp_server) `nav2-mcp-server` | MCP server | Lets an agent send a Nav2 robot to a place, through waypoints or to its dock, watch the way and cancel it | Nav2, ROS 2, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Reachy Mini MCP](https://github.com/jackccrawford/reachy-mini-mcp) `reachy-mini-mcp` | MCP server | Seven tools with which an agent speaks, listens, looks and shows feelings through the desk robot Reachy Mini | Reachy Mini, MuJoCo, Deepgram, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [ROS-MCP-Server](https://github.com/robotmcp/ros-mcp-server) `ros-mcp-server` | MCP server | Lets an agent see and use the topics, services, actions and settings of a robot through rosbridge, ROS 1 included | ROS 2, ROS 1, rosbridge, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [ROS2 MCP](https://github.com/wise-vision/ros2_mcp) `ros2-mcp` | MCP server | Lets an agent read, publish and call on a ROS 2 robot without rosbridge, and see maps and point clouds as pictures | ROS 2 Jazzy, ROS 2 Humble, Docker, any MCP client | Free | MPL-2.0 | Claimed | 2026-12-24 | — |
| [stackchan-mcp](https://github.com/kisaragi-mochi/stackchan-mcp) | MCP server | Lets an agent turn the head of the desk robot StackChan, look through its camera, feel a touch and change its face | M5Stack StackChan, Claude Code, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [Unitree Go2 MCP Server](https://github.com/lpigeon/unitree-go2-mcp-server) `unitree-go2-mcp-server` | MCP server | Turns your words into ROS 2 commands for the robot dog Unitree Go2, such as walk, turn and stretch | Unitree Go2, ROS 2 Humble, ROS 2 Foxy, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## Robot learning

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) `robotics-antigravity-plugin` | Plugin | Five plugins to build MuJoCo scenes, train and test controllers, start a real arm such as the SO-101, and design printed parts | Antigravity, MuJoCo, SO-101 | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Isaac Lab's agent skills](https://github.com/isaac-sim/IsaacLab) `isaac-lab-skills` | Skill set | The project's own steps for an agent: install Isaac Lab, make a task, train a robot in it, and find why training fails | Isaac Lab, Claude Code, Codex | Free | BSD-3-Clause | Claimed | 2026-12-24 | — |
| [lerobot-mcp](https://github.com/noah-wardlow/lerobot-mcp) | MCP server | Lets an agent find and inspect LeRobot datasets and policies, and run LeRobot's commands, first as a dry run | LeRobot, Claude Code, Codex, any MCP client | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [NVIDIA's agent skills](https://github.com/NVIDIA/skills) `nvidia-skills` | Skill set | A large collection by NVIDIA. For robots: set up and tune a Jetson, train and deploy policies, and make training data | Jetson, Isaac, Claude Code, Codex, Cursor | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Robium](https://github.com/robium-ai/robium) `robium` | Skill set | Skills and ready example robots: an agent starts from one that works in simulation and changes it to your wish | ROS 2, Gazebo, MuJoCo, LeRobot, Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Robotics Agent Skills](https://github.com/arpitg1304/robotics-agent-skills) `robotics-agent-skills` | Skill set | 28 skills for robot code: ROS 1 and 2, sensors, start-up, tests, learning; a harness finds faults of a program in simulation | ROS 2, MuJoCo, LeRobot, Claude Code, Codex | Free | Apache-2.0 | Claimed | 2026-12-24 | — |

## 3D printing

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [text-to-cad](https://github.com/earthtojake/text-to-cad) | AI app | Lets an agent write parts as Python, and draws them, checks if they can be made and hold a load; boards and robot models too | build123d, KiCad, Claude Code, Codex | Free | MIT | [Checked](../../../skills/cad-drawings-and-checks/SKILL.md) | 2026-12-24 | 0.11.16 |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) `awesome-copilot` | Skill set | A large collection of add-ons for coding agents. For robots: a skill for FreeCAD scripts and one for parts to print | GitHub Copilot, FreeCAD | Free | MIT | Claimed | 2026-12-24 | — |
| [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) `claude-3d-builds` | AI app | Claude makes a 3D object from words, a photo or a sketch; you push it in a physics scene, and get print files and steps | Claude | Paid | proprietary | Claimed | 2026-12-24 | — |
| [Harness](https://github.com/autonomous-ai/openharness) `openharness` | AI app | Runs many coding agents side by side; its store adds instructions and viewers for FreeCAD, KiCad, MuJoCo and a slicer | Claude Code, Codex, FreeCAD, KiCad, MuJoCo | Free | MIT | Claimed | 2026-12-24 | — |
| [Kiln](https://github.com/codeofaxel/Kiln) `kiln` | MCP server | An agent designs a part in OpenSCAD, checks if it can be printed, and prints it on your printer when you agree | OpenSCAD, Bambu Lab, Prusa, Klipper, OctoPrint, any MCP client | Free with paid parts | AGPL-3.0 | Claimed | 2026-12-24 | — |
| [MCP 3D Printer Server](https://github.com/DMontgomery40/mcp-3D-printer-server) `mcp-3d-printer-server` | MCP server | Lets an agent slice a model, send it to your printer, start, watch and stop the print, and change an STL file | OctoPrint, Klipper, Bambu Lab, Prusa, Duet, Creality | Free | GPL-2.0 | Claimed | 2026-12-24 | — |
| [Meshy](https://www.meshy.ai/) `meshy` | AI app | Turns a picture or words into a mesh for a figure or a cover, not for parts that must fit; agents can use it by MCP | Claude Code, Cursor, Blender, slicers, any MCP client | Free with paid parts | proprietary | Claimed | 2026-12-24 | — |

## Test instruments

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Keysight MCP Server](https://helpfiles.keysight.com/kmsic/English/keysight_mcp_for_instrument_control/Content/overview.html) `keysight-mcp` | MCP server | By Keysight: an agent sets up its oscilloscopes, supplies and meters and measures; you approve every command first | Keysight instruments, Claude Code, Claude Desktop, GitHub Copilot | Price not stated | proprietary | Claimed | 2026-12-24 | — |
| [rigol-mcp](https://github.com/erebusnz/rigol-mcp) | MCP server | Lets an agent set up a Rigol oscilloscope, measure, look at its screen and save a recorded signal for later | Rigol oscilloscopes, Claude, Codex, Cursor | Free | MIT | Claimed | 2026-12-24 | — |
| [Saleae's Logic 2 MCP server](https://docs.saleae.com/mcp/guides/getting-started) `saleae-mcp` | MCP server | By Saleae, inside its program Logic 2: an agent starts a recording, decodes I2C, SPI or UART, and saves the data | Saleae Logic 8, Pro 8 and Pro 16, Claude Code, Codex, any MCP client | Free | proprietary | Claimed | 2026-12-24 | — |
| [siglent-sds-mcp](https://github.com/MagnusJohansson/siglent-sds-mcp) | MCP server | Lets an agent set up a Siglent oscilloscope over the network, measure, read the signal and take its screen | Siglent SDS1000X-E, Claude Code, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |
| [sigrok MCP Server](https://github.com/KenosInc/sigrok-mcp-server) `sigrok-mcp-server` | MCP server | Lets an agent record with a cheap logic analyser and decode I2C, SPI, UART, CAN and over 100 other protocols | sigrok, logic analysers, Docker, any MCP client | Free | MIT | Claimed | 2026-12-24 | — |

## Parts and datasheets

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [Copperpour](https://github.com/Copperpour/Copperpour) `copperpour` | MCP server | Lets an agent draw schematics, place and route the open board, run ERC and DRC, find JLCPCB parts and write factory files | KiCad 10, any MCP client | Free | AGPL-3.0 | [Checked](../../../skills/pcb-kicad-mcp/SKILL.md) | 2026-12-24 | 0.21.1 |
| [kicad-happy](https://github.com/aklofas/kicad-happy) | Skill set | Reviews a KiCad design before the order: supply voltages, filters, EMC risks; also finds parts, prices and datasheets | KiCad, Claude Code, Codex, GitHub Copilot | Free | MIT | [Checked](../../../skills/pcb-design-review/SKILL.md) | 2026-12-24 | 3.0.2 |
| [SheetsData](https://github.com/octoco-ltd/sheetsdata-mcp) `sheetsdata-mcp` | MCP server | Finds parts at JLCPCB, Mouser and DigiKey and reads their datasheets for an agent: pins, limits, and the row it used | Claude Code, Cursor, Gemini CLI, any MCP client | Free with paid parts | MIT | Claimed | 2026-12-24 | — |

## Pictures and films

| Tool | What it is | What it does | Works with | Price | Licence | Proof | Last check | Tested here |
|---|---|---|---|---|---|---|---|---|
| [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | Skill set | Fifteen commands, each for one style of short upright film, among them a device that comes apart with every part labelled | Claude Code, macOS, Linux | Free | MIT | Claimed | 2026-12-24 | — |
| [claude-video-vision](https://github.com/jordanrendric/claude-video-vision) | MCP server | Lets Claude watch a video: it picks the frames for your question and gets the speech as text, on your computer or in the cloud | Claude Code | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) `cli-anything` | Skill set | Gives desktop programs a command line that an agent can use, with a ready skill for each: FreeCAD, Blender, draw.io, 3MF files | FreeCAD, Blender, draw.io, Claude Code | Free | Apache-2.0 | Claimed | 2026-12-24 | — |
| [earshot](https://github.com/Leonxlnx/earshot) | AI app | Makes sound effects for films from an agent's words, and listens to a sound file and describes what is in it | Claude Code, any MCP client, Python | Free | MIT | Claimed | 2026-12-24 | — |
| [explainroo](https://github.com/vincentsch/explainroo) | AI app | Turns a script by the agent into a narrated explainer film with drawings; voice, timing and pictures are made on your computer | Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [huashu-motion](https://github.com/alchaincyf/huashu-motion) | AI app | The agent makes a product film with music from your words, and you click on a frame and write what to change | Claude Code, Codex, macOS | Free | MIT | Claimed | 2026-12-24 | — |
| [HyperFrames](https://github.com/heygen-com/hyperframes) `hyperframes` | AI app | Renders a web page with moving text, pictures or 3D models to an MP4, frame by frame; the agent writes the page | Claude Code, Codex, Cursor, Three.js | Free with paid parts | Apache-2.0 | Claimed | 2026-12-24 | — |
| [Make Blender Education Video](https://github.com/sunxiayi/make-blender-education-video-skill) `make-blender-education-video-skill` | Skill set | Leads an agent through a film in Blender about how a machine works: facts with sources, one approved frame, then the film | Blender, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [MakeMyClip Editor](https://github.com/MakeMyClip/editor) `makemyclip-editor` | AI app | Cleans up a recording on your computer: cuts pauses and repeated takes, adds captions, and hands over to a video editor | Claude Code, any MCP client, DaVinci Resolve | Free | MIT | Claimed | 2026-12-24 | — |
| [manim-skill](https://github.com/awesome-skills/manim-skill) | Skill set | Teaches an agent to animate formulas, graphs, processes and turning 3D axes with Manim, and to look at drafts first | Manim, Claude Code, Codex | Free | MIT | Claimed | 2026-12-24 | — |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) `mcp-for-blender` | MCP server | Lets an agent build and light a scene in the open Blender, fetch models and materials, and look at the result | Blender, Claude, Codex, Cursor, VS Code | Free with paid parts | GPL-3.0 | Claimed | 2026-12-24 | — |
| [Screenplay](https://github.com/gmpetrov/agent-screenplay) `agent-screenplay` | AI app | Films a website or a desktop program from a short list of steps, and adds zooms, pointers, captions and a voice | Claude Code, Codex, Cursor | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [video-director](https://github.com/win4r/video-director) | Skill set | Teaches an agent to plan a short film in numbers and write it as code; two scripts check the plan and the finished film | Claude Code | Free | MIT | Claimed | 2026-12-24 | — |
| [video-use](https://github.com/browser-use/video-use) | Skill set | Cuts your own footage by its words: takes out pauses and slips, adds subtitles and evens the colours, then checks each cut | Claude Code, Codex, ElevenLabs | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
| [Watch (claude-video)](https://github.com/bradautomates/claude-video) `claude-video` | Skill set | Lets an agent look at a video, from a link or a file: single frames with their time, and what is said as text | Claude Code, Codex | Free with paid parts | MIT | Claimed | 2026-12-24 | — |
<!-- index:end -->
