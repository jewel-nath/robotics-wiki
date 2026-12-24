---
type: ai-tests
name: "Make a circuit board with AI: the tests"
summary: What circuit boards made with AI have really shown by December 2026 - nine reports, from a measured audio board to layouts that only passed the rule checks, with the help a person gave - and the scores of AI agents in seven benchmarks.
tags: [ai-agents, kicad, benchmark]
keywords: [pcb, audio-board, noise, amplifier, eda-bench, pcbinnobench, pcb-gym, hwe-bench, pcbgpt, eebench, quilter]
job: circuit-board
evidence: researched
last_verified: 2026-12-23
---

# Make a circuit board with AI: the tests

One board was measured, three were made and work, and the others passed only the software's checks. **No report was found of a robot
controller that AI designed and somebody measured.** The words in bold are explained [here](../README.md#how-to-read-a-page).

## Boards made with AI

| Board | AI and tools | Result | What a person did |
|---|---|---|---|
| USB audio interface: 4 layers, 100 × 100 mm, 377 parts [5] | Claude Fable 5.2, scripts in KiCad | **Measured.** Works with no change to the circuit; input noise −116.7 ± 0.3 dBu, simulated −116.7 to −115.3. One supply reads 0.08 V outside its limits. About 20 hours of AI time, worth about $500 at list prices | wrote the brief and the rules, gave 18 short inputs, soldered 19 parts, measured |
| E-ink gadget: Raspberry Pi Pico type, four buttons [12] | Claude Fable 5, a KiCad MCP server | **Made.** Works, after wrong parts and much going back and forth. $450 for the AI, €130 for five assembled boards | asked again until it was right |
| Stereo amplifier: 2 layers, 44 × 34 mm, 40 parts [7] | GPT-6 Astra, EasyEDA Pro and KiCad | **Made.** Played music at 9 and 12 V. Power, heat and distortion not measured | gave the speaker's impedance; the silkscreen needed work |
| Linux computer: 8 layers [15] | Quilter, for the layout only | **Made** (maker). Started Linux on its first version; 38.5 hours of human work against 428 quoted | schematic, rules, floor plan, clean-up |
| Component tester: 47 parts [8] | Claude Opus 5.5, EasyEDA Pro | **Checked.** Reading it back found six missing ground connections before the DRC was clean | approved eight part changes; nobody had looked at the layout yet |
| Nearly the same tester: 46 parts [9] | Claude Opus 5.5, Altium | **Checked,** after the design rules were changed | placed every part by hand |
| Wi-Fi module: 16 × 24 mm [11] | Claude Fable 5.2, KiCad | **Checked.** 216 DRC entries, each one reviewed | refused the first placement, corrected three connections |
| 5 A converter: 63 × 33 mm [10] | Claude Code, KiCad | **Checked.** Two nets joined by overlapping labels; ERC gave only a warning | compared the netlist pin by pin |
| Five small boards [13] | easyeda-agent, EasyEDA Pro | **Checked.** Four with a clean DRC; 29 to 39 minutes for three of them | helped up to three times a board |

## Benchmarks

Only the abstracts were read.

| Test | Task | Best result |
|---|---|---|
| EDA Bench [3] | 35 open boards, motor drivers among them, rebuilt in KiCad and judged by what the circuit does in simulation | 4.58 %. 21 of the 35 projects were built, and most of their function checks failed |
| PCBInnoBench [1] | 372 expert tasks that change real KiCad projects | 22.0 % with an expert's steps given, 7.3 % without |
| PCB Gym [2] | placement and routing, 2 to 12 layers | 32.1 % fully routed with a clean DRC; power was often routed like a signal |
| HWE-Bench [4] | 300 schematics from requirements | 8.15 % (models of March 2026) |
| pcbGPT [16] | 20 schematics for small embedded boards, with a parts search and checks built in | 90 % at the first try, 72 % on the hard ones |
| PCBSchemaGen [17] | schematics around real chips, with a strict checker in the loop | 81.3 % of one set, by an open 31B model |

EEBench, from the makers of atopile, gives much higher scores, such as
[69.3 % for GPT-6 Astra](https://hackaday.com/2026/09/05/can-ai-now-design-pcbs-that-just-work/). It is run by a company that sells a
tool for such agents, so read it with care.

## What they agree on

1. **A clean rule check is not a working board.** DRC and ERC ask if the drawing is legal, not if the circuit works [3].
2. **Do not trust "success". Read the saved design back.** That is how the six missing connections were found [8].
3. **Placement is the weakest step.** It was refused in one test [11] and redone by hand in another [9]. Quilter put two antenna
   connectors so close that a cable could not be fitted [14].
4. **Steps and checkers count as much as the model.** Written steps tripled one score [1], and a strict checker took an open 31B model
   past 80 % [17].
5. **What nobody checks stays bad.** The audio board measures well, and its author agrees that its schematics cannot be read [6].

## Sources

1. [PCBInnoBench (NeurIPS 2026), abstract](https://neurips.cc/virtual/2026/poster/139034), accessed 2026-12-23
2. [PCB Gym (NeurIPS 2026 workshop), abstract](https://neurips.cc/virtual/2026/161602), accessed 2026-12-23
3. [EDA Bench (ICML 2026), abstract](https://icml.cc/virtual/2026/77908), accessed 2026-12-23
4. [HWE-Bench, abstract](https://arxiv.org/abs/2603.18102), accessed 2026-12-23
5. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), with [open files](https://github.com/atuzlak/bass-interface), accessed 2026-12-23
6. [KiCad forum: the same board, with readers' criticism](https://forum.kicad.info/t/4-layer-usb-bass-audio-interface-designed-by-ai-agents-through-kicads-python-api-and-kicad-cli-built-and-measured/72820), accessed 2026-12-23
7. [JLCPCB: did an AI-designed amplifier work?](https://jlcpcb.com/blog/gpt-6-astra-ai-designed-pcb-test), 2026-12-12, accessed 2026-12-23. JLCPCB makes and sells boards
8. [JLCPCB: Claude Code in EasyEDA Pro](https://jlcpcb.com/blog/claude-code-pcb-design), 2026-11-10, accessed 2026-12-23
9. [JLCPCB: Claude Code in Altium through eda-agent](https://jlcpcb.com/blog/altium-mcp-with-claude-code-pcb-design), accessed 2026-12-23
10. [JLCPCB: Claude Code in KiCad through kicad-mcp-pro](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), 2026-12-18, accessed 2026-12-23
11. [JLCPCB: Claude Fable 5.2 in KiCad 10](https://jlcpcb.com/blog/ai-pcb-design-with-claude-fable-5-2), accessed 2026-12-23
12. [Wccftech: a board made entirely by Claude Fable 5](https://wccftech.com/claude-fable-5-ai-custom-pcb-design-demonstration/), reporting a Reddit user's project, accessed 2026-12-23
13. [easyeda-agent: five boards from one paragraph each](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/showcase-boards.md), in Chinese, accessed 2026-12-23
14. [Elektor: when Quilter gets component placement wrong](https://www.elektormagazine.com/news/ai-pcb-layout-quilter), 2026-11-03, accessed 2026-12-23
15. [Quilter: Project Speedrun](https://www.quilter.ai/project-speedrun), the maker's own report, accessed 2026-12-23
16. [pcbGPT, abstract](https://arxiv.org/abs/2606.01188), accessed 2026-12-23
17. [PCBSchemaGen, abstract](https://arxiv.org/abs/2602.00510), accessed 2026-12-23
