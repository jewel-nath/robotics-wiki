# Tools

Runnable scripts, so the agent runs the numbers and the checks instead of guessing them.

| Script | Does |
|---|---|
| [build_index.py](build_index.py) | Writes the generated sections: the table on the front page, each wiki section's tables, the list of each folder of components, the models on each component's page, the path and the courses, the papers of each topic and on the pages they belong to, the stages of the playbooks, the list of skills, the summary in `sources/README.md`, and `NOTICE` |
| [lint.py](lint.py) | Checks frontmatter against [schema.yaml](schema.yaml) and [words.yaml](words.yaml), each page's list of sources and its citations, file names, links and anchors, the source registry, the lists of candidates, the makers, the models in each `models.yaml`, the rows of courses and papers, the examples of the calculators, the pictures with their credits, skills and their two-way links with the registry, the answers of the AI test, the pages of the search test, and that generated sections are current |
| [ai-test/](ai-test/README.md) | Asks an AI agent builder's questions and marks its answers: can it find things in this wiki? |
| [check_sources.py](check_sources.py) | Compares each registry entry with its upstream on GitHub, PyPI and npm: new commits and releases, archived, moved, licence changes, no recent push. `--due` takes only what was not checked for long, `--changed` prints only what changed, and `--before-use ID` tells about one source what is newer than the version tested here. With `--pages`, checks each Robot Atlas page against its repo: moved, archived, licence, and a stale `maturity`. Its parts: [upstream.py](upstream.py) reads the services, [check_pages.py](check_pages.py) is `--pages`, [before_use.py](before_use.py) is `--before-use` |
| [build_site.py](build_site.py) | Builds the website into `site/`, which git ignores, and checks every link in it: each page as HTML and as plain Markdown, a search, filters over the robots and the components, a map for search engines, and a redirect at the old address of every page that moved. A section without a page stays out. `--serve` shows it on this computer. The look is in [site/](site/), and [front.yaml](site/front.yaml) there holds the questions, the well-known names and the pictures of the front page. [site_pictures.py](site_pictures.py) makes the small copies of the pictures and those for links, and keeps them in `.cache/` for the next build |
| [site/search_test.py](site/search_test.py) | Asks the search of the built website what builders type, from [search-test.yaml](site/search-test.yaml): a right page must be among the first three. Needs Node.js. With words behind it, it shows what they find. Words that mean the same are in [related-words.yaml](site/related-words.yaml) |
| [pictures/prepare.py](pictures/prepare.py) | Makes product pictures of many makers look alike: a white ground, the product in the middle of a square, and one sheet to look at them all |
| [pictures/render_robots.py](pictures/README.md) | Renders the pictures of a robot from its open 3D model, which it fetches: posed with MuJoCo, photographed with Blender, all robots in one light and at one angle |
| [pictures/make_3d.py](pictures/README.md#a-robots-3d-model) | Makes the 3D model that a robot's page shows, from the same open model: lighter, with the names and limits of its joints |
| [pictures/make_parts.py](pictures/README.md#a-components-3d-model) | Makes the 3D models that components show beside their photo, from an open library of parts at one commit, and says where the CAD file of each is |
| [measure_cad.py](measure_cad.py) | Fetches the CAD file that a component's row names, lets FreeCAD measure the board, its holes and its heights, and writes them into the row |
| [words.yaml](words.yaml) | The fixed lists of words for the page headers, such as the types of robots, the kinds of components, the uses, the tags and the keys of a component's figures: each word with its shown name and its meaning, in the order of the lists |
| [common.py](common.py) | Shared helpers for the scripts above |
| [moved.yaml](moved.yaml) | Old web path and new web path of every page that moved, for the redirects of the website. A line with a `#` is a heading that went to another page. A page moves again: change its new path here too, or the build fails |
| [calc/](calc/drive_motor.py) | Calculators, one script for each formula, such as `drive_motor.py`: plain Python without packages, with units, `--help` and `--json`. Each belongs to a page of [wiki/concepts/](../wiki/concepts/README.md), whose example the lint runs. The lint also runs the calls in the [playbooks](../playbooks/README.md). [How to write one](../docs/frontmatter.md#type-concept) |
| [calc_test.py](calc_test.py) | Checks each calculator against something that is not its own formula: there and back, energy, a simulation, a published figure. A few seconds; it also runs on GitHub |
| [calc_to_js.py](calc_to_js.py) | Translates the formula of a calculator into JavaScript when the site is built, so that a visitor can try own numbers with the same formula |
| [site/calculators_test.py](site/calculators_test.py) | Compares each calculator with its translation, with 300 sets of numbers. Needs Node.js. It also runs on GitHub |

## Running

The scripts declare their dependencies inline ([PEP 723](https://peps.python.org/pep-0723/)), so
[uv](https://docs.astral.sh/uv/) installs them on first run:

```bash
uv run tools/build_index.py
```

```bash
uv run tools/lint.py
```

```bash
uv run tools/build_site.py --serve
```

```bash
python tools/calc/drive_motor.py --mass 12 --wheel-diameter 101 --speed 0.5
```

```bash
uv run tools/check_sources.py --before-use copperpour
```

```bash
uv run tools/check_sources.py --due --changed --report --record
```

```bash
uv run tools/check_sources.py --pages --due --changed --report
```

Each takes `--help`.

## Rules for scripts

- Python 3.10 or newer, standard library first; any other dependency goes in the script's
  `# /// script` block.
- `--help` explains it; `--json` gives machine-readable output where that makes sense.
- No network access unless the script says so. Four go online: `check_sources.py`, which asks GitHub, PyPI and npm, and reads a
  GitHub token from the `GITHUB_TOKEN` environment variable and never stores it, `ai-test/run.py`, which
  starts your own AI agent, `pictures/render_robots.py`
  with `pictures/make_3d.py` and `pictures/make_parts.py`, which fetch 3D models with git, and `measure_cad.py`, which fetches a CAD file.
- A script that writes files says so in its help, and writes only what it names.
