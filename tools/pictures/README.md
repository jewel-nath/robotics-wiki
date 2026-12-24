# Pictures

Scripts for the pictures in [pictures/](../../pictures/credits.yaml). They run by hand, never on GitHub.

| File | Does |
|---|---|
| [render_robots.py](render_robots.py) | The one command for robots: fetch, pose, photograph, and lay all of them on one sheet |
| [models.yaml](models.yaml) | For each robot: the repository and commit, the file, the licence, the pose and the colours. Its top explains the fields |
| [fetch_model.py](fetch_model.py) | Fetches only the folders needed into `vendor/models/<page>/`, and stops when the licence file does not say the licence |
| [load_model.py](load_model.py) | Loads MJCF, URDF or STEP, poses it, and gives the visible triangles by colour |
| [blender_studio.py](blender_studio.py) | The studio in Blender: lights, the two cameras, the floor that only shows the shadow |
| [prepare.py](prepare.py) | Makes product pictures of many makers look alike |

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

## Traps

- **A maker's logo, name or web address at the edge of a photo stays.** Never cut it off. Only a name across the product is a reason to take another photo.
- **A git server gives a single commit only by its full name.** So `commit` in `models.yaml` has all 40 letters.
- **`git ls-tree --long` in a clone without files fetches every file,** only to say how large it is. Ask GitHub's API for the list instead.
- **A name that fits no part or no joint stops the script,** and it prints the names there are. That is the quickest way to learn them.
- **MuJoCo does not know `package://`, and drops the visual shapes of a URDF.** The script gives it a changed copy.
- **MuJoCo refuses an STL with more than 200,000 triangles.** The script lightens such a file first, with its vertices joined.
- **Coupled joints do not follow:** a finger that a model couples to another by an equation stays at 0. Give each its value in `pose`.
- **A bluish grey turns lilac in our light,** which is a little blue itself. Give the maker's real grey in `colours`.
- **Bare metal needs the word `metal`.** Without it, silver looks like grey plastic.
- **CAD often has +y up.** Set `front` and `up`.

Not handled yet: DAE meshes in a URDF, xacro files, and pictures laid on a mesh as its colour.
