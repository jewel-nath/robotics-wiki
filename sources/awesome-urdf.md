---
type: source
name: Awesome URDF
registry: awesome-urdf
url: https://github.com/gbionics/awesome-urdf
commit: "00464cb"
read_on: 2026-12-25
counts: {entries: 26, pages: 4, waiting: 0, index_only: 4, deferred: 0, rejected: 18}
---

# Awesome URDF: what it gives the wiki

A short list of libraries and tools for URDF, the usual format of a robot model. For the wiki it gives the tools that load, show, check
and convert a model without ROS. Since step E7 of the [plan](../docs/robotics-wiki-education-and-papers.md) four of them have a line in the guide
[Get from CAD to a robot model](../wiki/guides/get-from-cad-to-a-robot-model.md), and three stay out.

## How it was read

- Read at commit `00464cb` (2026-08-05) on 2026-12-25: the README and `urdf-extensions.md`. Its README says CC0-1.0; there is no licence
  file.
- **Each tool's repository** was cloned without its files for the date of the last commit and the licence. Bubblify and URDFly have no
  licence file, so the wiki can link them and copy nothing.
- **`urdf-extensions.md`** says which tags Gazebo, iDynTree, Drake and MuJoCo add to a URDF, and that a reader skips tags it does not
  know. The guide links it.

## Every section

"In the wiki" means that a page or a skill has the entry already. "Wait" means that it stands in [papers.yaml](candidates/papers.yaml),
[education.yaml](candidates/education.yaml) or [robot-learning.yaml](candidates/robot-learning.yaml). An entry that stands twice in
the list counts twice.

| Section | Entries | In the wiki | Wait | Stay out | Why they stay out |
|---|---|---|---|---|---|
| URDF: Libraries: C++ | 3 | 0 | 0 | 3 | urdfdom and SDFormat are parts of ROS and Gazebo: a line in the guide on robot models. iDynTree is on the dynamics of humanoids |
| URDF: Libraries: Python | 3 | 1 | 0 | 2 | odio_urdf has no commit since 2022; compas_robots belongs to a framework for architects |
| URDF: Libraries: MATLAB/Simulink | 1 | 0 | 0 | 1 | paid, and only for MATLAB |
| URDF: Libraries: Rust | 1 | 0 | 0 | 1 | urdf-rs: only for programs in Rust, below urdf-viz |
| URDF: Libraries: Julia | 1 | 0 | 0 | 1 | no commit since 2024, only for Julia |
| URDF: Libraries: Go (Golang) | 1 | 0 | 0 | 1 | only for programs in Go |
| URDF: Resources | 1 | 1 | 0 | 0 | — |
| URDF: Tools | 12 | 6 | 0 | 6 | Bubblify and URDFly have no licence file;  URDF-Importer (last commit 2022), URDFormer and blender-robotics-utils (2024) are quiet; the JupyterCAD export is for one program |
| Community | 3 | 0 | 0 | 3 | places to ask questions |

Added from our own search, because the list lacks them: [robot_descriptions.py](https://github.com/robot-descriptions/robot_descriptions.py),
which loads a known robot in one line, and the paper on [URDF+](https://arxiv.org/abs/2411.19753) for legs and grippers with closed
linkages.
