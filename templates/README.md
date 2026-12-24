# Templates

Copy a template, rename it to the page's slug, fill in what you know and leave the rest empty.
Fields are defined in [docs/frontmatter.md](../docs/frontmatter.md). HTML comments in a template
are guidance; delete them as you fill each section.

| Template | For | Goes to |
|---|---|---|
| [robot.md](robot.md) | A Robot Atlas profile | `wiki/robots/` |
| [part.md](part.md) | A component's page, for models that need more than their row in `models.yaml` | `wiki/components/<folder>/` |
| [lab-tool.md](lab-tool.md) | The page of a tool for the bench, where a reader must choose or can get hurt | `wiki/lab-tools/<folder>/` |
| [tool.md](tool.md) | A tool, library, framework, policy, model or dataset | `wiki/software/<group>/`, `wiki/robot-learning/<folder>/` |
| [stage.md](stage.md) | One stage of the path to learn robotics | `wiki/education/` |
| [concept.md](concept.md) | How something works | `wiki/concepts/` |
| [paper-topic.md](paper-topic.md) | What the papers of one topic say together | `wiki/papers/` |
| [playbook.md](playbook.md) | One stage from the idea to the robot | `playbooks/` |
| [guide.md](guide.md) | A decision guide | `wiki/guides/` |
| [ai-design.md](ai-design.md) | One job done with AI: the short answer, and every way compared | `wiki/build-with-ai/<job>/README.md` |
| [ai-steps.md](ai-steps.md) | The same job, step by step, with the faults to look for | `wiki/build-with-ai/<job>/steps.md` |
| [ai-tests.md](ai-tests.md) | The same job: what was really built, measured or claimed | `wiki/build-with-ai/<job>/tests.md` |
| [application.md](application.md) | An application area: existing products, gaps, project ideas | `wiki/applications/` |
| [source.md](source.md) | The triage note for one research source | `sources/` |
| [skill/SKILL.md](skill/SKILL.md) | An agent skill | `skills/<prefix>-<name>/` |
| [project/](project/) | A new project's starting files | `projects/<name>/`, or a folder beside or around the wiki ([projects/README.md](../projects/README.md)) |
