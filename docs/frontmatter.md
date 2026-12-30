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
| `type` | `robot`, `part`, `lab-tool`, `tool`, `stage`, `concept`, `paper-topic`, `guide`, `ai-design`, `ai-steps`, `ai-tests`, `application`, `playbook` | Which template the page follows |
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
| `drive` | list of `differential`, `skid-steer`, `omni`, `mecanum`, `swerve`, `ackermann`, `tracks`, `legs`, `flying`, `thrusters`; empty when it stands still or nobody says how it moves. The Atlas's table "By how they move" is made from it |
| `maker`, `year` | who made it, first public year |
| `license` | `{hardware, software, docs}`, SPDX ids where they exist |
| `links` | `{repo, docs, cad, paper, site, shop}`; `shop` is the maker's own shop, or a shop that sells this robot or its kit |
| `specs` | `{arms, dof, payload_kg, reach_mm, mass_kg, size_mm, speed_mps, runtime_h}`; `arms` is empty when it has none |
| `stack` | `{actuators, mcu, compute, sensors, ros2}`. Name a part by the `id` of its row when the maker names the model, by the slug of a component's page when only the kind is known, and in words otherwise. "Used in" is made from it |
| `models` | list of `{format, shows, url, license}`: see [Models for a simulator](#models-for-a-simulator). `[]` when none can be had |
| `loads_as` | the robot's names in [robot_descriptions](https://github.com/robot-descriptions/robot_descriptions.py), such as `so_arm101_mj_description`. Leave it out when it has none |
| `cost` | `{type: bom \| kit \| retail, usd, as_of, source}` |
| `build` | `{difficulty, hours, print_hours}`; `difficulty` is a whole number from 1 to 5, or empty: see [How hard a robot is to build](#how-hard-a-robot-is-to-build) |
| `maturity` | `{last_commit, stars, active: true \| false}` for `links.repo`; `active` means a push in the last 180 days and not archived. `check_sources.py --pages --record-pages` fills it |
| `use_cases` | list of words from `uses` in [tools/words.yaml](../tools/words.yaml), for example `teleop`, `education`, `research` |

### Models for a simulator

```yaml
models:
  - {format: [urdf, mjcf], shows: SO-101, url: "https://github.com/TheRobotStudio/SO-ARM100/tree/main/Simulation/SO101", license: Apache-2.0}
loads_as: [so_arm101_description, so_arm101_mj_description]
```

[wiki/robots/models/](../wiki/robots/models/README.md) is made from these lines, so that somebody finds a model without opening the robot's page.

- `format`: one or more of `model_formats` in [tools/words.yaml](../tools/words.yaml): `urdf` (Xacro too), `mjcf`, `sdf`, `usd`, or `sim` for a world, a package or a program in which the robot runs already.
- `shows`: which version, in a few words, and what a reader must know, such as "masses are placeholders".
- `url`: the folder or file itself, not the front page of the repository. The robot's own makers come first.
- `license`: of the licence file nearest to the model, or what its ROS package declares; `none` when there is neither; empty when nobody read it.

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
| `kind` | one word from `component_kinds` in [tools/words.yaml](../tools/words.yaml), for example `bus-servo`, `2d-lidar`; a list when the page's models in its own folder have several, the main one first |
| `alternatives` | list of part slugs |

**The maker, the figures, the buses and the price are not in the header.** They stand in the rows of `models.yaml`, described below.

The list of each folder names the robots that use each part, read from the robot pages' `stack`, so a
part page does not list them itself. A page lives in the folder of `wiki/components/` that its `kind` names in
`tools/words.yaml`; the folders, their shown names and their order are there too.

### Models

**One model, one row.** The rows are in `wiki/components/<folder>/models.yaml`, a list. A model gets a page only where there is more to
say, and one page can serve a whole family.

```yaml
- id: waveshare-ddsm115
  maker: waveshare
  model: DDSM115
  kind: hub-motor
  does: A wheel with motor, driver and encoder inside, and no gearbox
  specs: {rated_torque_nm: 0.96, rated_speed_rpm: 115, voltage_v: "12-24", mass_g: 765}
  interfaces: [rs485]
  price: {usd: 64.99, as_of: 2026-12-23, url: "https://www.waveshare.com/ddsm115.htm", at: maker}
  docs: "https://www.waveshare.com/ddsm115.htm"
  checked: 2026-12-23
  page: waveshare-ddsm115
  note: Rated at 18 V
```

Every row has all fields but the last two of this table. What is unknown stays empty.

| Field | Values |
|---|---|
| `id` | `<maker>-<model>` in kebab-case, the only one in the wiki |
| `maker` | an id from [sources/makers.yaml](../sources/makers.yaml). Empty only when nobody in particular makes it. For a module built on another firm's chip it is the company that sells the module. The chip and the board are two rows, each with its own price |
| `model` | the name or number to order it by |
| `kind` | one word from `component_kinds`; its folder is the folder of the file |
| `does` | one line in our own words: what it is for |
| `specs` | keys from `spec_keys` in [tools/words.yaml](../tools/words.yaml), and no others. The unit is in the key's name. A value is a number, a range such as `"12-24"`, or `"up to 46"`; a key marked `sides` takes `"45.2 x 24.7 x 35"`, `"Ø57 x 46"` or `"1280 x 720"`. One meaning has one key in every folder, so look for it before you add one |
| `interfaces` | list, for example `uart`, `ttl-bus`, `i2c`, `spi`, `can`, `usb`, `ethernet` |
| `price` | `{usd, as_of, url, at}`, without shipping and tax. `at` is `maker` (its own shop or price list), `distributor` or `marketplace`; a marketplace is marked in every list. No price known: the whole field is empty |
| `docs` | the page or datasheet where the figures are read |
| `checked` | the day they were read there |
| `page` | slug of the page that tells more, or empty. It may be a page of another folder: an adapter can stand on the page of its servos |
| `figures_from` | only when the figures are not the maker's own: `seller`, `user` or `press` |
| `note` | conditions of a figure in a few words, such as "at 12 V", or what the price is for |

- **Do not edit the tables by hand.** `tools/build_index.py` writes the rows into
  the list of their folder, `wiki/components/<folder>/README.md`, and, between `<!-- models:start -->` and `<!-- models:end -->`, into the page
  that a row names. The markers stand under the page's introduction.
- **[wiki/components/README.md](../wiki/components/README.md) names the folders** and their kinds. The list of a new folder is made with its
  first model; the line under its title is then written by hand.
- **A price stands only in its row.** On the page say it in words: "cheaper", "about a third of the price". The lint refuses an amount
  in dollars there. Guides and robot pages keep the dated prices of their own sums.
- **The picture comes with the row.** Whoever writes or checks a row has the product's page open and takes its picture in the same visit:
  `pictures/components/<id>.webp`, for a lab tool `pictures/lab-tools/<id>.webp`, with an entry in `pictures/credits.yaml` that says whose it is and where it is from. Where none can be
  had, the entry says `how: none` and why. [How a picture is chosen and made](robotics-wiki-website-redesign.md#components-lab-tools-and-programs).
- **A page's own table** holds only what a row cannot say: conditions, measured values, sources that disagree.
- **Old prices:** `uv run tools/lint.py --old-prices` names every price older than 90 days, those of lab tools too.

### The CAD file and the holes of a component

Two optional fields of a component's row, for whoever draws a case, a bracket or a mount. [wiki/components/cad/](../wiki/components/cad/README.md) and a table
on the component's page are made from them.

```yaml
  cad: {format: step, url: "https://datasheets.raspberrypi.com/pico/Pico-R3-step.zip"}
  mount: {board_mm: "21 x 51 x 1", holes: [[2.1, 4.8, 2], [2.1, 16.2, 2]], above_mm: 2.73, below_mm: 0, out_mm: {lower: 1.3}, from: cad}
```

| Field of `cad` | Values |
|---|---|
| `format` | one of `cad_formats` in [tools/words.yaml](../tools/words.yaml), STEP when there is one |
| `url` | the file itself, or the maker's page where it is when the file has no address that lasts. Open it before you write it down: shops link files of other models. We never copy the file |
| `file` | which file of a `.zip` it is, when it holds several |
| `by` | only when it is not the maker's own file: whose it is, an id from [sources/makers.yaml](../sources/makers.yaml) |
| `licence` | only what the maker says beside the file |
| `note` | what one must know: "asks for a login", "of the development kit" |
| `same_as` | alone: the id of the row whose file, holes and heights hold for this one too |

| Field of `mount` | Values, in millimetres |
|---|---|
| `board_mm` | width, length and thickness, as the board lies in the file |
| `holes` | those for screws, each `[diameter, from the left edge, from the lower edge]`, seen from the side with the higher parts; `[]` for none |
| `above_mm`, `below_mm` | how high the parts stand on that side, and how far they reach out on the other. Are the pins of a board its higher side? Turn the two round, or say in `note` that it is seen from below |
| `out_mm` | what sticks out over an edge: `left`, `right`, `lower`, `upper` |
| `from` | `cad`: a script measured it in the file. `drawing`: read in the maker's drawing |
| `note` | what is estimated, and where file and data sheet disagree |

- **Do not type the numbers of a STEP file:** `uv run tools/measure_cad.py <id>` prints them, and with `--keep 2.1` writes them into the row, with the holes of 2.1 mm. It needs FreeCAD: `--freecadcmd` or the variable `FREECADCMD` says where its `freecadcmd` is.
- **Compare the heights with the maker's drawing:** one file often stands for several versions, and some hold letters that float beside the board.
- **A component with a 3D model** ([parts.yaml](../tools/pictures/parts.yaml)) has its CAD file named there already. It gets `cad` only for a second file, the maker's own.

### Makers

[sources/makers.yaml](../sources/makers.yaml) holds each company once, under its id. A new company gets its entry there before a
model names it. A robot's `maker` stays plain text.

| Field | Values |
|---|---|
| `name` | the name that readers see; the only field that must be filled |
| `website`, `shop` | links to its own site and its own shop |
| `country` | where its head office is, read on its own site or on a page that a comment names |
| `last_checked` | the day its own site was last opened |

## `type: lab-tool`

The page of a tool in `wiki/lab-tools/<folder>/`. Write one only where a reader must choose, or can get hurt. It is short: Which one, Using it,
Traps, Sources.

| Field | Values |
|---|---|
| `kind` | one word from `tool_kinds` in [tools/words.yaml](../tools/words.yaml), or a list when its picks have several. As for a part, it says the folder |

### Lab tools

**One pick, one row,** in `wiki/lab-tools/<folder>/models.yaml`, with all fields of a [model](#models) and these:

```yaml
- id: chip-quik-smd291
  maker: chip-quik
  model: SMD291 no-clean tack flux, 5 g syringe
  kind: solder-flux-wick
  piece: flux
  level: good
  does: A sticky flux that stays where you put it and holds small parts for a moment
  when: you solder SMD parts or repair a joint
  # specs, interfaces, price, docs, checked, page and note as for a component
```

| Field | Values |
|---|---|
| `kind` | the tool: one word from `tool_kinds` |
| `level` | `budget`, `good` or `pro`, from `pick_levels`. A tool has at most one pick of each |
| `when` | when to take this one and not the others, in at most 160 letters. It is read after the words "Take it when" |
| `piece` | only where the kind has `pieces`, because it is several things that are bought one by one: solder, flux and wick. The levels then count for each piece |

- **A measuring category, a mains voltage, a missing fuse** or anything else that can hurt stands in the `note`, from the document of the maker or of an
  official body.
- **Out of stock** goes into the `note` too. The price stays as it was read.
- **What is a component already** gets no second row: a USB adapter for CAN, a gamepad, a heat-set insert. Link to it.

### Sets

[wiki/lab-tools/sets.yaml](../wiki/lab-tools/sets.yaml) says what one job on the bench needs.

| Field | Values |
|---|---|
| `id`, `name`, `about` | its address, its name, and what somebody can do with it |
| `tools` | one line for each: `tool`, a kind of lab tool, or `component`, the id of a component's row; and `why` the job needs it |
| `not_in_sum` | what somebody must have or buy besides |

- **A sum is never written.** It is added up from the prices of the picks, with the day on which they were read. Where a tool has no pick of a level,
  the nearest cheaper one counts, or else the next dearer one.
- **A set waits** while one of its tools has no pick yet. Then no list and no page shows it. With the last one `tools/build_index.py` makes its
  page, `wiki/lab-tools/sets/<id>/README.md`, whose text around the table is then kept by hand.

## Pictures

A page does not name its picture: the picture has the page's name. The files are in `pictures/`: `robots/<page>.webp`,
`components/<id of the row>.webp`, `lab-tools/<id of the row>.webp`, `programs/<page, or id in the source registry>.webp`, `courses/<id of the row>.webp`, `papers/<id of the row>.webp`, and `line-up/<page>.webp` for the robots that stand
without a tile, on the front page and on the picture for links, with their measures in `line-up/measures.json`.

- **Each picture has an entry in [pictures/credits.yaml](../pictures/credits.yaml)** under the same name. The top of that file explains the
  fields. `shows` names the version, where a page is about several. The line under the picture and the lines in `NOTICE` are made from it.
- **Models that look the same share one picture:** `{same_as: components/<id>}`.
- **No picture can be had:** `{how: none, note: "where somebody looked", made: <date>}`. The site then shows the outline of its kind.
- **A course or a paper needs none.** It gets one only where the maker's own picture, a book's cover or an openly licensed one can be had.
  Otherwise a course shows the shape of its kind, and a paper the robot that it belongs to. No entry is needed for "none".
- **The lint checks** names, credits, sizes and weights; the limits are in [tools/schema.yaml](../tools/schema.yaml). It also counts the robots
  and models that nobody has looked for yet.
- **A robot's page can show a 3D model** in place of its picture: `3d/<page>.glb`, `.json` and `.txt`, made by
  [make_3d.py](../tools/pictures/README.md#a-robots-3d-model), with the entry `3d/<page>` in `credits.yaml`.
- **A component can have one too,** which a button beside its photo shows: `3d/<id of the row>` with the same three files and entry, made by
  [make_parts.py](../tools/pictures/README.md#a-components-3d-model) from the part that [parts.yaml](../tools/pictures/parts.yaml) names. Only when
  maker, number and version are the same. Its `.json` holds under `part` the address of the CAD file (`cad`), the outer size with all that sticks
  out (`size_mm`), the library's own `grade` of its measures (A good, B partly estimated, C only for the look; none for a maker's own file), and a `note`.
- **How a picture is chosen and made** is in the [plan of the website](robotics-wiki-website-redesign.md#5-pictures). Product pictures are made
  alike with [prepare.py](../tools/pictures/prepare.py).

## `type: tool`

Used for tools, libraries, frameworks, policies, models and datasets.

| Field | Values |
|---|---|
| `kind` | `tool`, `library`, `framework`, `policy`, `model`, `dataset` |
| `area` | `cad`, `pcb`, `sim`, `ros2`, `firmware`, `perception`, `nav`, `manip`, `control`, `learning`, `video`, `docs` |
| `support` | tools only. `first-class`: the wiki has skills for it and a tested set-up, with an MCP server where there is a good one. `documented`: it has its page only |
| `license` | SPDX id of the code |
| `weights_license` | models only: the terms of the trained weights in a few words, first of all whether a product may use them |
| `links` | `{repo, docs, site}` |
| `version` | `{tested, latest, as_of}`; `tested` stays empty until somebody ran it here |
| `platforms` | list: `windows`, `linux`, `macos` |
| `agent_access` | `script`, `mcp`, `cli`, `api`, `gui-only` |
| `registry` | source registry id, when we install or take from it |

A page of tier A in this group has at most 180 lines and 14 sources, a short card at most 90 lines and 8 sources.

## `type: concept`

| Field | Values |
|---|---|
| `area` | as for tools |
| `calculator` | its script, such as `tools/calc/drive_motor.py`, or a list of two that go opposite ways; the line stays out when there is none |
| `prerequisites` | list of concept slugs |
| `related` | list of slugs: concepts, skills, parts |

**A calculator is one script** in `tools/calc/`, plain Python without packages: a docstring, `INPUTS` and `OUTPUTS` with their units, and
one function `calculate`. [calculator.py](../tools/calc/calculator.py) gives it its command line, `--help`, `--json` and an error for a number
that makes no sense. [drive_motor.py](../tools/calc/drive_motor.py) is the one to copy.

- **The worked example is a test.** The page shows a call in a block `bash` and its answer in a block `text`. The lint runs the call and
  compares, letter by letter. The first call also fills the fields of the calculator on the website.
- **An input that nobody can guess has no default.** One with a default is printed as `(assumed)`.
- **A result may be a word** where there is no number, such as `never`. No calculator says "safe"; it gives a margin, and its docstring says what it leaves out.
- **`CURVE` and a function `curve`** draw a line over time on the website, and `--curve` prints its points: [pid.py](../tools/calc/pid.py).
- **Each formula is checked in a second way** in [calc_test.py](../tools/calc_test.py): there and back, a balance of energy, a simulation, or a figure that
  somebody else published. A calculator without such a check fails the test.
- **The website computes with the same function.** `tools/calc_to_js.py` translates `calculate` when the site is built, and stops at
  what it does not know: it takes numbers, lists, `if`, loops and `math`. `tools/site/calculators_test.py` compares both with 300 sets of numbers. Fields take 0.5 and 0,5, and refuse 1,200.

## `type: stage`

One page for each stage of the path to learn robotics, in `wiki/education/`. The stages, their names and their order are in `stages` of
[tools/words.yaml](../tools/words.yaml), and the file is named like the word there.

| Field | Values |
|---|---|
| `picks` | one to three ids of courses of this stage; the one to start with first |
| `build` | what to build, in one line |
| `build_with` | list of one to four pages that the build needs, by their path in `wiki/`: `robots/so-101`, `lab-tools/sets/build-an-so-101` |

The part "Learn it from" is written by `tools/build_index.py` out of the rows.

### Courses

**One course, one row,** in [wiki/education/courses.yaml](../wiki/education/courses.yaml). Books, videos, tutorials and competitions are rows too.

```yaml
- id: moveit-tutorials
  name: MoveIt 2 tutorials
  by: PickNik and the MoveIt community
  kind: tutorial
  stage: [arms]
  level: intermediate
  teaches: Plan an arm's motion in a viewer, then in your own C++ program, round obstacles, up to pick and place
  when: you know ROS 2 and want a planner that works, not one that you wrote
  needs: [ROS 2, Ubuntu, C++]
  robot: simulated
  price: free
  year: 2026
  hours:
  url: "https://moveit.picknik.ai/main/doc/tutorials/tutorials.html"
  checked: 2026-12-25
```

Every row has these fields. What is unknown stays empty.

| Field | Values |
|---|---|
| `kind`, `level`, `price` | one word from `course_kinds`, `course_levels` and `course_prices` |
| `stage` | one or two of the stages, the main one first |
| `teaches` | what somebody learns, in at most 140 letters |
| `when` | when to take this one and not the others, in at most 160 letters. It is read after the words "Take it when" |
| `needs` | what to know before, a list of words |
| `robot` | `none`, `simulated`, `real` (any robot will do), or the page of the one it needs: `robots/so-101` |
| `year` | of the material, not of the check |
| `hours` | only when its maker says it |
| `checked` | the day on which somebody opened it and read price, year and robot there |
| `language` | only when it is not English |
| `usd` | the price in US dollars, only with `price: paid` |
| `note` | what somebody must know besides, in at most 160 letters |

### Ways

[wiki/education/ways.yaml](../wiki/education/ways.yaml) holds the ways through the stages, one for each kind of learner. `take` is a list of
`{stage, how}` in the order of the way, and `skip` names each other stage with the reason. Every stage stands once in every way. `build` leads to the playbook to begin with.

## `type: paper-topic`

One page for each topic of `wiki/papers/`, beside the file with its rows. The topics are in `paper_topics` of
[tools/words.yaml](../tools/words.yaml), and both files are named like the word there.

| Field | Values |
|---|---|
| `picks` | one to three ids of papers of this topic to read first; the first one also stands in the list of all topics |

The part "The papers" is written by `tools/build_index.py` out of the rows.

### Papers

**One paper, one row,** in `wiki/papers/<topic>.yaml`, at most twelve in a topic. The file says the topic. An example is
[data-collection.yaml](../wiki/papers/data-collection.yaml).

| Field | Values |
|---|---|
| `id`, `name` | a short id and the short name that people use, such as UMI |
| `title`, `year` | from arXiv or the publisher; the year of the first version |
| `by` | the first author, "and others" when there are more, and the place, such as "Cheng Chi and others, Stanford" |
| `idea` | **the reason for the row:** one sentence in our own words, at most 180 letters, that a builder can act on. Begin with what to do. The lint refuses words that say nothing, such as "novel" or "framework for" |
| `when` | read after the words "Use it when", at most 160 letters |
| `care` | what it does not do, or what it takes, by the paper's own words, at most 160 letters |
| `shown_on` | `real-robot`, `simulation` or `both` |
| `links` | `{paper, code, hardware, site}`, only those that exist; `paper` always |
| `license` | `{code, weights, hardware}`: one for each link to code or hardware. A repository without a licence gets `none` |
| `pages` | the pages of the wiki that it belongs to, by their path: `robots/umi-gripper`. The script writes the paper into each of them, under "Papers", before the sources |
| `checked` | the day on which somebody read the paper, not only its abstract |

## `type: playbook`

One page for each stage from the idea to the robot, in `playbooks/`, named like a word of `playbook_stages` in
[tools/words.yaml](../tools/words.yaml). It links to pages, skills and calculators and has a list of sources only when it has facts of its own.

| Field | Values |
|---|---|
| `done` | what is true when the stage is done, in one line |

- **The checklist:** a step begins with `1. [ ] `. GitHub shows a box, and so does the website, where the tick stays in the visitor's browser.
- **The example robot** is the same in all stages. Its parts are `{id, count, why}` in [playbooks/example-parts.yaml](../playbooks/example-parts.yaml), where `id` is a row with a price in `wiki/components/`;
  the script writes the list and its sum into `playbooks/README.md`.
- **Its numbers are proved:** a call such as `python tools/calc/battery.py ...` stands in the text, and each result behind it in bold as the calculator prints it, name, number and unit. The lint runs the call and compares.

## `type: guide`

| Field | Values |
|---|---|
| `question` | the decision, as a question |
| `options` | list of slugs compared |
| `recommendation` | one line, with its condition |

### Parts lists

**Parts that are ordered together** stand in [wiki/guides/parts-lists.yaml](../wiki/guides/parts-lists.yaml), under the slug of the guide that shows them, with the
fields of the [example robot](#type-playbook): `parts`, each `{id, count, why}`, and `not_in_sum`. An `id` is a row with a price in `wiki/components/` or `wiki/lab-tools/`.
The script writes the list and its sum into the guide between `<!-- models:start -->` and `<!-- models:end -->`. Why two parts fit each other is written by hand below it.
The `options` of such a guide are the robot and its main parts, and its page on the site shows the number of pieces and their sum.

### Faults

**One fault, one row,** in [wiki/guides/faults.yaml](../wiki/guides/faults.yaml). The guide [Find a fault](../wiki/guides/find-a-fault.md) is made from them, and the website's search finds each symptom.

| Field | Values |
|---|---|
| `id`, `group` | a short id, and one word of `fault_groups` in [tools/words.yaml](../tools/words.yaml) |
| `symptom` | what somebody sees, in their own words, not the name of the cause |
| `also` | other words that they may type: an error message, a program, a part |
| `danger` | only where somebody or something can get hurt |
| `causes` | one to four of `{cause, check, fix}`. What can be checked for nothing comes first, then what is likely |
| `pages` | where it comes from, written from the root: `skills/fw-mcu`, `wiki/concepts/motor-heat`. A row without a page or a skill behind it does not get in |

## `type: ai-design`

A job in [wiki/build-with-ai/](../wiki/build-with-ai/) is a folder with three pages. This is its `README.md`: the short answer, every way
to do the job with an AI agent, compared, and which is better for whom.

| Field | Values |
|---|---|
| `job` | `circuit-board`, `3d-model`, `2d-drawing`, `simulation`, `firmware`, `robot-software` |
| `answer` | the best way today, in one line, with its condition |
| `ways` | how many ways the page compares |
| `tools` | how many tools it names |

## `type: ai-steps` and `type: ai-tests`

The two other pages of a job, `steps.md` and `tests.md`: how to do it with the faults to look for, and what was really built, measured or
claimed. Their only field of their own is `job`, the same word as in the `README.md`.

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
not prices: `≤ $100`, `≤ $500` or `≤ $1,500`. A page has at most 320 lines and 24 sources in its list; the rows of its tables link their
own. **Defense is non-lethal only:** no weapons, no targeting, no armed payloads.

## Triage notes (`type: source`)

One per research source in [sources/](../sources/), such as an awesome list.

| Field | Values |
|---|---|
| `registry` | its source registry id |
| `url` | upstream URL (the GitHub repo, not a mirror) |
| `commit` | the commit read |
| `read_on` | date |
| `counts` | `{entries, pages, waiting, index_only, deferred, rejected}`: entries triaged; pages written; pages earned but not written yet; index rows; entries left for later; rejected. In a note since 2026-12-25 `pages` counts entries that a page or skill had already, and `waiting` those that went to [sources/candidates/](../sources/README.md#candidates) **on the day of reading**: what became of them stands there, and the note does not change |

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
