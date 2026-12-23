---
name: video-blender
description: >-
  Make a robot's GLB light enough for a web page, and render studio pictures and films of a robot, with Blender run from
  scripts and no window: the command that makes a failed script fail the run, which engine is faster without a graphics
  card, settings that halve the time, and true colours in the MP4. Use when a 3D model is too heavy for the browser or the
  page loads slowly, when somebody wants a clean picture or a film of a robot, or before writing any bpy script.
license: Apache-2.0
metadata:
  sources: [blender]
  evidence: built
  last_verified: 2026-12-24
---

# Blender from scripts

Blender does two jobs well for a robot builder: it takes triangles out of heavy CAD meshes, and it renders pictures and films.
Both run from scripts, so they can be made again when the robot changes. The scripts here ran on Blender 5.3.1, Windows, on
2026-12-24. The figures on films come from a private build of two robots, on 5.2.4 (2026-11 to 2026-12).

## When to use

- A GLB from the CAD holds hundreds of thousands of triangles and the page loads slowly.
- A README, a paper or a shop page needs a clean picture of the robot, or a film.
- **Not for quick pictures of the CAD:** [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md#the-library) draws those
  without Blender.

## Quick start

Install [Blender](https://www.blender.org/download/). The portable zip needs no administrator, and a folder for each version
keeps the last one as a way back. Then, in [scripts/](scripts/):

```bash
"<Blender>/blender" --background --factory-startup --offline-mode --python-exit-code 1 -P lighten-glb.py -- robot.glb light.glb 0.25
```

```bash
"<Blender>/blender" --background --factory-startup --offline-mode --python-exit-code 1 -P render-glb.py -- light.glb robot.png --azimuth 35
```

| Script | Does | Seen |
|---|---|---|
| [lighten-glb.py](scripts/lighten-glb.py) | joins each mesh's vertices, keeps the share of triangles you ask for, smooths, writes the GLB back with its names and materials | a robot of 35 parts: 90,303 triangles to 25,933 |
| [render-glb.py](scripts/render-glb.py) | a still in a plain studio, the camera fitted to the robot | 1280 × 720 in 2.8 s on a 16-core processor |

**Keep all four options.** `--background` opens no window. `--factory-startup` ignores your own settings, so the result is the same on
every computer. `--offline-mode` stays off the internet. `--python-exit-code 1` is the one people miss: see the traps.

## Workflow

1. **Get a GLB** from the CAD ([glb_writer.py](../cad-freecad-parametric/scripts/glb_writer.py) writes one from FreeCAD), one object a
   part, named by what it is.
2. **Lighten it for the web.** Start at 0.25 and look at it up close; keep round shapes higher. Lighten from the full model each
   time: taking triangles from a light one shows its corners.
3. **Render one small still first.** Check the front, the scale and that no part is missing.
4. **Time ten frames before a film.** Then you know if it takes an hour or a night.
5. **Render a film as single PNG pictures,** then join them with ffmpeg. A stopped run goes on where it was, and one wrong frame is one
   picture to make again.

**Settings that saved time,** each compared by eye with the slower one:

| Setting | Effect |
|---|---|
| Cycles on the processor, when there is no graphics card | 2.0 s a frame, against 9.5 s for EEVEE on built-in graphics, whose first frame prepares its shaders |
| `denoising_quality` and `denoising_prefilter` at `"FAST"` | about half the time a frame |
| 16 samples and few bounces: 6 in all, 2 for diffuse, glossy and transmission, 8 for transparent | 9.0 s a frame, against 19.9 s, for glass over coloured parts at 1920 × 1080 |
| One small thing changed in a finished film: `use_border` with `use_crop_to_border` round it | 0.3 s a frame, against 9 |

## Traps

- **A script that fails still exits 0.** The run then looks fine and the old picture stays. `--python-exit-code 1` cures it (seen both
  ways).
- **CAD meshes come face by face.** Taking triangles from unjoined faces tears the part open: join the vertices first (0.01 mm).
- **The robot looks the wrong way.** glTF's up is Y and Blender's is Z: what faces +Z in the GLB faces −Y in Blender.
- **Grey, burnt-out whites.** The `Standard` view burns a warm white out; `AgX` keeps it.
- **The film's colours differ between players.** ffmpeg must convert to BT.709 and also say so. `scale` alone leaves two of the three
  tags empty, and `-color_primaries` did not fill them with ffmpeg 8.1:

```bash
ffmpeg -framerate 24 -i %04d.png -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" -c:v libx264 -crf 18 film.mp4
```

- **A film never matches the page's colour exactly:** video keeps a colour to a step or two. Give the film an edge of its own instead of
  hiding it in the page.
- **Publishing a bpy script:** Blender asks for a licence that works with the GPL. Apache-2.0 does. What you render is yours.

## Checks

```bash
"<Blender>/blender" --background --factory-startup --offline-mode --python-exit-code 1 -P lighten-glb.py -- --self-test
```

Four lines must say `ok`: both parts by name, a quarter of the triangles, the same size, the small part whole. Run it after a Blender
update. Then open the light GLB and the full one side by side: a number does not see a dent.

## Related

- [cad-freecad-parametric](../cad-freecad-parametric/SKILL.md): the parts as a GLB, and quick pictures
- [sim-mujoco](../sim-mujoco/SKILL.md): film the simulation itself, with its own renderer
- [diagram-figures](../diagram-figures/SKILL.md): when a drawing says more than a picture
