---
type: tool
name: Onshape
summary: A commercial CAD program in the browser, used for many open robots, that exports URDF by itself; on the free plan every document is public, anybody may use and sell it, and commercial design is not allowed.
tags: [ai-agents, web, beginner-friendly, non-commercial, robot-models]
keywords: [cad, ptc, browser-cad, featurescript, urdf, step, free-plan, public-documents, assembly, onshape-api]
kind: tool
area: cad
support: documented
license: proprietary
links: {repo: , docs: "https://cad.onshape.com/help/", site: "https://www.onshape.com/"}
version: {tested: , latest: , as_of: }
platforms: [windows, linux, macos]
agent_access: mcp
registry:
evidence: researched
last_verified: 2026-12-25
---

# Onshape

Professional CAD that runs in a browser, on any system. Several people work in one document at the same time, and every version is kept. Many open
robots have their CAD here, because a link is enough to look at it and copy it.

## When to use it

- **An open robot,** in a team, on any computer: what the free plan takes from you, you wanted to give away anyway.
- **You want a robot model for simulation out of the CAD:** see the files below.
- **Not for a private or a paid design on the free plan.** Then pay, or take [FreeCAD](freecad.md).

## Price and terms

| Plan | Price | Terms |
|---|---|---|
| Free | $0 | not commercial; all documents public [1] |
| Standard | $1,500 for each user a year | private documents and commercial use [1] |
| Professional | $2,500 for each user a year | the same, and more functions [1] |

**What "public" means:** for a document that a free user made since August 2018, everybody gets the right to use, change, publish and **sell** the design
[2]. You stay its owner. Who designs something to be sold must take a paid plan, say the terms [2]. The free plan for students is another one, and
its users do not count as "free plan users" there [2].

## Setup

Nothing to install: make an account and open it in the browser.

## Files for a robot

- **STEP, STL and 3MF** for parts [3].
- **URDF straight from an assembly,** with STL, GLTF, GLB or OBJ meshes [3].
- **URDF, SDF or MuJoCo by script,** which can be run again after each change: [onshape-to-robot](onshape-to-robot.md).

## How an agent works with it

**Not tried here.** Onshape has its own [FeatureScript MCP server](../../build-with-ai/ai-toolbox/README.md#onshape-featurescript-mcp), with which an agent
writes features as code. For reading and exporting there is the REST API: on the Free and the Standard plan it allows 2,500 calls a year for each user [4]. An
agent that asks again and again can use them up in a day.

## Traps

- **A free account cannot make a document private,** so do not put a customer's part into it, not even for a test.
- **When the API calls are used up,** every further one is refused with code 402 until the next year [4].
- **Your files are only in the cloud.** Keep a STEP of each release in the robot's repository.

## Alternatives

[Fusion](fusion.md) keeps free designs private, with other limits. [FreeCAD](freecad.md) is free without conditions.

Robots designed in it: [SO-101](../../robots/so-101.md), [Open Duck Mini](../../robots/open-duck-mini.md) and
[Robot Soccer Kit](../../robots/robot-soccer-kit.md).

## Sources

1. [Onshape: plans and prices](https://www.onshape.com/en/pricing), accessed 2026-12-25
2. [Onshape: terms of use](https://www.onshape.com/en/legal/terms-of-use), sections 1(g) and 4(c), accessed 2026-12-25
3. [Onshape help: exporting files](https://cad.onshape.com/help/Content/exporting-files.htm), accessed 2026-12-25
4. [Onshape developer documentation: API limits](https://onshape-public.github.io/docs/auth/limits/), accessed 2026-12-25
