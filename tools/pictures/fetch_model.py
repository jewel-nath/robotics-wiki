"""Fetch the model of a robot at its commit into vendor/models/<page>/, only the folders it needs, and check its licence.

render_robots.py uses this. Nothing from a repository is run.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

# words that only stand in the text of that licence
LICENCE_WORDS = {
    "Apache-2.0": ["apache license", "version 2.0"],
    "MIT": ["permission is hereby granted, free of charge"],
    "BSD-2-Clause": ["redistribution and use in source and binary forms"],
    "BSD-3-Clause": ["redistribution and use in source and binary forms", "neither the name"],
    "CC-BY-4.0": ["attribution 4.0"],
    "CC-BY-SA-4.0": ["attribution-sharealike 4.0"],
    "CC-BY-NC-4.0": ["attribution-noncommercial (cc by-nc) 4.0"],
    "CC-BY-NC-SA-4.0": ["attribution-noncommercial-sharealike 4.0"],
    "CC-BY-NC-SA": ["creative commons by-sa-nc"],  # Pollen Robotics names no version
    "CERN-OHL-P-2.0": ["cern open hardware licence version 2", "permissive"],
    "CERN-OHL-S-2.0": ["cern open hardware licence version 2", "strongly reciprocal"],
    "CERN-OHL-W-2.0": ["cern open hardware licence version 2", "weakly reciprocal"],
    "GPL-3.0": ["gnu general public license", "version 3"],
    "GPL-3.0 with added terms that forbid commercial use": ["gnu general public license v3.0", "may not use the material for commercial purposes"],
}

# what a ROS package.xml says when the repository has no text of the licence
PACKAGE_WORDS = {
    "Apache-2.0": ["<license>apache 2.0</license>"],
    "BSD": ["<license>bsd</license>"],  # it does not say which BSD licence
    "CC-BY-NC-SA-4.0": ["<license>creativecommons-attribution-noncommercial-sharealike-4.0-international</license>"],
}


def git(folder: Path, *words: str) -> str:
    done = subprocess.run(["git", "-C", str(folder), *words], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        raise RuntimeError(f"git {words[0]}: {done.stderr.strip()}")
    return done.stdout.strip()


def fetch(model: dict, folder: Path) -> Path:
    """The model's file on this computer. A folder that already has the right commit and folders is left alone."""
    wanted = "\n".join([model["repo"], model["commit"], *model["folders"]])
    ready = folder / ".git" / "wiki-ready"  # written last, so that a download that stopped half-way is made again
    if not ready.is_file() or ready.read_text(encoding="utf-8") != wanted:
        if folder.exists():
            shutil.rmtree(folder, onerror=remove_read_only)
        folder.mkdir(parents=True)
        git(folder, "init", "--quiet")
        git(folder, "config", "core.longpaths", "true")
        git(folder, "remote", "add", "origin", model["repo"])
        # patterns, not cone mode: cone mode also brings every file at the top of the repository
        git(folder, "sparse-checkout", "set", "--no-cone", *(f"/{name}" for name in model["folders"]))
        git(folder, "fetch", "--quiet", "--depth", "1", "--filter=blob:none", "origin", model["commit"])
        git(folder, "checkout", "--quiet", "FETCH_HEAD")
        ready.write_text(wanted, encoding="utf-8")
    file = folder / model["file"]
    if not file.is_file():
        raise RuntimeError(f"{model['file']} is not in the repository at {model['commit'][:7]}, or not in `folders`")
    check_licence(model, folder)
    return file


def check_licence(model: dict, folder: Path) -> None:
    for licence, name in licences(model).items():
        file = folder / name
        if not file.is_file():
            raise RuntimeError(f"the licence file {name} is not there")
        words = (PACKAGE_WORDS if file.name == "package.xml" else LICENCE_WORDS).get(licence)
        if words is None:
            raise RuntimeError(f"read {file}, then add the words of {licence} to LICENCE_WORDS or PACKAGE_WORDS")
        text = " ".join(file.read_text(encoding="utf-8", errors="replace").lower().split())
        if missing := [word for word in words if word not in text]:
            raise RuntimeError(f"{name} does not say {licence}: no \"{missing[0]}\" in it")


def licences(model: dict) -> dict[str, str]:
    """Each licence of the model and the file with its text. A robot of parts from several makers has several, joined by AND."""
    names = model["licence"].split(" AND ")
    files = model["licence_file"] if isinstance(model["licence_file"], list) else [model["licence_file"]]
    if len(names) != len(files):
        raise RuntimeError("`licence_file` needs one file for each licence, in the same order")
    return dict(zip(names, files))


def remove_read_only(function, path, _error) -> None:
    """git writes its objects read-only, and Windows does not delete such files."""
    Path(path).chmod(0o600)
    function(path)
