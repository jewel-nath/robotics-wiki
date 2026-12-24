---
type: tool
name: SolidWorks
summary: The commercial CAD program of many companies and university labs, for Windows; the version for makers costs $48 a year, allows up to $2,000 of profit, and its files open only in that version.
tags: [ai-agents, non-commercial, robot-models]
keywords: [cad, solidworks-for-makers, 3dexperience, dassault, sldprt, sldasm, urdf, sw2urdf, sw2robot, step]
kind: tool
area: cad
support: documented
license: proprietary
links: {repo: , docs: "https://help.solidworks.com/", site: "https://www.solidworks.com/"}
version: {tested: , latest: , as_of: }
platforms: [windows]
agent_access: api
registry:
evidence: researched
last_verified: 2026-12-25
---

# SolidWorks

What many companies and labs use, so you meet its `.sldprt` and `.sldasm` files in open robots too. For a robot of your own at home, there is a cheap
version for makers.

## When to use it

- **Your school or company has it,** or you must change a robot that exists only in its files.
- **Otherwise take a program that others can open for free:** [Onshape](onshape.md) or [FreeCAD](freecad.md).

## Price and terms

**SolidWorks for Makers** costs $48 a year or $15 a month, without tax. It is for personal projects; you may sell what you make up to a **profit of $2,000 a year** [1].

**Its files are marked.** Whatever you save with it, `.sldprt` and `.sldasm`, opens only in the version for makers, not in that of a company or a school. STEP and IGES
files open everywhere [1]. The price of the normal version was not found on a page that could be read.

## Setup

The design program needs Windows 10 or 11. A Mac can use only the maker's apps in the browser [1]. It works without the internet for up to 30 days at a time [1].

## Files for a robot

| You need | Take |
|---|---|
| a file for others | STEP |
| a URDF, the known way | [solidworks_urdf_exporter](https://github.com/ros/solidworks_urdf_exporter) (MIT). Its newest installer, 1.6.1, is from 2021 and for SolidWorks 2021 [2] |
| a URDF, the new way | [sw2robot](https://github.com/jsk-ros-pkg/solidworks_urdf_exporter2) (Apache-2.0), begun in 2026: reads the assembly from SolidWorks, then you set the joints in the browser [3] |

Whether these work with the version for makers is not known.

## How an agent works with it

**Not tried here.** The maker's own [AI companions](../../build-with-ai/ai-toolbox/README.md#solidworks-ai-companions) work inside it. No open server for agents was read
for this wiki.

## Traps

- **A maker's file cannot be handed to a company.** Keep a STEP of each part from the first day.
- **The masses in the URDF are those of the assembly.** Give every part its material, and compare the sum with the weighed robot.

## Alternatives

[Fusion](fusion.md), [Onshape](onshape.md), [FreeCAD](freecad.md).

Robots with SolidWorks files: [Koch v1.1](../../robots/koch-v1-1.md) and [OpenAMRobot](../../robots/openamrobot.md).

## Sources

1. [Dassault Systèmes: questions about SolidWorks for Makers](https://www.3ds.com/store/faq/makers), accessed 2026-12-25
2. [solidworks_urdf_exporter: README and releases](https://github.com/ros/solidworks_urdf_exporter), accessed 2026-12-25
3. [sw2robot: its maker's announcement](https://discourse.openrobotics.org/t/sw2robot-a-solidworks-urdf-exporter-with-a-browser-based-editor-free-windows-exe/55616), 2026-06-22, accessed 2026-12-25
