# Wiki

The knowledge half of Robotics Wiki: **one entity per page**, each with frontmatter from
[docs/frontmatter.md](../docs/frontmatter.md), written from a template in
[templates/](../templates/).

| Section | Holds | Template |
|---|---|---|
| [robots/](robots/) | The Robot Atlas: one research profile per robot | [robot.md](../templates/robot.md) |
| [components/](components/) | What ends up in the robot: actuators, MCUs, drivers, sensors, compute, power, materials | [part.md](../templates/part.md) |
| [lab-tools/](lab-tools/) | What stays on the bench: tools to measure, solder, wire, print and test, each with a cheap and a better pick, and sets for a job | [lab-tool.md](../templates/lab-tool.md) |
| [software/](software/) | The programs and platforms you work in, and the libraries and packages you build on: simulators, ROS 2, Nav2, MoveIt 2, slam_toolbox, OpenCV | [tool.md](../templates/tool.md) |
| [robot-learning/](robot-learning/) | Policies, foundation models, datasets | [tool.md](../templates/tool.md) |
| [education/](education/) | How to learn robotics: nine stages, four ways through them, and the courses | [stage.md](../templates/stage.md) |
| [concepts/](concepts/) | How things work: formula, example and calculator | [concept.md](../templates/concept.md) |
| [papers/](papers/) | Ideas from research worth borrowing, by topic | [paper-topic.md](../templates/paper-topic.md) |
| [guides/](guides/) | Decision guides that compare options and recommend one | [guide.md](../templates/guide.md) |
| [build-with-ai/](build-with-ai/) | How to do each job with an AI agent: every way compared, the steps, the tests | [ai-design.md](../templates/ai-design.md), [ai-steps.md](../templates/ai-steps.md), [ai-tests.md](../templates/ai-tests.md) |
| [applications/](applications/) | Application areas such as agriculture and defense: existing products, gaps and project ideas | [application.md](../templates/application.md) |

## Rules

- **File name = slug**, kebab-case: `so-101.md`, `feetech-sts3215.md`.
- **Every page** has `evidence`, `last_verified` and one numbered list of sources at its end. A number
  without a source does not go in.
- **Our own words.** Summarise facts; link to other people's files instead of copying them.
- **Index sections are generated.** Text between `<!-- index:start -->` and `<!-- index:end -->`
  is rewritten by `uv run tools/build_index.py`; do not edit it by hand.
- What does not earn a page goes in the triage note of its source in [sources/](../sources/), as
  an index row or a Rejected entry.
