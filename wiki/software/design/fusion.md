---
type: tool
name: Autodesk Fusion (Fusion 360)
summary: A commercial CAD and CAM program with a free plan for hobby projects at home; many hobby robots are drawn in it, but the free plan ends at $1,000 of income a year and 10 editable documents.
tags: [ai-agents, beginner-friendly, non-commercial, 3d-printed]
keywords: [fusion-360, autodesk, cad, cam, cnc, f3d, f3z, step, personal-use, fusion-starter, free-plan, urdf]
kind: tool
area: cad
support: documented
license: proprietary
links: {repo: , docs: "https://help.autodesk.com/view/fusion360/ENU/", site: "https://www.autodesk.com/products/fusion-360/overview"}
version: {tested: , latest: , as_of: }
platforms: [windows, macos]
agent_access: mcp
registry:
evidence: researched
last_verified: 2026-12-25
---

# Autodesk Fusion (Fusion 360)

CAD, drawings, CNC paths and small circuit boards in one program, with your projects in Autodesk's cloud. It was called Fusion 360, and many hobby
robots share their files in its format.

## When to use it

- **You make parts on a CNC machine as well as on a printer,** or you want to change a robot whose files are `.f3d` or `.f3z`.
- **Not on Linux:** there is no version for it [2].
- **Not for a product on the free plan.**

## Price and terms

Read on Autodesk's own pages on 2026-12-25.

| Question | Free plan, "personal use" |
|---|---|
| Who | your own projects at home that are not commercial, with less than $1,000 of revenue a year; not at your job, not in a company, not for paid training [1] |
| How long | one year at a time [1] |
| Documents | any number stored, 10 editable at once [3] |
| Files out | STEP, STL, OBJ, F3D and others; DXF only from a sketch [3] |
| Circuit boards | 2 sheets of schematic, 4 signal layers [2] |
| Left out | stress analysis, CNC with more than 3 axes, tool changes [2] |

Paid Fusion costs $680 a year [1]. **In January 2027 the plans change** [4]: the free one is then called Fusion Starter and keeps what it can do. A new
plan, Standard, costs $680 a year. Today's paying users move to Professional, which is listed at $1,150.

## Setup

Make an Autodesk account and install Fusion for Windows or macOS.

## Files for a robot

STEP for other CAD programs and STL for the printer. For a URDF there are add-ins by volunteers, such as
[fusion360-urdf-ros2](https://github.com/runtimerobotics/fusion360-urdf-ros2) (MIT), which had its last change on 2025-11-11 [5]. Check the result
with [the skill](../../../skills/ros2-robot-description/SKILL.md): the URDF of [LeKiwi](../../robots/lekiwi.md) is a raw export with wrong masses.

## How an agent works with it

**Not tried here.** [Autodesk's own MCP servers](../../build-with-ai/ai-toolbox/README.md#fusion-mcp) are the way. The one on your computer needs no
sign-in, works in the open window, and is switched on under Preferences > General > API [6]. The one that runs Fusion in the cloud needs a Fusion licence
and is a public beta [7]. The pages do not say if the free plan has them.

## Traps

- **The licence follows the income, not the hobby.** Autodesk speaks of revenue: all the money that comes in, not the profit. Above $1,000 a year, or with
  a commercial project, you must stop using the free plan [1].
- **Keep a STEP of every finished part** outside the cloud, so that your robot does not depend on one plan.
- **Others cannot open `.f3d` without Fusion.** Share a STEP beside it.

## Alternatives

[Onshape](onshape.md) runs in the browser, Linux too, but free documents are public. [FreeCAD](freecad.md) has no conditions.
[SolidWorks for Makers](solidworks.md) allows $2,000 a year.

Robots drawn in it: [LeKiwi](../../robots/lekiwi.md), [Sesame](../../robots/sesame.md) and [Stanford Doggo](../../robots/stanford-doggo.md).

## Sources

1. [Autodesk: Fusion for personal use, with its special terms](https://www.autodesk.com/products/fusion-360/personal), accessed 2026-12-25
2. [Autodesk: personal use and paid Fusion side by side](https://www.autodesk.com/products/fusion-360/personal/compare), accessed 2026-12-25
3. [Autodesk support: changes to Fusion for personal use](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html), 2026-10-05, accessed 2026-12-25
4. [Autodesk: the new Fusion plans](https://www.autodesk.com/campaigns/fusion-plans), accessed 2026-12-25
5. [fusion360-urdf-ros2](https://github.com/runtimerobotics/fusion360-urdf-ros2), accessed 2026-12-25
6. [Autodesk: Fusion's MCP servers](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm), accessed 2026-12-25
7. [Autodesk: Fusion Compute MCP](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionComputeMcp/files/ADSKMCP_FusionComputeMcp_autodesk_fusion_compute_mcp_html.html), accessed 2026-12-25
