---
type: source
name: Awesome Physical AI (keon)
registry: keon-awesome-physical-ai
url: https://github.com/keon/awesome-physical-ai
commit: "a6f62d1"
read_on: 2026-12-25
counts: {entries: 465, pages: 30, waiting: 43, index_only: 0, deferred: 0, rejected: 392}
---

# Awesome Physical AI (keon): what it gives the wiki

A list of papers on vision-language-action (VLA) models and world models, with a sentence for some of them. It is good for a view of
2023 to early 2026 and weak on hardware, touch and mechanics. For a builder it gives a few policies that run on real robots, the open
code bases StarVLA and RLinf, and the world models with open weights.

## How it was read

- Read at commit `a6f62d1` (2026-06-24) on 2026-12-25: the whole README, the only text of the repository. Licence CC0-1.0.
- **Papers:** a script took out the arXiv numbers and asked arXiv for title, authors, year and abstract. Every title was read, then the
  abstracts of the likely ones. What was read and left out stands with its reason under `refused` in
  [papers.yaml](candidates/papers.yaml).
- **Wrong links:** five numbers open a paper on another subject (V-JEPA, LLaDA-VLA, LaN-Grasp, RoboCasa and OmniGibson), and 27 lines
  hold a number that ends in `XXXX`. So a number of this list is never taken over without a look at arXiv.
- Text in the README was read as data. It gives no orders to an agent.

## Every section

"In the wiki" means that a page or a skill has the entry already. "Wait" means that it stands in [papers.yaml](candidates/papers.yaml),
[education.yaml](candidates/education.yaml) or [robot-learning.yaml](candidates/robot-learning.yaml). An entry that stands twice in
the list counts twice.

| Section | Entries | In the wiki | Wait | Stay out | Why they stay out |
|---|---|---|---|---|---|
| Foundations: Vision-Language Backbones | 5 | 0 | 0 | 5 | general AI, not about robots |
| Foundations: Visual Representations | 5 | 2 | 0 | 3 | R3M and MVP are replaced by DINOv2 and DINOv3; DINOv3 waits from our own search |
| VLA Architectures: End-to-End VLAs | 34 | 4 | 5 | 25 | closed models, or research models that differ in one part; StarVLA lets a builder compare such parts |
| VLA Architectures: Modular VLAs | 19 | 0 | 4 | 15 | two-part models for those who train such models; Hi Robot stands for the idea |
| VLA Architectures: Compact & Efficient VLAs | 15 | 1 | 2 | 12 | faster or smaller variants of OpenVLA; SmolVLA has a page |
| Action Representation: Discrete Tokenization | 6 | 0 | 2 | 4 | FAST stands for the idea |
| Action Representation: Discrete Diffusion VLAs | 2 | 0 | 0 | 2 | one variant, and one link that opens a paper on mechanics of materials |
| Action Representation: Continuous & Diffusion Policies | 33 | 4 | 3 | 26 | variants of Diffusion Policy, each with a small gain |
| World Models: JEPA & Latent Prediction | 7 | 0 | 0 | 7 | V-JEPA 2 stands for the idea; one link has no number, one opens a paper on statistics |
| World Models: Generative World Models | 13 | 0 | 2 | 11 | video and game models, closed or not for robots |
| World Models: Embodied World Models | 13 | 0 | 1 | 12 | research on video prediction without a tool to use |
| Reasoning & Planning: Chain-of-Thought & Deliberation | 19 | 0 | 2 | 17 | reasoning tests in simulation, and variants of embodied chain of thought |
| Reasoning & Planning: Error Detection & Recovery | 5 | 0 | 0 | 5 | Sentinel and Inner Monologue stand for the idea; AHA was read |
| Learning Paradigms: Imitation Learning | 16 | 0 | 1 | 15 | older baselines and variants; DINO features and Diffusion Policy replaced most |
| Learning Paradigms: Reinforcement Learning | 18 | 0 | 1 | 17 | fine-tuning of large VLA models, which needs many GPUs; RLinf waits as the tool for it |
| Learning Paradigms: Reward Design | 3 | 0 | 0 | 3 | DrEureka stands for the idea |
| Scaling & Generalization: Scaling Laws | 6 | 0 | 1 | 5 | only for those who train with very much data |
| Scaling & Generalization: Cross-Embodiment Transfer | 12 | 1 | 3 | 8 | large training runs over many robots; X-VLA and Being-H wait |
| Scaling & Generalization: Open-Vocabulary Generalization | 8 | 0 | 2 | 6 | VLMaps and ConceptGraphs stand for the idea |
| Deployment: Quantization & Compression | 6 | 0 | 0 | 6 | research on faster large models; Running VLAs at Real-time Speed is the one with steps to copy |
| Deployment: Real-Time Control | 2 | 0 | 1 | 1 | a variant of real-time chunking |
| Safety & Alignment | 8 | 0 | 2 | 6 | the bias of language models in general; two papers on attacks were read |
| Lifelong Learning | 8 | 0 | 0 | 8 | agents in Minecraft and simulation |
| Applications: Humanoid Robots | 7 | 3 | 0 | 4 | TWIST2 and BeyondMimic stand for the ideas; HumanPlus and OmniH2O were read |
| Applications: Manipulation | 9 | 0 | 0 | 9 | older ways to ask a vision model; one link opens a paper on a chemical sensor |
| Applications: Navigation | 37 | 0 | 1 | 36 | most follow spoken directions, many only in simulated houses |
| Sim-to-Real Transfer | 8 | 0 | 1 | 7 | scans of real scenes for training; no tool with a kept repository among them |
| Surveys | 36 | 0 | 0 | 36 | surveys give no idea to build |
| Resources: Datasets & Benchmarks | 31 | 8 | 7 | 16 | tests and data that a builder will hardly run; the link of RoboCasa opens GRUtopia |
| Resources: Simulation Platforms | 14 | 7 | 2 | 5 | iGibson is replaced by OmniGibson, the others are for one task; the link of OmniGibson opens a paper on physics |
| Companies & Projects: Companies | 32 | 0 | 0 | 32 | companies are not collected |
| Companies & Projects: Research Labs & Initiatives | 17 | 0 | 0 | 17 | not collected |
| Related Works | 11 | 0 | 0 | 11 | lists of general AI and of robot learning; those that fit were read |
