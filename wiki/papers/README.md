# Papers

Ideas from research that a robot builder can borrow: each paper as one sentence, with when to use it, what to watch out for, and whether its code and drawings may be used.

<!-- index:start -->
## Begin with these

The one to read first in each topic.

| Paper | Its idea | Use it when | Topic |
|---|---|---|---|
| [UMI](data-collection.md#umi), 2024 | Let people record the task with a gripper in the hand and a camera on it, then put the same camera and fingers on the robot | you need demonstrations from many places and have one robot, or none | [Collecting Data](data-collection.md) |

## Topics

| Topic | Its papers answer | Papers |
|---|---|---|
| Mechanics | How do joints, gears and frames get strong, light and cheap? | none yet |
| Hands | How is a hand or gripper built that lasts? | none yet |
| Touch | How does a robot feel? | none yet |
| [Collecting Data](data-collection.md) | How is a robot taught, with or without a robot? | [UMI](data-collection.md#umi), [GELLO](data-collection.md#gello), [Data Scaling Laws](data-collection.md#data-scaling-laws) |
| Policies | How does a robot go from picture and words to motion? | none yet |
| World Models | How does a robot foresee what happens next? | none yet |
| Walking | How do legs, balance and the whole body work together? | none yet |
| Sim-to-Real | How does what was learned in simulation work on the robot? | none yet |
| Manipulation | Where to grasp, and how to move there? | none yet |
| Navigation | How does it map, drive and fly? | none yet |
| Language | How does a language model plan, or write a robot's program? | none yet |
| Safety | What keeps a robot, or an AI that drives one, from doing harm? | none yet |
| People | Which movements and faces do people understand and like? | none yet |
<!-- index:end -->

## How this list is kept

- **One paper, one row,** in the file of its topic, such as [data-collection.yaml](data-collection.yaml): the fields are in
  [docs/frontmatter.md](../../docs/frontmatter.md#papers). At most twelve in a topic: a better one takes the place of the weakest.
- **One topic, one short page:** [templates/paper-topic.md](../../templates/paper-topic.md). It says what to try first and where the papers disagree.
- **The robot's or model's page names the paper too:** `tools/build_index.py` writes it there from the row's `pages`.
- **A result is the claim of its authors.** Nobody here repeated it unless the page says so.
- What waits for a row, and what stays out and why, is in [sources/candidates/papers.yaml](../../sources/candidates/papers.yaml).
