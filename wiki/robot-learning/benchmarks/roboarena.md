---
type: tool
name: RoboArena
summary: "A test on real robots of others: your policy runs on a server, and people at several universities let it work against another one on their Franka arms, without knowing which is which. For general policies on the DROID setup only. The program is MIT, and its way of testing two policies side by side costs nothing to copy."
tags: [benchmark, vla]
keywords: [roboarena, droid, franka, evaluation, real-robot, ab-test, double-blind, leaderboard, policy-server, pairwise, openpi]
kind: framework
area: learning
support:
license: MIT
links: {repo: "https://github.com/robo-arena/roboarena", docs: , site: "https://robo-arena.github.io/"}
version: {tested: , latest: , as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# RoboArena

Simulated tests say little about a real robot, and a test in one's own lab flatters one's own work. RoboArena gives the test to others: a person sets up any scene, two unknown policies try the same task, and the person says which was better [1]. A ranking comes out of many
such pairs. The paper counts over 600 pairs at seven universities [1]. **Licence:** MIT [2]. **Last commit 2026-04-28** [2].

## When to use it

- **Use the service** when you have a policy for the DROID setup, a [Franka](../../robots/franka-panda.md) with a Robotiq gripper, that should do any task in any room.
- **Use only the idea** for everything else, and that is most of us. On your own robot: let somebody start policy A or B by a coin, do not tell the person who judges, and change the scene
  after each pair, not after each try. How many tries you need is under [Policies](../../papers/policies.md).
- **Shown on:** DROID setups only [1].

## Setup

Your policy stays on your own computer and answers over the network, so the need is that of your policy; the program itself names no computer.

```bash
git clone https://github.com/robo-arena/roboarena && cd roboarena && uv sync && uv pip install -e .
uv run roboarena/policy_server.py       # a policy that does nothing, to test the connection
uv run roboarena/policy_client.py       # in a second terminal
```

- **Write a class like `BasePolicy`,** say in `PolicyServerConfig` which cameras and which kind of motion you use, then run `scripts/test_policy_server.py` [2].
- **Try it in simulation first:** the makers ask for that and link to a DROID simulation, `sim-evals` [2].

## Traps

- **How to hand in a policy is not in the repository;** it leads to the website, which we could not read by script. Ask there before you plan on it.
- **A server that is open to the network** answers anybody. Put it behind a password or a tunnel.

## Alternatives

[SimplerEnv](simpler-env.md) for policies of the Google robot and WidowX, [LIBERO](libero.md) to find faults in the program. AutoEval (MIT, last commit 2026-03-26) lets one robot test policies alone and put its scene back [3].

## Sources

1. [Atreya et al., RoboArena (arXiv 2506.18123)](https://arxiv.org/abs/2506.18123), accessed 2026-12-25
2. [RoboArena repository: README, LICENSE, history](https://github.com/robo-arena/roboarena), accessed 2026-12-25
3. [AutoEval repository: README](https://github.com/zhouzypaul/auto_eval), accessed 2026-12-25
