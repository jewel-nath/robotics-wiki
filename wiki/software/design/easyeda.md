---
type: tool
name: EasyEDA
summary: A free circuit board editor in the browser and on the desktop, tied to the parts shop LCSC and the factory JLCPCB; the shortest way to an assembled board, with a command line for AI agents, but free libraries are public.
tags: [ai-agents, web, beginner-friendly, low-cost]
keywords: [easyeda-pro, jlceda, lceda, lcsc, jlcpcb, pcb, circuit-board, schematic, gerber, assembly, eda, oshwlab]
kind: tool
area: pcb
support: documented
license: proprietary
links: {repo: , docs: "https://prodocs.easyeda.com/en/introduction/introduction/", site: "https://easyeda.com/"}
version: {tested: , latest: 4.1.140, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# EasyEDA

A schematic and board editor whose parts are linked to the stock and the prices of LCSC, and whose boards go to JLCPCB with a few clicks; all three
belong together [1]. Take the **Pro** edition: the older Standard only gets maintenance [1].

## When to use it

- **A first board that comes back with its parts soldered on.** You choose only parts that the factory has.
- **Not for a board that others should build on for years:** [KiCad](kicad.md) is open, and its files can be read without a company.

## Price and terms

- **Free, for commercial use too,** without a limit on projects, says its price page. The free account has 0.5 GB of storage and adverts in the
  editor; a paid one starts at $19.9 a month, paid by the year [2]. The money is made with parts and boards [1].
- **Your own libraries are public on a free account.** Only a paid one can make them private [2].
- **What you post as a project may be copied by everybody:** the terms let others view, copy, edit and save it, and EasyEDA says that it cannot limit how they use
  it. EasyEDA itself gets a lasting right to use what you publish and upload [3].
- **No bulk download by scripts,** and nothing taken that way may train an AI model [3]. An agent that works in your own project is something else.

## Setup

In the browser, or the desktop program for Windows, Linux and macOS [1]. The desktop program has three ways of working: online, half offline with the
online parts, and fully offline with about 10,000 built-in parts. In both offline ways the projects stay on your computer [4]. An
account is needed to start [1].

## Files for a robot

Gerber, parts list and placement file for any factory, and the board or its case as a 3D file for your CAD [1]. It reads KiCad, Altium and EAGLE projects, and writes
for Altium [1]. No export to KiCad stands in its menus.

## How an agent works with it

**Not tried here.** Since version 4.1.70 the desktop program has a command line, and its makers now recommend that way for AI: faster and with fewer
tokens than the bridge into the editor [1][5]. They give out [a skill for it](../../build-with-ai/ai-toolbox/README.md#easyeda-cli-skill). It
does not work with the version in the browser [5]. The older ways and what tests showed: [PCB design with AI](../../build-with-ai/pcb-design/README.md).

## Traps

- **"In stock" is true today.** Check again on the day you order.
- **A part from the public library may be wrong.** Compare its footprint with the datasheet, as for every program.
- **A board that comes in from a file** can get fixed copper shapes in place of areas that refill:
  [what one test found](../../build-with-ai/pcb-design/README.md#kicad-or-easyeda-pro).

## Alternatives

[KiCad](kicad.md), which can order from any factory with the same three files.

Robots with EasyEDA boards: [Coglet](../../robots/coglet.md), [Sesame](../../robots/sesame.md) and [Rosmo](../../robots/rosmo.md).

## Sources

1. [EasyEDA Pro: introduction](https://prodocs.easyeda.com/en/introduction/introduction/), accessed 2026-12-25
2. [EasyEDA: plans and pricing](https://easyeda.com/pricing), accessed 2026-12-25
3. [EasyEDA: terms of service](https://easyeda.com/page/legal), effective 2026-09-21, accessed 2026-12-25
4. [EasyEDA Pro: questions about the desktop client](https://prodocs.easyeda.com/en/faq/client/), accessed 2026-12-25
5. [EasyEDA CLI skill: README](https://github.com/easyeda/easyeda-cli-skill), accessed 2026-12-25
