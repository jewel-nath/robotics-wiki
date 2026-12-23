# Frontmatter

Every wiki page, triage note, skill and project card starts with YAML frontmatter. It is what makes
pages comparable and indexes generatable, so its fields and words are fixed here. The templates in
[templates/](../templates/) carry these fields. The allowed values live in
[tools/schema.yaml](../tools/schema.yaml), which `uv run tools/lint.py` enforces; change this page
and the schema together. The fixed lists of words, with their shown names and their order, are in
[tools/words.yaml](../tools/words.yaml) and nowhere else.

## Conventions

- Dates are `YYYY-MM-DD`.
- Money is USD, always with `as_of` and `source`.
- Units go in the key name: `mass_kg`, `reach_mm`, `stall_torque_kgcm`, `voltage_v`.
- Unknown values stay empty; never guess to fill a field.
- The file name is the slug (kebab-case); there is no `slug` field to drift from it.
- A value that names something with its own page uses that page's slug.

## Fields on every wiki page

| Field | Values | Meaning |
|---|---|---|
| `type` | `robot`, `part`, `tool`, `concept`, `guide`, `ai-design`, `application` | Which template the page follows |
| `name` | text | Display name |
| `summary` | one line | What it is and why it matters |
| `tags` | list of at most six words from `tags` in [tools/words.yaml](../tools/words.yaml), the most useful first | Topics by which a reader filters pages across sections. Leave out what another field already says. Empty when none fits |
| `keywords` | list | Every other word somebody may search for: models, makers, chips, other names. Only the search reads them. A word is a tag or a keyword, never both |
| `evidence` | `built`, `researched`, `vendor-claim` | `built`: we built or ran it. `researched`: read from its repo, docs or paper. `vendor-claim`: only the maker's word |
| `last_verified` | date | When the facts were last checked against the sources |

The sources are not in the header. Every page ends with one numbered list, and the text points to it with `[1]`, `[2][5]` or `[3-6]`:

```markdown
## Sources

1. [Title of the page](https://example.org/page), accessed 2026-12-23
```

The lint checks the numbers, the links, the dates and that every citation has its entry.

## `type: robot`

| Field | Values |
|---|---|
| `types` | list of one or two words from `robot_types` in [tools/words.yaml](../tools/words.yaml), the main one first. The robot lists show both, and the website's filter finds a robot by either |
| `tier` | `A` (full profile), `B` (short card) |
| `openness` | `full`, `partial`, `software-only`, `closed-reference` |
| `drive` | list of `differential`, `skid-steer`, `omni`, `mecanum`, `swerve`, `ackermann`, `tracks`, `legs`, `flying`; empty when it stands still or nobody says how it moves. The Atlas's table "By how they move" is made from it |
| `maker`, `year` | who made it, first public year |
| `license` | `{hardware, software, docs}`, SPDX ids where they exist |
| `links` | `{repo, docs, cad, paper, site}` |
| `specs` | `{arms, dof, payload_kg, reach_mm, mass_kg, size_mm, speed_mps, runtime_h}`; `arms` is empty when it has none |
| `stack` | `{actuators, mcu, compute, sensors, sim_models, ros2}`; part slugs where pages exist |
| `cost` | `{type: bom \| kit \| retail, usd, as_of, source}` |
| `build` | `{difficulty, hours, print_hours}`; `difficulty` is a whole number from 1 to 5, or empty: see [How hard a robot is to build](#how-hard-a-robot-is-to-build) |
| `maturity` | `{last_commit, stars, active: true \| false}` for `links.repo`; `active` means a push in the last 180 days and not archived. `check_sources.py --pages --record-pages` fills it |
| `use_cases` | list of words from `uses` in [tools/words.yaml](../tools/words.yaml), for example `teleop`, `education`, `research` |

### How hard a robot is to build

`build.difficulty` goes from 1, very easy, to 5, very hard. What each number takes is written once, under `build_difficulty` in
[tools/words.yaml](../tools/words.yaml).

- **It is our own judgement,** made from the robot's build guide and files. It is never a maker's figure.
- **The hardest thing the build asks for sets the number:** soldering, custom boards, machining, motors to build, missing files. Many
  joints or a large frame can add one.
- **If there are two ways, the number is for the build that the page describes.**
- **Empty means that nobody can build the robot from what is published and sold.** It is only sold finished, or key files or parts are
  missing.

## `type: part`

| Field | Values |
|---|---|
| `kind` | one word from `component_kinds` in [tools/words.yaml](../tools/words.yaml), for example `bus-servo`, `2d-lidar`. A page that fits two takes the main one |
| `maker` | an id from [sources/makers.yaml](../sources/makers.yaml), or a list of ids when the page covers several named makers. Empty when nobody in particular makes it. For a module or chip built on another firm's part it is the company that sells it |
| `model` | text |
| `specs` | keys that fit the kind, with units |
| `interfaces` | list, for example `uart`, `ttl-bus`, `i2c`, `spi`, `can`, `usb`, `ethernet` |
| `cost` | `{usd, qty, as_of, source}` |
| `where_to_buy` | list of `{seller, url, as_of}` |
| `datasheet` | URL |
| `alternatives` | list of part slugs |

The list of components names the robots that use each part, read from the robot pages' `stack`, so a
part page does not list them itself. A page lives in the folder of `wiki/components/` that its `kind` names in
`tools/words.yaml`; the folders, their shown names and their order are there too.

### Makers

[sources/makers.yaml](../sources/makers.yaml) holds each company once, under its id. A new company gets its entry there before a
page names it. A robot's `maker` stays plain text.

| Field | Values |
|---|---|
| `name` | the name that readers see; the only field that must be filled |
| `website`, `shop` | links to its own site and its own shop |
| `country` | where its head office is, read on its own site or on a page that a comment names |
| `last_checked` | the day its own site was last opened |

## `type: tool`

Used for tools, libraries, frameworks, policies, models and datasets.

| Field | Values |
|---|---|
| `kind` | `tool`, `library`, `framework`, `policy`, `model`, `dataset` |
| `area` | `cad`, `pcb`, `sim`, `ros2`, `firmware`, `perception`, `nav`, `manip`, `control`, `learning`, `video`, `docs` |
| `support` | `first-class`, `documented` (tools only; see plan §7) |
| `license` | SPDX id of the code |
| `weights_license` | models only: the terms of the trained weights in a few words, first of all whether a product may use them |
| `links` | `{repo, docs, site}` |
| `version` | `{tested, latest, as_of}` |
| `platforms` | list: `windows`, `linux`, `macos` |
| `agent_access` | `script`, `mcp`, `cli`, `api`, `gui-only` |
| `registry` | source registry id, when we install or take from it |

## `type: concept`

| Field | Values |
|---|---|
| `area` | as for tools |
| `prerequisites` | list of concept slugs |
| `related` | list of slugs: concepts, skills, parts |

## `type: guide`

| Field | Values |
|---|---|
| `question` | the decision, as a question |
| `options` | list of slugs compared |
| `recommendation` | one line, with its condition |

## `type: ai-design`

One page per job in [wiki/build-with-ai/](../wiki/build-with-ai/): every way to do that job with an AI agent, what
each has shown, which is better for whom, the steps and the faults to look for.

| Field | Values |
|---|---|
| `job` | `circuit-board`, `3d-model`, `2d-drawing`, `simulation`, `firmware` |
| `answer` | the best way today, in one line, with its condition |
| `ways` | how many ways the page compares |
| `tools` | how many tools its tables name |

## `type: application`

One page per application area, such as agriculture or defense: the products and projects that
already exist, where the area is crowded or thin, the gaps, and project ideas by budget. Read it
when planning a project.

| Field | Values |
|---|---|
| `scope` | one line: what the page covers and what it leaves out |
| `segments` | list of the sub-areas covered, for example `weeding`, `livestock`, `demining` |
| `counts` | `{products, projects, ideas}`: the rows in each of the page's tables |
| `related` | list of slugs: robots, parts, tools and guides the ideas build on |

Prices in the product and project tables keep the currency the source used, with its year;
converting one needs a dated exchange-rate source. Idea budget tiers are design targets in USD,
not prices: `≤ $100`, `≤ $500` or `≤ $1,500`.

## Triage notes (`type: source`)

One per research source in [sources/](../sources/), such as an awesome list.

| Field | Values |
|---|---|
| `registry` | its source registry id |
| `url` | upstream URL (the GitHub repo, not a mirror) |
| `commit` | the commit read |
| `read_on` | date |
| `counts` | `{entries, pages, waiting, index_only, deferred, rejected}`: entries triaged; pages written; pages earned but not written yet; index rows; entries left to a later phase; rejected |

## Skills

Skills follow the [Agent Skills](https://agentskills.io) format: `name` and `description` at the
top level, our own fields under `metadata`.

| Field | Values |
|---|---|
| `name` | the folder name, with its category prefix |
| `description` | what it does and when to use it; agents match on this text |
| `license` | `Apache-2.0` unless upstream files keep their own |
| `metadata.sources` | registry ids it was taken or distilled from; `[]` if written here |
| `metadata.evidence` | `built` (its recipes were run) or `researched` |
| `metadata.last_verified` | date |

## Project cards (`PROJECT.md`)

| Field | Values |
|---|---|
| `type` | `project` |
| `name`, `summary` | text |
| `types` | as for robots |
| `stage` | `idea`, `requirements`, `design`, `build`, `bringup`, `learning`, `deployed`, `paused` |
| `visibility` | `private`, `public` |
| `repo` | remote URL |
| `wiki` | relative path to the wiki, set only when the lookup in the project's `CLAUDE.md` would not find it |
| `stack` | as for robots, plus `{cad, sim}` |
| `uses` | `{wiki: [slugs], skills: [names]}` |

## Source registry entries

Defined in [sources/README.md](../sources/README.md).
