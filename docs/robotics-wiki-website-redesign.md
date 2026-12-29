# Robotics Wiki: website redesign

**State:** the look is approved by the owner on 2026-12-24: the mockup "Line-up". The State column in
[section 9](#9-steps) says how far it is. On 2026-12-29 the front page and the bar were made anew, because readers did not see how much the wiki
holds; the sections 3 and 4 describe the new ones.

**Goal:** a visitor sees at once what is in the wiki and how much, finds the right page in two clicks, and reads it with ease. The makers
get something from it too: their robot is shown well, with a link that leads to them.

**The mockup** is a working page with the wiki's real data: the front page, the list of robots and a robot's page. It is not in this
repository. Whoever leads the work gets its folder from the owner and needs three parts of it: `line-up/`, `shared/` and, for components,
`product-pictures/`. Where this plan and the mockup differ, the plan is right.

## 1. What is wrong today

| Found on 2026-12-24 | Effect |
|---|---|
| A dark green circuit board behind every page | visitors do not find it beautiful, and long texts are tiring |
| Not one picture on any page | in a list, one robot looks like the next |
| Every list is only a table | good for comparing, poor for discovering |
| Nine sections, and the bar does not show what is inside them | visitors guess |

What works stays: every page can be read without a script, the ranking of the search, tables that sort, copy buttons, the Markdown copy of
each page for AI agents, the map of the site, the old addresses and the check of every link.

## 2. The look

**A bright photo studio.** The robots bring the colour, and the page around them is quiet: cool white, dark ink, and one orange for
everything that can be pressed or moved.

### Colours

| Name | Value | For | Contrast on white, on `--floor` |
|---|---|---|---|
| `--page` | `#ffffff` | behind text | |
| `--lit`, `--wall`, `--floor` | `#f6f9fc`, `#e6ecf3`, `#d7e0ea` | the studio, light above and darker below: behind pictures and the heads of pages | |
| `--ink` | `#142031` | text, dark buttons | 16.4, 12.3 |
| `--muted` | `#4f5e72` | second text | 6.6, 5.0 |
| `--press` | `#a83800` | links in lists, prices | 6.5, 4.9 |
| `--accent` | `#db4c00` | lines, sliders and marks, never text | 4.2, 3.1 |
| `--line`, `--tint` | `#d5dee8`, `#edf2f8` | hairlines; what the pointer is on | |
| `--focus` | `#1463ff` | the ring round what the keyboard is on | 4.9, 3.7 |

Text needs 4.5, and a line or a control needs 3. Every pair above has it. There is one look, a light one.

### Type

| What | How |
|---|---|
| Font | Mona Sans, one variable file with weight and width (SIL Open Font License 1.1), served from this repository |
| Headings | weight 680, width 112%, letter spacing −0.018em, line height 1.08. h1 2.3 to 4.1 rem, h2 1.55 to 2.15 rem, h3 1.13 rem |
| Text | weight 400, 17 px, line height 1.62, at most 720 px wide, which is about 75 letters a line |
| Code | the computer's own fixed-width font |
| Numbers | not `tabular-nums`: in this font it puts a stroke through each zero |

### Shapes

- **A picture stands on a studio tile:** `--lit` above, `--floor` below, corners of 12 px, no frame and no shadow round the tile. The text
  stands under the tile, not in a box with it.
- **Not everything is a card.** Kinds of robot are rows with a hairline, facts are one strip, and sections are parted by space.
- **Edges:** the page uses the whole width, with 18 to 64 px at the sides.

### What moves

| Where | When | How |
|---|---|---|
| Front page: the picture of a group | the pointer is on it | rises a little, 0.3 s |
| The list under the bar | the pointer is on a group, or arrow down | opens in 0.14 s |
| From a card to its page | a click | the picture moves to its new place, 0.45 s |
| The cards of a list | a filter changes | 0.28 s |
| Bars behind prices | they come into view | grow once |
| The 3D robot | until somebody touches it | moves slowly |

With "reduce motion" set in the system, everything stands where it ends. Text never fades in, and nothing plays by itself again and again.

**Not wanted:** dark green, colour gradients or glow as decoration, small labels above headings, words in capitals, arrows behind links, the
same grey shadow under everything.

## 3. The pages

The mockup shows the first three, and `product-pictures/index.html` a list of components and the head of a component's page. The others are
built from the same parts, and the owner sees one example of each before the rest is made.
Every number on a page comes from the wiki's files when the site is built. None is typed.

### Front page

Everything that is inside, in sight. Its words, well-known names and pictures are in `tools/site/front.yaml`.

1. **What this is:** "Everything for building a robot, in one place", one sentence, the search as a large field with words to try, and the five
   groups of the bar on one floor, each with a picture, how much it holds and one line.
2. **"What do you want to do?":** six things that people come for, each with the page that answers it.
3. **Hardware:** each folder of components with picture, number and names that people know, then the folders of lab tools in one line.
4. **Robots:** each type with picture and number, and the robot models for a simulator.
5. **Software, Robot Learning, Build with AI, Learn:** their groups, jobs and sections, with names that people know.
6. **Parts by company:** the 24 makers with the most models. Each leads to everything of theirs on the page Hardware.
7. **"Your AI agent can read it too":** the install lines for Claude Code and Codex with copy buttons, taken from the README by the
   builder, and three of its questions.

The rest of the README becomes a page of its own, **About and use** (`about.html`), linked from part 5 and from the foot. No text is lost.

### List of robots

- **All cards are written into the page.** The script only hides and sorts, so the list works without it.
- **A card:** picture, name, price and its kind, one line, the maker with a link, and a box to compare.
- **Filters:** kind (buttons with picture and number), costs at most (slider), arms, moves by, how hard to build, to build, fully open. Sort
  by price, name or newest. The words are those of `tools/words.yaml`.
- **The address holds the filters,** so a list can be sent to somebody. Old ones such as `?max=1000&build=1` and `category=` still work.
- **Cards or table:** the table of today stays as the second view.
- **Compare up to three robots** in a window, with an address of its own (`?compare=so-101,lekiwi`).
- **When none fits:** "No robot fits. Raise the budget or take a filter off."

### A robot's page

- **Head,** on the studio wall: path, name, the summary, maker and year. At the right the picture or the [3D stage](#6-the-robot-that-moves),
  with a line that says where it is from.
- **Buttons:** "Visit the maker" (`links.site`, or else its repository) and "Where to buy" (`links.shop`, a new field). Then plain links to
  code, documents, CAD and paper.
- **Facts,** one strip: cost with its date, joints, reach, lifts, weighs, moves by, how hard to build, open, how sure, checked. What is
  empty is left out.
- **Text:** "On this page" at the left and the page's Markdown beside it. A source is a small chip that shows its title and date on hover,
  on focus and on a tap. In a table, a column "Price (USD)" gets a thin bar behind each price. A section "Traps" stands on `#fff1e8`.
- **At the end:** four robots of the same kind with the nearest price, and "Is this your robot? Send a picture or a correction", which
  opens an issue on GitHub. "Correct this page" and "this page as Markdown" stay.

### The other pages

| Page | What it shows |
|---|---|
| Hardware (`hardware.html`) | made by the builder, without a file. A field that finds any model by a word or a maker (`?q=`, `?maker=`, from `hardware.json`); each folder of components and lab tools as a large picture with small ones beside it, a kind each, with number, prices and kinds; eight questions "Which ...?"; the sets; all makers |
| Learn (`learn.html`) | made by the builder, without a file. Every stage, guide, concept, playbook, topic of papers and area of applications, by name |
| Software | over the list its groups with names that people know, and those of Robot Learning |
| Components | the folders as tiles: picture, name, kinds, number of models. An empty folder stays out |
| A folder of components | cards like those of the robots: picture, model, price, what it does, maker. Models that share a picture share a card ("Raspberry Pi 5, 3 versions, from ..."). The second view is a table from `models.yaml`: small picture, model, maker, key figures, price with date and shop, how many robots use it. Filters: kind, maker, costs at most |
| A component's page | head as on a robot's page, with picture, maker, price and "Where to buy" from its rows; under the picture its [true size](#components-lab-tools-and-programs). In the table of its models each row has its small picture. Then the robots that use it, as cards |
| Lab Tools | the ready sets first ("A first soldering bench"), each with the pictures of its tools, then the folders as tiles |
| A set | its tools, each with its picture, at three levels: budget, good, pro. A level changes every pick and the total. Without a script: the budget level |
| Build with AI | each job as a wide tile with a picture of a real result and its short answer, then the ways into the toolbox, the skills and the connections. The toolbox: a table with small pictures and filters for job, price and proof |
| Guides, Software, Robot Learning, Skills, Applications | name and one line in two columns, grouped as in their README, with a small picture where there is one. From 20 entries on, a field that filters by a word |
| A program's page | with a picture in `pictures/programs/`: head as on a component's page. Without one: a page of text |
| Any page of text | head with path, title, summary, how sure and checked; the text as on a robot's page |
| Not found | "This page is not here", the search, and the outline of a robot |

## 4. The bar and the search

**Bar:** the name, the groups Robots, Hardware, Build with AI, Software and Learn, the search. **Each group is a link to its page:** the section of the
same name, or `hardware.html` and `learn.html`. The pointer, or arrow down, opens a list under it with the names inside and their numbers, all from the
wiki's own lists. In the list the arrows move, Tab goes on to the next group, and Escape closes it. A finger needs no list: its tap opens the page, which
shows the same and more. An orange line marks the group you are in, and the path over a title begins with it. `GROUPS` in `tools/build_site.py` says
what is in which group.

**Narrower than 960 px:** a button "Menu" shows all groups with their lists over the whole screen. Without a script the groups are links all the same,
and the foot of every page lists all sections.

**Search:** a window, opened by the button, by `/` or by Ctrl+K. A result shows a small picture, the name, one line, and the price or the
number. Arrow keys and Enter work. The ranking is the one of today's `site.js`. `search.json` learns the picture and is loaded when the window
opens for the first time.

## 5. Pictures

**Decided by the owner on 2026-12-24:**

- **Every robot, component, lab tool and program gets a picture, wherever one can be had,** so that a visitor sees at once what a thing
  looks like.
- Beside it stand the maker's name and a link to the maker, so that people go there and buy.
- A maker's press or product picture may be used to show its product, and a shop's where the maker has none. A maker who wants another
  picture, or none, opens an issue, and the owner sees to it.
- A drawing of our own is fine where no picture fits.

**Robots, in this order,** because one light and one angle make the list beautiful:

1. **Our own render of an open 3D model.** Possible for about 95 of the 103 robots ([Appendix A](#appendix-a-models-in-mujoco-menagerie),
   [Appendix B](#appendix-b-the-other-68-robots)).
2. **The maker's picture,** for the few without a model, or with only a part of one.
3. **Our own drawing** from plain shapes, at the robot's published size.
4. **The outline of its type,** until one of the three is there.

**Everything else** starts with a picture of the real thing: see [Components, lab tools and programs](#components-lab-tools-and-programs).

### Where they are

```
pictures/
├─ credits.yaml    one entry for each picture
├─ robots/         <page>.webp: 720 × 720, see-through, with its own shadow, at most 60 KB
├─ line-up/        <page>.webp, all at one scale, and measures.json
├─ components/     <id of the row>.webp: 600 × 600 on white, at most 50 KB
├─ lab-tools/      the same
├─ programs/       <page, or id in the source registry>.webp: 960 × 600, at most 80 KB
├─ sections/       the picture of each section, folder and job
└─ 3d/             <page>.glb and <page>.json of a robot, at most 600 KB, and <id of the row> of a component, at most 250 KB
```

```yaml
robots/so-101: {how: model, by: The Robot Studio, from: "https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101", commit: 370c439, licence: Apache-2.0, made: 2026-12-24}
components/pololu-drv8833: {how: maker, by: Pololu, from: "https://www.pololu.com/product/2130", file: "https://a.pololu-files.com/picture/0J3864.1200x627.jpg", made: 2026-12-24}
components/raspberry-pi-5-16gb: {same_as: components/raspberry-pi-5-8gb}
components/<id>: {how: none, note: "why there is none, and where somebody looked", made: }
```

- **`how`** is `model`, `maker` (a maker's or a shop's picture), `screenshot`, `logo`, `drawn` or `none`. The line under a picture is made
  from its entry and leads to `from`: "Drawn from the maker's open model (Apache-2.0)", "Picture: Pololu", "Our own screenshot", "Our own
  drawing, simplified", or "No picture yet: this outline shows its kind".
- **`same_as`** is for models that look the same, such as one board with more memory.
- **`none`** says that somebody looked, so that nobody looks again soon.
- **A maker's picture is not under this repository's licence.** `NOTICE` says it in one line for every entry with `how: maker`. A render of
  a model with terms of its own, such as CC BY-NC-SA, carries those terms in its entry.
- **The lint refuses** a picture without an entry, an entry without its picture, a wrong size and a file that is too large. It counts the
  rows that have neither a picture nor a `none`.
- **The builder makes** a small copy of 240 px for tables, menus and search, and a picture of 1200 × 630 for links sent in a chat (`og:image`).

### How our renders look

| What | How |
|---|---|
| Camera for `robots/` | 80 mm lens, from the robot's front, 50° to its right and 16° above; the whole robot with some air |
| Camera for `line-up/` | no perspective, 52° and 9°, 640 pixels a metre for all; three times that for robots smaller than 0.3 m |
| Light | a large soft one at the front, a weaker cool one at the right, one from behind; a pale blue room; Khronos PBR Neutral for the colours |
| Printed parts | one orange, `#ff660f`, on robots that people print at home |
| A robot sold finished | its maker's colours. Black becomes dark grey, or its shape is lost |
| Shadow | on a floor that is not seen, faded out before the edge of the picture |

**A maker's picture of a robot** shows the whole robot on a plain background and is made ready like a product picture, as below. One with a
scene in it fills the tile.

### Components, lab tools and programs

| What | Its picture |
|---|---|
| A component, a lab tool | the product alone and whole, seen a little from the side, as its maker or a shop shows it |
| A folder of either | its best known model |
| A set of lab tools | its tools side by side, put together by the builder |
| A program: a page of Software, an entry of the AI toolbox | the program at work: one still picture from its README or its documentation, never a film. Otherwise our own screenshot, if the program is on the PC already, with a public example and never a project of ours. Otherwise its logo |
| A job in Build with AI | a real result made from a public example: the part, the board, the drawing sheet, the simulation |

**The picture comes with the row.** Whoever writes or checks a row has the product's page open and takes the picture in the same visit. So
only the 109 rows of today need jobs of their own. This rule also goes into sections 4 to 6 of the
[restructure plan](robotics-wiki-restructure.md), into `docs/frontmatter.md` and into `.claude/commands/ingest.md`.

**Where to look, in this order:**

1. The maker's product page: its whole gallery, not only the first picture.
2. The maker's documents. Those of Espressif and ODrive have good pictures.
3. The shop in the row's price, then another shop with the same model.
4. An open 3D model, rendered like a robot.
5. Our own drawing. Where nothing fits: `how: none`, and the outline of its kind.

**Making them alike.** `product-pictures/prepare.py` in the mockup's folder is tested and may be copied into `tools/pictures/`. It turns a
bright wall white, cuts the product out of a dark one, puts it in the middle of a square, and lays all of them on one sheet. On the site the
tile gets `isolation: isolate` and the picture `mix-blend-mode: multiply`, so the white takes the colour of the tile. For the move from card to
page `::view-transition-group()` needs the same `multiply`, or a white square flies along. With `width` and `height` in the HTML, the picture
needs `height: auto`.

**Look at the sheet before a picture is kept:** about 30 products fit on one. Take another picture when it shows another or an older model,
an advert, a name across the product, its box, several products, only a part, or a torn edge. `SMALL` means fewer than 400 px: too soft.

**Its true size.** Each picture fills its square, so a chip looks as large as a printer. That is why the size of a row, `size_mm`, is drawn to
scale beside a bank card (85.6 × 54 mm) under the picture. 16 of the 109 rows have one: fill it in where the product's page names it.

**Tried on 2026-12-24** with 26 products from 21 sites, and with the READMEs of 17 programs:

| Found | So |
|---|---|
| 23 products came out well, three of them cut out of a dark wall. The middle one weighs 15 KB, the heaviest 42 KB | the limit of 50 KB is wide enough |
| Three need another picture: an advert on one, the maker's name across the second, black on black in the third. For two others the second picture of the gallery was the better one | nothing is kept unseen |
| The address in the page's `og:image` was the right picture at Adafruit, DFRobot, Pololu, REV, Seeed and SparkFun, but a logo or a general picture at Stereolabs, RealSense and Luxonis | a hint, no more |
| Some Shopify shops (ROBOTIS, ODrive, Orbbec, Unitree) answered a script with 429; DigiKey, raspberrypi.com, Prusa, KNIPEX and Nordic with 403 | the first in the browser, one page at a time, as for their prices; for the others the maker's documents or another shop |
| 7 of the 17 programs show themselves at work in their README, 7 only a logo or a banner, 3 nothing (judged by file names) | then their documentation |

### How they are made

By hand, never on GitHub. Renders need MuJoCo (from uv) and Blender, product pictures only Pillow and numpy. `tools/pictures/` gets the
scripts, and `tools/pictures/models.yaml` says for each robot the source, its commit, the file, the pose and the colours. Models and
original pictures are fetched into `vendor/`, which git leaves out.

The mockup's folder `how-made/` shows the method: load a robot in MuJoCo, pose it, write its triangles by colour, render them in Blender, fade
the shadow. **Its files hold paths of one PC and names that do not belong here. Write the scripts anew, and copy none of them.**

Traps already met:

- MuJoCo reads a URDF only after its `package://` paths are made real, and drops its visual shapes without `discardvisual="false"`.
- MuJoCo refuses an STL of more than 200,000 triangles: lighten it in Blender first.
- Join the vertices of a CAD mesh before taking triangles away, or it tears.
- A see-through picture with a tile as its CSS `background` turns grey as a whole under an outline filter: give the tile to its parent.
- In a grid, `1fr` grows with a long name: write `minmax(0, 1fr)`.
- A browser tab in the background stops its clock. A screenshot from there shows robots half lit, which is no fault of the page.

## 6. The robot that moves

On the page of a robot with a model, the picture becomes a 3D stage: drag to turn it, and a slider for each joint. The mockup has it for the
SO-101, with the joints and limits of the maker's model.

- **The picture comes first.** The 3D parts load when the stage is in view and the page is idle, then take its place. When they fail, the
  picture stays.
- **Weight:** three.js is about 160 KB on the wire, the SO-101 about 520 KB. No other page loads them.
- **Sliders for up to eight joints.** A robot with more can only be turned.
- **First ten:** SO-101, SO-ARM 102, Koch v1.1, ViperX 300 S, Franka Panda, Unitree Go2, Unitree G1, Crazyflie, LEAP Hand, TidyBot. A model
  is put into the repository only when its licence lets it be passed on; `credits.yaml` holds that licence too.
- **On the page of a component the photo stays,** because it shows more than the shape. A button beside it changes to 3D, and nothing of the 3D
  parts loads before that. Where several models have a shape, their names choose one. Under it stand the CAD file, how sure its measures are, and
  that nobody held it against the real part: [how one is made](../tools/pictures/README.md#a-components-3d-model).
- **The CAD file, the holes and the heights** stand on the page of a component under its models, as a list that a phone shows whole and that needs no
  script. The same for all components, with a field to filter it, is `wiki/components/cad/`: [the fields](frontmatter.md#the-cad-file-and-the-holes-of-a-component).

## 7. How it is built

Still Python alone: `tools/build_site.py` writes every page, and the two workflows on GitHub stay as they are. No npm and no framework. Pillow
is new, for the small copies.

```
tools/site/
├─ page.html, home.html, hardware.html, learn.html, robots.html, 404.html and more
├─ style.css      colours, type and every part
├─ site.js        bar, search, copy, sort, filters, compare
├─ arm.js         the 3D stage, loaded only where there is a model
├─ front.yaml     the words, names and pictures of the front page and of Hardware
├─ fonts/         mona-sans.woff2 and its licence
└─ three/         three.js as one file, its licence, and the command that made it
```

- **Nothing comes from another server:** no font, no script, no cookie. Since 2026-12-26 `site.js` tells GoatCounter which page was opened, so that
  one sees which pages help: its address and title and where the visitor came from, and nothing on who it was. What a reader writes in the
  box at the foot of a page goes to jewelnath.dev, with the page's address and title.
- **Font:** from the variable files of [github/mona-sans](https://github.com/github/mona-sans) 2.0.27, cut down to Latin letters and the signs the
  pages use (such as ², °, µ, Ω, ×, ≤), at most 120 KB. `font-display: swap`, with a system font of the same width behind it.
- **three.js:** one fixed release, bundled once by hand with only the parts the stage needs.
- **From page to page:** `@view-transition { navigation: auto }`, and a name for the picture that was clicked. A browser that cannot do it just
  opens the page.
- **Links to makers** have `rel="noopener"` but not `noreferrer`, so a maker can see that visitors come from the wiki. There are no paid links.

| Budget | At most |
|---|---|
| Front page before scrolling, everything together | 600 KB |
| `style.css` and `site.js` | 40 KB each |
| Largest picture seen, on a phone in Lighthouse | 2.5 s |
| Things that jump while loading (CLS) | 0.05 |
| `pictures/` as a whole, since the plugin brings it along | 100 MB, raised from 30 on 2026-12-29 for the parts of the research list and models in 3D |

## 8. From the mockup to the site

| In the mockup | In the site |
|---|---|
| One page that draws the others with a script (`#/robots`) | real pages, written by the builder, at today's addresses |
| `shared/site.js` writes the cards, facts and windows | the builder writes cards and facts; the script only filters, compares and searches |
| `shared/data.js` | the pages' headers, `words.yaml`, `models.yaml` |
| Font from Google | the font file in `tools/site/fonts/` |
| `shared/arm.js` holds the model as text | `pictures/3d/so-101.glb` and `.json` |
| `line-up/style.css` | the base of the new `style.css`: keep its values and its parts |
| The text of the SO-101's page, written by hand as a sample | the page's own Markdown |
| `product-pictures/` | `prepare.py` in `tools/pictures/`; `img/` and `credits.yaml` in `pictures/`; `index.html` shows the look |
| The black bar that switches mockups, `scan/`, `workbench/`, `clouds.js` | not used |

## 9. Steps

Each step ends with `uv run tools/build_index.py`, `uv run tools/lint.py` and `uv run tools/build_site.py` without an error, a look at the result
in a browser at 1440, 960 and 375 px, and a commit.

**When:** after step 3 of the restructure, because the lists of components need its rows. Its steps 4 to 10 then go on in the new look. A row
of W7 whose content comes from a later step of the restructure waits for that step.

| # | What | Done when | State |
|---|---|---|---|
| W0 | This file into `docs/`, a row for it in the roadmap of `docs/plan.md` | the lint has 0 errors | 2026-12-24, with the commit that added this file |
| W1 | **The frame of every page:** font, colours, bar and panel, phone menu, foot; pages of text with tables, code, source chips, contents, facts | no page is dark green, and each can be read and left without a script | 2026-12-24, `5a020e3`, `a837250` and `2f78fab` |
| W2 | **Pictures, the base:** folder, credits, their lint, small copies and link pictures; the pictures of [Appendix C](#appendix-c-the-pictures-of-the-mockup); outlines for the rest. **Then product pictures:** the script, and the 37 motors as the first folder | the lint refuses a picture without a credit, and each motor has a picture, a `same_as` or a `none` | 2026-12-24, `03c571b`, `18e3fde` and `709a8bd` |
| W3 | **List of robots:** cards, filters, address, table, compare | all robots are in the page without a script, and old addresses still filter | 2026-12-24, `1809b8d` |
| W4 | **A robot's page:** head, buttons, facts, sources, similar robots; the field `links.shop` in schema, template and `docs/frontmatter.md` | ten pages of different kinds looked at, long names and empty fields among them | 2026-12-24, `01b1ea3` |
| W5 | **Front page,** and About and use | the row fits at 1440 px and moves on a phone; every sentence of the README is on the site | 2026-12-24, `cc065a5` |
| W6 | **Search window** | the ten questions of section 10 find their page | 2026-12-24, `c6adc7a` |
| W7 | **The other sections:** one component folder (the motors with their pictures), one component, one guide, one skill and one job as examples, shown to the owner; then all of them | the owner said yes to the examples | done 2026-12-24, `d6c9a89` and `9dee59f`; the owner said yes the same day. Lab tools, sets and the toolbox get their pages with steps 5 and 8 of the restructure |
| W8 | **3D stage:** the SO-101, then the other nine | each is under 600 KB, turns on a phone, and the page works without it | 2026-12-24, `fa584f6` and `b128a07`. A real phone has not been tried |
| W9 | **All checks** of section 10, and what they find is fixed | the table there is filled in | 2026-12-24, `d87fe38`. The owner checks Firefox and Safari later; Lighthouse's own performance score was not to be had here |
| W10 | **Pictures for all,** about ten robots or thirty products a job: robots with a price first, cheap ones before dear ones; then the other 72 components; then the other robots. New components, lab tools and programs get theirs with their rows, in steps 5 and 7 to 9 of the restructure. `links.shop` is filled on the way | no outline is left where a picture can be had, and each `none` says why | 2026-12-24, `f3d5ac0` to `3cb913d`: 102 of 103 robots, 108 of 109 components, the four jobs. New rows bring theirs |

**The site is published by a push to `main`, so that needs the owner's word.** Until then `uv run tools/build_site.py --serve` shows it on the
PC.

### Decisions made on the way

| Date | Decision |
|---|---|
| 2026-12-24 | The font comes from the tag 2.0.27 as the Google version of the variable file, because the release's own file draws some letters differently from the mockup. Its licence keeps the name "Mona" for the unchanged font, so the cut-down one is called "Wiki Sans". It has no Ω: a system font draws that sign |
| 2026-12-24 | The border of a field is `--muted`: the mockup's lighter grey has too little contrast for a control |
| 2026-12-24 | The panel's content is one small file, `panel.html`, which a page fetches when somebody first points at the bar. So no page carries a copy |
| 2026-12-24 | A row of the panel has the names of the wiki's own groups. The lists of Software, Robot Learning and Skills got a heading for each group, so that the panel can lead there |
| 2026-12-24 | A maker's logo, name or web address at the edge of a photo is never cut off. A name across the product is a reason to take another photo |
| 2026-12-24 | A render of a robot comes from `tools/pictures/render_robots.py`, about ten seconds each. It reads MJCF, URDF and STEP; xacro, DAE meshes and pictures laid on a mesh were added in W10 |
| 2026-12-24 | In the list, "to build" means that the robot has a `build.difficulty`, or that its cost is that of a kit or of parts. "Build at most" shows that level and every easier one |
| 2026-12-24 | The outline of a type is the grey silhouette of its best known robot that has a picture, as in the mockup. A drawn shape stands in where there is none |
| 2026-12-24 | "Where to buy" was filled for 16 robots whose price came from their shop's page. W10 fills the others. The links and the full licence stand under the buttons, not in the strip of facts |
| 2026-12-24 | On the front page the slider is as wide as the screen and the row moves under it, because in the mockup it moves away under the finger. It goes from $30 to $400,000, so that its right end holds all robots with a price |
| 2026-12-24 | Before scrolling the front page weighs 597 of its 600 KB. Whoever adds a robot to `line-up.yaml` checks the weight again |
| 2026-12-24 | The ranking of the search is no longer exactly the old one, because "dog", "humanoid" and "cheap arm" found the wrong pages. Sections, types and kinds are results of their own, and `tools/site/related-words.yaml` holds words that mean the same. `tools/site/search_test.py` asks 30 questions; it needs Node, the build does not |
| 2026-12-24 | Models share a card when they have the same picture, page, maker and kind. The card names the lowest price and the number of versions |
| 2026-12-24 | The button is "Where to buy" only when the row's price is from the maker or a shop. Otherwise it says "Where the price is from" |
| 2026-12-24 | The guides stand in three groups, which their own headers decide: Robots and components, Software and learning, Making, buying and selling (`tools/site/guide-groups.yaml`) |
| 2026-12-24 | The four jobs of Build with AI borrow drawn pictures until each has one of a real result. `pictures/sections/<job>.webp` takes the place as soon as it exists |
| 2026-12-24 | To look at again in W10: the Go2's silver-grey was set from memory, because Unitree's site refuses this address. Better photos are wanted for `adafruit-n20-encoder-4638`, `adafruit-standard-servo-1142`, `towerpro-sg92r` and `waveshare-ddsm115` |
| 2026-12-24 | The 3D stage shows the robot from the side and in the light of our renders, not those of the mockup, so that it takes the picture's place without a jump. It therefore casts two soft shadows, where the mockup has one |
| 2026-12-24 | The camera of the stage steps back when a stretched arm would leave it. The mockup had a fixed distance |
| 2026-12-24 | A 3D model has a third file, `pictures/3d/<page>.txt`: its source, what was changed, and the text of its licence, which most licences ask for. The line under the stage links to it |
| 2026-12-24 | Only models under Apache-2.0, MIT, BSD, CC BY 4.0 or CERN-OHL-P are put into the repository (`tools/schema.yaml`). Another licence is read and added first |
| 2026-12-24 | The 3D files are not compressed: no decoder is needed, and at 600 KB the SO-101 looks like the full model |
| 2026-12-24 | The sliders of the joints have the darker track of the site's other sliders, for contrast |
| 2026-12-24 | Before triangles are taken away from a 3D model, those that nobody can see go: the inside of motors and housings. The LEAP Hand needs that to look right under 600 KB |
| 2026-12-24 | Where a page is about several versions, the line under the picture names the one that is shown (`shows` in `credits.yaml`). The 3D model of TidyBot is that of 2023: there is none of the open base of TidyBot++ in MuJoCo Menagerie |
| 2026-12-24 | Not every open model is made by the maker of the robot: the line under the picture then says "an open model by" and the name |
| 2026-12-24 | The render of the Crazyflie's open model takes the place of our drawing, on the front page too |
| 2026-12-24 | The widths at which the page changes are in em, 73.75em for 1180 px: who sets larger letters in the browser gets the layout for a narrow screen |
| 2026-12-24 | The small copies of see-through pictures keep their shadow at `alpha_quality=80`, at most 2 of 255 steps off. With it, and counted as GitHub Pages sends it, the front page weighs 458 KB before scrolling. The 597 KB above were counted without compression |
| 2026-12-24 | When a ninth section comes, the bar moves closer together below 1440 px and leaves out the sign "/", so that it fits from 1180 px on |
| 2026-12-24 | The front page keeps its amount for whoever opens a robot and comes back |
| 2026-12-24 | A robot printed at home has its maker's colours when the maker's photos show them clearly, and the wiki's orange when they do not |
| 2026-12-24 | A picture laid on a mesh is drawn as it is, at most 1024 pixels wide, and `tint` in `models.yaml` changes its colour. In a 3D model for a page such a mesh still has one plain colour |
| 2026-12-24 | A model that leaves out parts of the robot may be drawn when the line under the picture names them (`shows`), as for XLeRobot-Pro and MOSS |
| 2026-12-24 | Haller has no picture: its mobile base is not built, the model of it is boxes and cylinders, and its build guide says that photos are still to come |
| 2026-12-24 | The four jobs of Build with AI have real results now: an SO-101 that lifts a block in MuJoCo, the board of a moteus x1, and the upper arm of the SO-101 as a part and as a drawing. Nothing on the site uses the drawn `sections/board`, `lidar`, `meter` and `printer` any more |
| 2026-12-24 | The AI toolbox is a page of its own with cards and a table, like a folder of components, and Build with AI leads to it with a link for each job. A result in the search leads to the tool's card. The four jobs stand in the search under their names in the bar, such as PCB Design |
| 2026-12-24 | The three pages of a job are held together by a row of links under the head's text: Short answer, Steps, Tests, in the look of the filters. The picture and the line of facts stand on the first page only. The panel shows a job once; the search shows its three pages as PCB Design, PCB Design: Steps and PCB Design: Tests |
| 2026-12-24 | The warning of a tool stands on its card and in the table with a triangle and the word "Care", on the colour of the traps |
| 2026-12-24 | Stack-chan and OpenBot have their makers' pictures. In the line-up a maker's picture may stand when it is seen straight from the front or the side and one of its measures is published: that gives its scale |
| 2026-12-25 | Lab Tools is built with the code of the components: the same tiles, cards, table and pages. A card says the level above the name and "Take it when" below; the list has a filter for the level in place of "most used" |
| 2026-12-25 | A set shows one level at a time, chosen with three round buttons that need no script. Its tile has the pictures of its tools side by side, one for each tool. In the panel and the search it stands before the folders, with its lowest sum |
| 2026-12-25 | Products on a dark wall are cut out with a segmentation model (rembg, model isnet-general-use) before `prepare.py`: that leaves no ragged shadow |
| 2026-12-29 | **The front page has no slider any more,** by the owner's decision. Many visitors did not understand "What robot can you get for $1,000?", took the wiki for a list of robots, and said that there is much in it but that one cannot find it. The slider over the list of robots stays |
| 2026-12-29 | **A group in the bar is a link again,** with a page that shows what is inside. This takes back the decision of step E2, under which a click only opened a panel |
| 2026-12-29 | Where a section has the name of its group (Robots, Build with AI, Software), the group leads there and no second page of that name exists. Applications moved from Robots to Learn |
| 2026-12-29 | The three examples of "Every number says how sure it is" left the front page. What the marks mean stands on About and use |
| 2026-12-29 | In the search a component counts a little more than another page that fits as well: who types "jetson" gets the computer before the programs for it |
| 2026-12-29 | BlueBoat stands for the water robots, because the photo of the BlueROV2 has the sea behind it |

## 10. Checks

| Check | Must be | Found |
|---|---|---|
| Lint, and links inside the site | 0 errors, 0 broken | 2026-12-24: 0 errors, 0 warnings; 481 pages, 0 broken links |
| Next to the mockup, at 1440, 960 and 375 px: front page, list, SO-101 | the same look; what differs is in this plan | 2026-12-24: the same look, side by side at the three widths. What differs is in this plan or comes from the wiki's own words and numbers |
| Nothing wider than the screen at 375 px, on one page of each kind | true | 2026-12-24: true on 20 pages at 375 px, and at 320 px. At 320 px the button "Menu" ran into the margin: fixed |
| Keyboard alone: bar, panel, search, filters, compare, slider, 3D sliders | all reached, the ring is seen, Esc closes | 2026-12-24: all reached with real key presses, in an order that makes sense; Esc closes, and the focus goes back to its button. The search field shows its caret instead of a ring. The button "Compare" came only after all 103 cards: fixed, it now follows the ticked box |
| Script switched off: front page, list, a robot, a component folder, a set | all content is there | 2026-12-24: all content is there on 20 pages, at 1440 and 375 px, with no control that does nothing. The line-up starts at its cheap end. There is no set yet |
| "Reduce motion" on | nothing moves by itself | 2026-12-24: true: two pictures taken 1.5 s apart are the same on five pages, two with a 3D stage |
| Zoom 200% | nothing is cut off or covered | 2026-12-24: nothing is cut off on 20 pages. Letters of 200% in the browser's settings pushed the bar out of the screen: fixed, and tried from 360 to 1440 px. High-contrast colours hid slider tracks and what is chosen: fixed |
| Lighthouse for phones: front page, list, SO-101, a guide, a component folder | performance 90, accessibility 95, best practices 95, SEO 95 or more | 2026-12-24: accessibility, best practices and SEO 100 on all five, after two fixes: the search button had no name on a phone, and the source chips in tables were too small for a finger. **No performance score:** the Lighthouse at hand does not give one. Measured instead in Chromium, with the network and processor of its slow phone (1.5 Mbit/s, 4 times slower) and files compressed as on GitHub Pages, the middle of 3 to 5 runs: largest picture or text after 1.9 to 2.1 s, blocked for 3 to 151 ms, CLS at most 0.02. By Lighthouse's formula without its speed index that is 96 to 98, a computed figure |
| The budgets of section 7 | kept | 2026-12-24: front page before scrolling 458 KB on a computer and 405 KB on a phone, compressed as on GitHub Pages; `style.css` 35 KB, `site.js` 21 KB; largest picture or text 2.4 s at the slowest run; CLS 0.02; `pictures/` 7.6 MB; font 66 KB; heaviest 3D model 598 KB |
| Old addresses: every line of `tools/moved.yaml`, `?max=1000&build=1` | lead to the right page | 2026-12-24: all 144 lines lead to their page, in a browser; `?max=1000&build=1` shows 25 of 103 robots with both filters on |
| Search: so101, dog, desk pet, lidar, esp32, kicad, ddsm115, humanoid, nav2, cheap arm | the right page is among the first three | 2026-12-24: all ten, and 30 of 30 in `search_test.py` |
| Firefox and Safari's engine | the same content; motion may be missing | left out on 2026-12-24 by the owner's decision; the owner checks it later |
| Each picture | shows the robot, component, tool or program that its page or row names, and its link works | 2026-12-24: all 92 looked at beside their names: each shows what it names. 205 of 212 links open. Seven could not be checked, because the sites refuse: two at RobotShop, three at Unitree, two papers at IEEE |

## 11. Not now

- A dark look. The pictures would need a second wall and a second light.
- Accounts, comments, votes and a count of visitors.
- Prices that renew themselves. They are checked by hand, as the restructure says.
- A 3D model for every robot. Ten show if visitors use it.
- Other languages.

## Appendix A: models in MuJoCo Menagerie

[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) at `0b8773a` (2026-12-22) has a model for 35 of the robots. Licences as its
README lists them; each folder has its own `LICENSE`. Fetch only the folders needed, with a sparse checkout: all 35 are 812 MB.

| Page | Folder | Licence | MB |
|---|---|---|---|
| aero-hand-open | `tetheria_aero_hand_open` | Apache-2.0 | 9 |
| agilex-piper | `agilex_piper` | MIT | 35 |
| allegro-hand | `wonik_allegro`, which is the V3: the picture is made from Wonik's own model of the V4 | BSD-2-Clause | 3 |
| aloha | `aloha` | BSD-3-Clause | 20 |
| anymal | `anybotics_anymal_c` | BSD-3-Clause | 18 |
| booster-t1 | `booster_t1` | Apache-2.0 | 11 |
| boston-dynamics-spot | `boston_dynamics_spot` | BSD-3-Clause | 55 |
| cassie | `agility_cassie` | MIT | 8 |
| crazyflie | `bitcraze_crazyflie_2` | MIT | 2 |
| franka-panda | `franka_emika_panda` | Apache-2.0 | 37 |
| google-robot | `google_robot` | Apache-2.0 | 7 |
| hello-robot-stretch | `hello_robot_stretch_3` | Apache-2.0 | 80 |
| interbotix-x-series-arms | `trossen_vx300s` | BSD-3-Clause | 3 |
| kinova-gen3 | `kinova_gen3` | BSD-3-Clause | 7 |
| koch-v1-1 | `low_cost_robot_arm` | Apache-2.0 | 7 |
| kuka-lbr-iiwa | `kuka_iiwa_14` | BSD-3-Clause | 7 |
| leap-hand | `leap_hand` | MIT | 16 |
| pal-talos | `pal_talos` | Apache-2.0 | 10 |
| reference-lift-column-robots | `rainbow_robotics_rby1` | Apache-2.0 | 127 |
| robot-soccer-kit | `robot_soccer_kit` | MIT | 7 |
| robotiq-2f-85 | `robotiq_2f85` | BSD-2-Clause | 4 |
| robotis-op3 | `robotis_op3` | Apache-2.0 | 49 |
| sawyer | `rethink_robotics_sawyer` | Apache-2.0 | 32 |
| shadow-dexterous-hand | `shadow_hand` | Apache-2.0 | 5 |
| so-101 | `robotstudio_so101` | Apache-2.0 | 19 |
| tiago | `pal_tiago` | Apache-2.0 | 6 |
| tidybot | `stanford_tidybot` | MIT | 11 |
| toddlerbot | `toddlerbot_2xc` | MIT | 68 |
| ufactory-xarm | `ufactory_xarm7` | BSD-3-Clause | 6 |
| umi-gripper | `umi_gripper` | MIT | 2 |
| unitree-a1 | `unitree_a1` | BSD-3-Clause | 21 |
| unitree-g1 | `unitree_g1` | BSD-3-Clause | 40 |
| unitree-go2 | `unitree_go2` | BSD-3-Clause | 31 |
| unitree-h1 | `unitree_h1` | BSD-3-Clause | 17 |
| universal-robots | `universal_robots_ur5e` | BSD-3-Clause | 33 |

## Appendix B: the other 68 robots

Sorted by what their pages say about a model on 2026-12-24. No model was opened for this list: a child looks at each one's source first, and
moves a robot to another row when its model is only a part of the robot.

| Way | Robots |
|---|---|
| Render the model in the robot's own repository, or one its page names (38) | alohamini, am-arm200, angellm-thor, baxter, bcn3d-moveo, berkeley-humanoid-lite, boston-dynamics-atlas, clearpath-robots, fastbot, fourier-gr-1, haller, icub, jpl-open-source-rover, kayra, lekiwi, locobot, mabel, mini-cheetah, nori-a3, odri-solo, ohho-omnibot, open-duck-mini, openamrobot, openmanipulator-x, petoi-nybble-bittle, poppy-humanoid, pr2, pupper-v3, reachy, robonine-parallel-gripper, robotis-ai-worker, sesame, so-arm-102, stack-chan, turtlebot3, upkie, xlerobot, xlerobot-pro |
| Render its CAD files (2) | electronbot, openbot |
| Render, and keep the model's non-commercial terms in the credit (7) | aharobot, fetch, inmoov, microban, moss, nanosaur, reachy-mini |
| Take the maker's picture (21) | agibot-x1, agility-digit, anki-vector, autorally, blossom, cmu-pixel, coglet, f1tenth, jibo, kuka-youbot, makerspet, mobile-aloha, nao, pepper, rosmo, ruka, stanford-doggo, trifinger, turtlebot, yahboom-microros-cars, yor |

Looked at on 2026-12-24 and moved to the maker's picture: the model of ruka has no forearm, where its servos are, the files of blossom are clips and flat plates, those of rosmo only the circuit board,
the model of coglet has no eyes, and that of makerspet is cylinders and a dome.
The model of f1tenth is a box and cylinders, that of trifinger has no frame, so its fingers would hang in the air, and the CAD of stanford-doggo
is only behind a link to Autodesk. The model of turtlebot can be rendered later: its base is in `iRobotEducation/create3_sim`, and the
loader reads DAE meshes since 2026-12-24. The model of autorally is a plain shell with a picture laid on it, which the loader reads since 2026-12-24, and that of yor an earlier robot
with a bare frame and other wheels. The model of kuka-youbot has plain spheres for its mecanum wheels. The only whole model for mobile-aloha is
AgileX's, and it shows a later version with other arms.

The models of agibot-x1 and kayra have only the legs. AgiBot also publishes the CAD of the whole robot, but without a licence, so agibot-x1 has the maker's
picture; of kayra no photo of the whole robot was found, so its picture shows the legs and says so. The models of agility-digit are of Digit 3, all white: one has a head and hands that are not Digit's, the others have no licence. The meshes of NAO and Pepper are CC BY-NC-ND,
which allows no pictures made from them.

## Appendix C: the pictures of the mockup

They lie in the mockup's `shared/img/`: `card-<page>.webp` for `pictures/robots/`, `line-<page>.webp` for `pictures/line-up/`, with their measures
in `window.LINE` of `shared/data.js`.

| Picture | How it was made | Do |
|---|---|---|
| so-101 | MuJoCo Menagerie, `robotstudio_so101` at `370c439`, Apache-2.0 | take it |
| so-arm-102 | [SO-ARM102](https://github.com/roboninecom/SO-ARM102) at `c5acaa5`, `simulation/`, CC BY 4.0 | take it |
| fastbot | [fastbot](https://github.com/legalaspro/fastbot) at `a9e9f64`, MIT | take it |
| mabel | [open_mabel](https://github.com/robotmabel/open_mabel) at `2f9229f`, `mabel_full.xml`; its notices name CERN-OHL-S-2.0 for the arms, CC BY 4.0 for the hands | take it |
| unitree-g1 | a copy of the Menagerie's model | make it again from the Menagerie |
| unitree-go2 | the older Go1, all in one grey | make it again from the Go2's own model |
| robonine-parallel-gripper | a community version with long fingers, for lifting glass slides | make it again from `models/` in [its repository](https://github.com/roboninecom/SO-ARM100-101-102-Parallel-Gripper) |
| lekiwi, xlerobot, turtlebot3, crazyflie, stack-chan, openbot, upkie | drawn from plain shapes; the first two carried the SO-101's real arm | replaced by a render of the model on 2026-12-24, but for stack-chan and openbot |
| servo | the STS3215 out of the SO-101's folder, Apache-2.0 | take it as `components/feetech-sts3215-12v` |
| lidar, board, meter, printer | drawn from plain shapes, no real product | take them as `drawn`, for the sections |
| 20 components in `product-pictures/img/` | makers' and shops' pictures, made alike; `credits.yaml` beside them says where each is from | take them with their entries. Replace `towerpro-sg90`, which has its maker's name across it, and `raspberry-pi-5-8gb`, which is small |
