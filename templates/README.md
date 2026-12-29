# Where things go

For everything that somebody adds to the wiki: its place, and its template or its fields. Copy a template, name it after the page, fill in what
you know and leave the rest empty. The fields are explained in [docs/frontmatter.md](../docs/frontmatter.md). HTML comments in a template are guidance:
delete them as you fill each section.

| You have | Put it in | Template or fields |
|---|---|---|
| Facts about a robot | `wiki/robots/<slug>.md` | [robot.md](robot.md) |
| A model of a component: figures, price | a row in `wiki/components/<folder>/models.yaml` | [Models](../docs/frontmatter.md#models) |
| The CAD file of a component, its holes and heights | `cad` and `mount` in its row | [The CAD file](../docs/frontmatter.md#the-cad-file-and-the-holes-of-a-component) |
| More to say about it: traps, wiring, how it compares | a page `wiki/components/<folder>/<maker>-<family>.md`, which its rows name | [part.md](part.md) |
| A tool that stays on the bench | a row in `wiki/lab-tools/<folder>/models.yaml` with its level, and a page only where a reader must choose or can get hurt | [Lab tools](../docs/frontmatter.md#lab-tools), [lab-tool.md](lab-tool.md) |
| What one job on the bench needs | an entry in `wiki/lab-tools/sets.yaml` | [Sets](../docs/frontmatter.md#sets) |
| A model of a robot for a simulator | a line under `models` in the header of the robot's page | [Models for a simulator](../docs/frontmatter.md#models-for-a-simulator) |
| A fault with its causes, the check for each and the fix | a row in `wiki/guides/faults.yaml` | [Faults](../docs/frontmatter.md#faults) |
| A picture of a robot, component, lab tool or program | `pictures/<folder>/<its page or row>.webp` and its entry in `pictures/credits.yaml` | [Pictures](../docs/frontmatter.md#pictures) |
| A company that makes components or lab tools | an entry in `sources/makers.yaml`, before a row names it | [Makers](../docs/frontmatter.md#makers) |
| A tool, library, framework, policy, model or dataset | `wiki/software/<group>/` or `wiki/robot-learning/<folder>/` | [tool.md](tool.md) |
| A course, book, video series, tutorial or competition | a row in `wiki/education/courses.yaml` | [Courses](../docs/frontmatter.md#courses) |
| A stage of the path to learn robotics | `wiki/education/<stage>.md` | [stage.md](stage.md) |
| A paper whose idea a builder can use | a row in `wiki/papers/<topic>.yaml`. The script writes it into the pages that it names | [Papers](../docs/frontmatter.md#papers) |
| What the papers of a topic say together | `wiki/papers/<topic>.md` | [paper-topic.md](paper-topic.md) |
| How something works | `wiki/concepts/<slug>.md`, with its formula as a script in `tools/calc/` where there is something to compute | [concept.md](concept.md) |
| Options compared, with a recommendation | `wiki/guides/<slug>.md` | [guide.md](guide.md) |
| Parts that work together, which a guide lists with their sum | an entry in `wiki/guides/parts-lists.yaml` | [Parts lists](../docs/frontmatter.md#parts-lists), [guide.md](guide.md) |
| What a stage from the idea to the robot asks, or a part of the example robot | `playbooks/<stage>.md`, `playbooks/example-parts.yaml` | [Playbooks](../docs/frontmatter.md#type-playbook), [playbook.md](playbook.md) |
| How to do a design job with AI: the ways compared, the steps, the tests | `wiki/build-with-ai/<job>/`: `README.md`, `steps.md`, `tests.md` | [ai-design.md](ai-design.md), [ai-steps.md](ai-steps.md), [ai-tests.md](ai-tests.md) |
| Products, gaps and project ideas in one area | `wiki/applications/<area>.md` | [application.md](application.md) |
| What came out of reading a list or a repository | `sources/<id>.md` and a registry entry | [source.md](source.md) |
| A paper, course, model or framework that earned a row or a page which is not written yet | `sources/candidates/`; delete it there once it is written | [Candidates](../sources/README.md#candidates) |
| Any skill, tool, MCP server or file taken from outside | an entry in `sources/registry.yaml` **first**, then its place. One for an AI agent has a `toolbox` block, which makes its row in the AI toolbox, and a picture in `pictures/programs/` | [Toolbox](../sources/README.md#the-ai-toolbox) |
| How to do a task | `skills/<prefix>-<name>/SKILL.md` | [skill/SKILL.md](skill/SKILL.md) |
| An MCP server's setup | `mcp/<server>.md` and `.mcp.example.json` | [What a guide says](../mcp/README.md) |
| Work for one robot | that project's own repository | [project/](project/) |

The rules for every page, and the two scripts to run after a change, are in [AGENTS.md](../AGENTS.md#change-the-wiki).
