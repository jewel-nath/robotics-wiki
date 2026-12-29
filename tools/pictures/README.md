# Pictures

Scripts for the pictures in [pictures/](../../pictures/credits.yaml). They run by hand, never on GitHub.

| File | Does |
|---|---|
| [render_robots.py](render_robots.py) | The one command for a robot's pictures: fetch, pose, photograph, and lay all of them on one sheet |
| [make_3d.py](make_3d.py) | The one command for the 3D model that a robot's page shows |
| [make_parts.py](make_parts.py) | The one command for the 3D models that a component's page shows beside the photo |
| [parts.yaml](parts.yaml) | Which components have such a model, and which part of an open library each one is |
| [models.yaml](models.yaml) | For each robot: the repository and commit, the file, the licence, the pose and the colours. Its top explains the fields |
| [fetch_model.py](fetch_model.py) | Fetches only the folders needed into `vendor/models/<page>/`, and stops when the licence file does not say the licence |
| [load_model.py](load_model.py) | Loads MJCF, URDF (its meshes may be DAE), xacro or STEP, poses it, and gives what is seen of it: the triangles by colour, or part by part |
| [blender_studio.py](blender_studio.py) | The studio in Blender: lights, the two cameras, the floor that only shows the shadow |
| [blender_lighten.py](blender_lighten.py) | Takes triangles away in Blender, in steps, and measures how far each step is from the full shape |
| [prepare.py](prepare.py) | Makes product pictures of many makers look alike, and with `--programs` gives those of programs their size |
| [simulate.py](simulate.py) | Lets the SO-101 pick up a block in MuJoCo, for the picture of Simulation |
| [draw_part.py](draw_part.py) | Draws the sheet of a printed part, for the picture of 2D drawings |
| [finish_section.py](finish_section.py) | Makes that sheet, or a render of a circuit board, ready for `pictures/sections/` |

## A robot's pictures

You need [uv](https://docs.astral.sh/uv/), git and [Blender](https://www.blender.org/download/) (tested with 5.3.1). Say where Blender is with
`--blender` or the variable `BLENDER`.

1. Describe the robot in `models.yaml`, under the name of its page. Read the licence in the repository first.
2. Make its pictures. Several names at once are fine:

   ```bash
   uv run tools/pictures/render_robots.py unitree-go2 unitree-g1
   ```

3. **Look at `vendor/pictures/robots/sheet.webp`.** Is the robot whole? Does a part float or miss? Does it stand on its feet, with its front to
   the right? Are the colours those of the maker? Change `models.yaml` and make it again until it is.
4. Put them into `pictures/`, with their measures and credits. This makes nothing again:

   ```bash
   uv run tools/pictures/render_robots.py unitree-go2 unitree-g1 --keep
   ```

5. Is it the best known robot of its type? Then name it in [tiles.yaml](../site/tiles.yaml). Run the lint.

Blender needs 10 to 12 seconds a robot for both pictures, with 64 samples on a processor alone (measured on 2026-12-24 with four robots).
Fetching and loading take 5 to 20 seconds the first time.

## A robot without a whole open model

Take the maker's picture, from the maker's own page. Save it as `vendor/pictures/makers/<page>.jpg` and make it ready, 720 x 720 on white:

```bash
uv run tools/pictures/prepare.py vendor/pictures/makers vendor/pictures/makers-done --robots
```

Look at `sheet.webp` there, copy the picture to `pictures/robots/` and write its entry in `credits.yaml`. A picture with a scene in it needs its robot
cut out first. It gets no line-up picture, because its scale is not known.

## A robot's 3D model

The robot's page then shows the model in place of the picture, from the same side and in the same light: [arm.js](../site/arm.js).

1. The robot is in `models.yaml` and its picture is made, because both use the same pose and colours.
2. **May the model be passed on?** The script stops when its licence is not among `models` in [schema.yaml](../schema.yaml). Read the licence of
   the meshes too: it can differ from that of the code.
3. Add two lines to the robot in `models.yaml`:

   ```yaml
   joints: {shoulder_pan: Turn, shoulder_lift: Shoulder}  # a slider for each, at most eight, with a word that everybody knows
   sway: {shoulder_pan: 0.32}  # how far it moves to each side until somebody touches it, in radians or metres
   ```

   Without `joints` each joint gets a slider with its name from the model. A robot with more than eight joints then gets none: it can only
   be turned, and it turns slowly by itself.
4. Make it. This takes from ten seconds to three minutes a robot, the longest for one with
   many small parts:

   ```bash
   uv run tools/pictures/make_3d.py so-101
   ```

   It writes `pictures/3d/<page>.glb`, `.json` and `.txt` with the text of the licence, and the entry in `credits.yaml`.
5. **Build the site and look at the page.** Turn the robot all round. Do holes, edges and round parts look as in the picture? Move each slider
   to both ends. Does the right part move, and the right way?
6. Run the lint.

The weight stays under 600 KB for `.glb` and `.json` together. First the triangles go that nobody can see, such as the inside of a motor. Then
the shape that is the furthest from its full form gets more triangles first,
until no more fit. The last words of the printed line say how far off the worst shape is, for 99 of 100 of its vertices. The SO-101 keeps
36,066 of 323,108 triangles and is at most 0.05 mm off.

- **A hole with four corners may be the maker's own.** The small holes of the SO-101 are like that in the full model too.
- **A shape that stands in several places is in the file once.** So five equal motors weigh as much as one.
- **A joint that the model couples to another one** (`equality/joint`), such as the second finger of a gripper, moves with it and gets no slider
  of its own. Name the one that should have the slider in `joints`. A linkage closed by `equality/connect` stands still under the sliders.
- **A robot of parts from several makers** needs all their licences: `licence: MIT AND BSD-3-Clause`, and a list of files in `licence_file`.

## A component's 3D model

On the page of a component the photo comes first. A button beside it shows the part in 3D, with the CAD file under it. The shapes come from the
[Electronic Parts 3D Library](https://github.com/sin1n24/electronic-parts-3d) of sin1's studio, 435 parts, at the commit in [parts.yaml](parts.yaml).

1. **Find the part** in the library's [catalogue](https://sin1.studio/electronic-parts-3d/en/). Its name is the end of the address: `sg90`, or
   `ada_2652` for number 2652 of Adafruit.
2. **Is it exactly the one in our row?** Same maker, number and version. A chip is not a board with that chip, and an HC-SR04 of one maker is not
   that of another. Leave out what the catalogue calls "Accuracy C": its measures are guessed.
3. Add one line to `parts` in `parts.yaml`, and make it. That takes five to twenty seconds and needs no Blender:

   ```bash
   uv run tools/pictures/make_parts.py adafruit-bme280-2652
   ```

   It writes `pictures/3d/<row>.glb`, `.json` and `.txt` with the text of the licence, and the entry in `credits.yaml`.
4. **Compare the two sizes that it prints,** and read on the maker's page what was changed since: Adafruit now solders a terminal block to boards
   that are drawn without one. Such a thing goes into `note`, which stands under the shape. A part of another size is another version: leave it out.
5. Is it a board? `uv run tools/measure_cad.py adafruit-bme280-2652` prints its holes and heights from the CAD file; with `--keep` they go into its row
   ([the fields](../../docs/frontmatter.md#the-cad-file-and-the-holes-of-a-component)).
6. Run `uv run tools/build_index.py`, which puts the model into `NOTICE`. Build the site with `uv run tools/build_site.py`, look at the page from all
   sides, and run `uv run tools/lint.py`.

- **Another folder of the library** gets its entry under `folders`, after you have read its licence. M5Stack is MIT and Waveshare Apache-2.0. Espressif's
  folder is CC BY-SA 4.0, which `models` in [schema.yaml](../schema.yaml) does not allow; the ESP32-WROOM-32E is one the author drew alone, under CC BY.
- **The weight** stays under 150 KB. Where a point would then lie more than 0.2 mm off, a part may have 250. Too heavy even so is the ESP32 Feather V2.
- **Newer version of the library?** Change `commit`, run `make_parts.py --all`, and look at every part again.

## The jobs of Build with AI

Firmware and robot software have no result of their own to show yet: `jobs` in [tiles.yaml](../site/tiles.yaml) names a board and a robot that stand for them. Each of
the others shows a real result, `pictures/sections/<job>.webp`. Make it again so, look at it, copy it there and set `made` and `commit` in `credits.yaml`:

- **simulation:** `uv run tools/pictures/simulate.py vendor/pictures/simulation.webp`. It prints what the grip carries, which must be the
  block's weight.
- **3d-cad:** `uv run tools/pictures/render_robots.py 3d-cad`, without `--keep`. The picture is `vendor/pictures/robots/robots/3d-cad.webp`.
- **2d-drawing:** the four commands at the top of [draw_part.py](draw_part.py). Then `cad server stop`.
- **pcb-design:** fetch `hw/x1` of [moteus](https://github.com/mjbots/moteus), a board that brings the 3D models of its parts. In that folder, with
  KiCad 10 and the folder of its own 3D models (`share/kicad/3dmodels`) in place of `<models>`:

  ```bash
  kicad-cli pcb render moteus_x1.kicad_pcb -o pcb-design.png -D KICAD6_3DMODEL_DIR=<models> --width 2400 --height 2400 --quality high --perspective --rotate "-42,0,25" --zoom 0.62 --light-top 0.7 --light-camera 0.25 --light-side 0.45 --background transparent
  ```

  Then `finish_section.py` makes the `.webp` from it.

## Traps

- **A board without the 3D models of its parts looks empty,** and `kicad-cli` does not say so. Look at the paths in the `.kicad_pcb` (`model "..."`) first.
- **The middle of the SO-101's open gripper is not the middle between its jaws:** the block must stand nearer to the jaw that does not move, or that
  jaw comes down on it.

- **A maker's logo, name or web address at the edge of a photo stays.** Never cut it off. Only a name across the product is a reason to take another photo.
- **A git server gives a single commit only by its full name.** So `commit` in `models.yaml` has all 40 letters.
- **`git ls-tree --long` in a clone without files fetches every file,** only to say how large it is. Ask GitHub's API for the list instead.
- **A name that fits no part or no joint stops the script,** and it prints the names there are. That is the quickest way to learn them.
- **MuJoCo does not know `package://`, and drops the visual shapes of a URDF.** The script gives it a changed copy.
- **MuJoCo refuses an STL with more than 200,000 triangles.** The script lightens such a file first, with its vertices joined.
- **Coupled joints follow** when `pose` names only one of them. When it names both, both stand as they are told.
- **A bluish grey turns lilac in our light,** which is a little blue itself. Give the maker's real grey in `colours`.
- **Bare metal needs the word `metal`.** Without it, silver looks like grey plastic.
- **CAD often has +y up.** Set `front` and `up`.

- **A linkage closed by `equality/connect` follows** the joints in `pose`, such as the six rods under Reachy Mini's head. Name the driven joints only.
  The script stops when the linkage cannot close.
- **A URDF's collision shapes are left out before loading,** unless `groups` names 0: their files are often of a kind that MuJoCo cannot read.
- **A wrong mesh path in a URDF or an MJCF is mended** when only one file in the fetched folders has that name.
- **Has the repository both a URDF and an MJCF?** Look at both: in one of them a part may stand in the wrong place, as the tower of XLeRobot-Pro does.
- **Several colours in one mesh,** such as a motor and its printed holder: name the mesh in `split`. Its loose pieces then become parts of their
  own, `<name>/1` for the largest, and each can get its colour. Pupper v3 and Berkeley Humanoid Lite need it.
- **Blender that works for minutes on one robot** without a picture was joining vertices of triangles that have no surface. They are left out now.
- **A repository may keep its meshes in Git LFS.** They come by themselves when [git-lfs](https://git-lfs.com) is installed. Without it, each mesh is
  a text of three lines that MuJoCo cannot read.
- **A still from the maker's film** is a way when there is no photo of the whole robot. Name the film in `file`, and which frame in `note`.
- **A `.xacro` is a URDF for the script:** write `format: urdf`. It finds `$(find package)` in the repository; `arguments` sets a `xacro:arg`.

- **A DAE mesh becomes one part for each of its colours,** called `<file>-<material>`, such as `H1-Material`. The colours in it count more than the one
  that the URDF gives. Its unit is used and its `up_axis` is not, as in RViz.
- **A `.xacro` may include a file from a package that is not in its repository,** such as `irobot_create_description` in the LoCoBot's. Name any folder for
  that package in `packages`: a file with the same name in the fetched folders then takes its place.
- **One piece in two colours,** such as a chest that is half white and half black: `cut` it across an axis of the posed robot. Its slabs are called
  `<name>|1`, `<name>|2` and so on, and each can get its colour. The AI Worker's chest and the stripes on Reachy 2's shirt are made so.
- **An old `.xacro` writes `<property>` for `<xacro:property>`,** and may name the limit of a joint twice. Both are read, as in KUKA's youBot.
- **A URDF may have plain spheres for wheels,** as the youBot has for its mecanum wheels. Look before you keep such a picture.
- **A figure in a paper may hold the photo of the robot in full size,** with its background cut away: look into the PDF, not only at the web version.
- **Boxes that stand for sensors or for the place of a gripper** are drawn like real parts, as at Baxter's hands. Put them in `leave_out`.
- **The arms of a humanoid in a URDF often point to the sides.** Two joints of the shoulder together bring them down, as for Poppy.

- **A picture laid on a mesh as its colour** is drawn, in an MJCF and in a DAE, as on ANYmal and the PR2. A plain colour in `colours` takes its place, and
  `"#rrggbb tint"` changes it: ANYmal's pale red became the maker's red so. Each dark part of the picture is lightened a little, like plain black.
- **A foot and its shank in one mesh** can be parted with `cut`, near the floor. The cut goes through the posed robot, so look at it again after a new pose.
- **Loose screws in the air** beside a gripper are pieces of a mesh: `split` it and put them in `leave_out`, as for the Moveo.
- **Fingers and wrists of a URDF often start in a twisted place.** Turn the last joints until the hand points along the forearm.

- **A `.xacro` may only say how a robot is built,** in a macro, and build none, as Clearpath's do. Call the macro in `add`, and those of its bumpers and
  other parts that stand in files of their own.
- **A repository without the text of its licence** may name it in its `package.xml`. Write that file as `licence_file`. The script knows the words of
  Apache-2.0 there (`PACKAGE_WORDS`); add those of another licence after you have read it.

- **A model may be built in another unit,** as Kayra's is in tenths of a metre: its line in the list of sizes shows a robot of 3 m. Give `scale: 0.1`.
- **A whole assembly of 200 MB** takes about 80 seconds to load and one to three minutes to photograph, with `tolerance: 0.3`. It may stay in its `.zip`.
- **A repository often has several models of one robot.** Look at all: most of iCub's have no eyes, and that in `iCub_creo2urdf` has eyes and fingers.
- **A PLY, an STL written as text, a box without a size** and a xacro called `.urdf.xml` are read too. MuJoCo alone refuses them.

Not handled yet: pictures in the `.mtl` file of an OBJ that a URDF names, and pictures on the 3D model of a page: `make_3d.py` gives such a mesh the
colour that is seen most in its picture.
