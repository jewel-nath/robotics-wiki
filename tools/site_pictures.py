"""The pictures of the website: their files, their small copies, the pictures for links sent in a chat, and the HTML that shows them.

tools/build_site.py uses this. What is made from a picture is kept in .cache/, so only a changed picture is made anew.
"""

from __future__ import annotations

import functools
import hashlib
import html
import io
import json
import posixpath
import re
import shutil
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PIL import Image, ImageChops

from common import PICTURES, ROOT, load_yaml, picture_credits, read_text, webp_header

LOOK = ROOT / "tools" / "site"
CACHE = ROOT / ".cache" / "pictures"
COPIES = {"small": 240, "medium": 480}  # pixels on the longer side
IN_ROW = 0.75  # of the size in pictures/line-up/: on the front page still two pixels for each one of a screen of 1440 px
LINK_SIZE = (1200, 630)
GENERAL = "general"  # the link picture of a page without a picture of its own
STUDIO = ((0, (246, 249, 252)), (0.62, (230, 236, 243)), (1, (215, 224, 234)))  # --lit, --wall and --floor of style.css


@dataclass(frozen=True)
class Picture:
    """One file of pictures/, whichever page or model asked for it."""

    key: str  # its path without .webp, for example robots/so-101
    content: bytes
    width: int
    height: int
    see_through: bool

    @property
    def on_white(self) -> bool:
        """A product on a white ground takes the colour of its tile. A screenshot is wider and fills its tile as it is."""
        return not self.see_through and self.width == self.height

    @property
    def version(self) -> str:
        return hashlib.sha256(self.content).hexdigest()[:8]


@functools.cache
def find(key: str) -> Picture | None:
    """The picture of a robot, model, program or section, or the one it shares with another by `same_as`."""
    key = (picture_credits().get(key) or {}).get("same_as", key)
    file = PICTURES / f"{key}.webp"
    if not file.is_file():
        return None
    content = file.read_bytes()
    header = webp_header(content)
    return Picture(key, content, *header) if header else None


@functools.cache
def tiles() -> dict:
    return load_yaml(LOOK / "tiles.yaml")


def stands_for(words: str, word: str) -> str:
    """The robot or model that shows a word of `robot_types` or `component_folders`."""
    return tiles()[words].get(word, "")


@functools.cache
def measures() -> dict[str, dict]:
    """The scale and the size of each robot in pictures/line-up/."""
    return json.loads(read_text(PICTURES / "line-up" / "measures.json"))


# ---- HTML ----


@functools.cache
def outlines() -> dict[str, str]:
    shapes = re.findall(r'<symbol id="([\w-]+)" viewBox="([^"]+)">(.*?)</symbol>', read_text(LOOK / "outlines.svg"), re.S)
    return {name: f'<svg class="outline" viewBox="{box}" aria-hidden="true">{shape}</svg>' for name, box, shape in shapes}


def show(key: str, kind: str, root: str, alt: str = "", copy: str = "", first: bool = False, main: bool = False) -> str:
    """The HTML of a picture on its tile.

    key     its name in credits.yaml, for example robots/so-101 or components/pololu-drv8833
    kind    the robot type or the component folder whose outline stands there when there is no picture: for a type the silhouette of the
            robot that stands for it, or else the shape in outlines.svg
    root    the way from the page to the top of the site
    alt     what the picture shows; empty where the name stands beside it
    copy    "small" for menus, tables and the search, "medium" for the tiles of the front page, or else the picture itself
    first   the picture is in sight when the page opens, so it is not loaded late
    main    the page's largest picture, which the browser fetches before the others
    """
    own = find(key)
    picture = own or silhouette(kind)
    if picture:
        scale = min(1, COPIES[copy] / max(picture.width, picture.height)) if copy else 1
        address = f"{root}pictures/{f'{copy}/' if copy else ''}{picture.key}.webp?{picture.version}"
        look = ' class="outline"' if not own else ' class="on-white"' if picture.on_white else ""
        when = ' fetchpriority="high"' if main else "" if first else ' loading="lazy"'
        shown = f'<img{look} src="{address}" width="{round(picture.width * scale)}" height="{round(picture.height * scale)}" alt="{html.escape(alt)}"{when}>'
    else:
        shown = outlines().get(kind, "")
    return f'<span class="shot">{shown}</span>'


def silhouette(kind: str) -> Picture | None:
    """The picture of the robot that stands for a type, of which style.css shows only the shape. Only a see-through picture has one."""
    picture = find(stands_for("robot_types", kind))
    return picture if picture and picture.see_through else None


def open_model(entry: dict, maker: str) -> tuple[str, str, str]:
    """Which one an open model shows, whose model it is, and its licence, in words. `maker` is the maker of the robot on the page: somebody else
    may have made the model."""
    by = str(entry["by"])
    whose = "the maker’s open model" if not maker or by.lower() in maker.lower() else f"an open model by {by}"
    shows = f"{entry['shows']}. " if entry.get("shows") else ""
    return html.escape(shows), html.escape(whose), html.escape(" and ".join(str(entry["licence"]).replace(" AND ", ", ").rsplit(", ", 1)))


def credit_line(key: str, kind: str = "kind", maker: str = "") -> str:
    """Whose picture it is, with a link to where it is from. `kind` is what a page calls the group whose outline stands there instead, and
    `maker` is the maker on the page."""
    picture = find(key)
    if not picture:
        return f"No picture yet: this outline shows its {kind}"
    entry = picture_credits().get(picture.key) or {}

    def link(text: str) -> str:
        # without noreferrer: a maker may see that a visitor comes from here
        return f'<a href="{html.escape(entry["from"])}" rel="noopener">{text}</a>' if entry.get("from") else text

    if entry["how"] == "model":
        shows, whose, licence = open_model(entry, maker)
        return f"{shows}{link(f'Drawn from {whose}')} ({licence})"
    owner = html.escape(str(entry.get("by") or ""))
    shows = f"{html.escape(entry['shows'])}. " if entry.get("shows") else ""
    return {
        "maker": lambda: f"{shows}Picture: {link(owner)}",
        "logo": lambda: f"Logo: {link(owner)}",
        "screenshot": lambda: link("Our own screenshot"),
        "drawn": lambda: link("Our own drawing, simplified"),
    }[entry["how"]]()


# ---- the 3D stage ----


@functools.cache
def model(name: str) -> dict | None:
    """What pictures/3d/ says about the 3D model of a page: its joints, and the version of its files. None for a page without a model."""
    file = PICTURES / "3d" / f"{name}.json"
    if not file.is_file():
        return None
    versions = {kind: hashlib.sha256(file.with_suffix(kind).read_bytes()).hexdigest()[:8] for kind in (".glb", ".json")}
    return json.loads(read_text(file)) | {"versions": versions}


def stage(name: str, scripts: dict[str, str]) -> tuple[str, str]:
    """What the figure of a page with a model says to arm.js, and the sliders of its joints. `scripts` are arm.js and three.js, from the top
    of the site. The sliders wait, unseen, until the robot is there."""
    found = model(name)
    if not found:
        return "", ""
    files = scripts | {key: f"pictures/3d/{name}{kind}?{found['versions'][kind]}" for key, kind in (("model", ".glb"), ("joints", ".json"))}
    sliders = "".join(
        f'<label>{html.escape(joint["name"])}<input type="range" min="{joint["range"][0]}" max="{joint["range"][1]}" value="{round(joint["start"])}" autocomplete="off" disabled></label>'
        for joint in found["joints"]
    )
    return f' data-stage="{html.escape(json.dumps(files))}"', f'<div class="joints">{sliders}</div>' if sliders else ""


def stage_credit(name: str, root: str, picture_credit: str, maker: str) -> str:
    """The line under the stage: how to move the robot, and whose model it is, with its licence. Where the picture has another source, its line
    stays."""
    entry, own = picture_credits()[f"3d/{name}"], picture_credits().get(f"robots/{name}") or {}
    shows, whose, terms = open_model(entry, maker)
    model_link = f'<a href="{html.escape(entry["from"])}" rel="noopener">{whose}</a>'
    licence = f'<a href="{root}pictures/3d/{name}.txt">{terms}</a>'
    how = "Drag to turn it, or move a joint." if model(name)["joints"] else "Drag to turn it."
    same = own.get("how") == "model" and own.get("from") == entry["from"]
    return f'<span class="how">{how} </span>' + (f"{shows}From {model_link} ({licence})" if same else f"{picture_credit}. In 3D: from {model_link} ({licence})")


# ---- the shape of a component, which can be turned beside its photo ----

GRADES = {  # what the library says of a shape's measures, by the letter it gives. Without a letter it is the maker's own file
    "A": "Its main measures are those of the maker’s drawing. Heights of small parts may be estimated",
    "B": "Its outer size is the one that the maker gives, but other measures were read off a picture or estimated",
    "C": "Only for the look: there was no data sheet with measures",
    "": "Converted from the maker’s own CAD file",
}


def shapes(rows: list[dict], first: dict, root: str, scripts: dict[str, str]) -> tuple[str, str, str]:
    """For the models of a component's page that have a shape: what the figure says to site.js, the buttons, and the lines under each shape.
    `first` is the model whose photo stands there."""
    shown = sorted((row for row in rows if model(row["id"])), key=lambda row: row is not first)
    if not shown:
        return "", "", ""
    ask = "Turn it in 3D" if shown[0] is first else "Turn one in 3D" if len(shown) > 1 else f"Turn the {html.escape(shown[0]['model'])} in 3D"
    buttons = f'<div class="photo-or-3d" role="group" aria-label="Photo or 3D"><button type="button" aria-pressed="true">Photo</button><button type="button" aria-pressed="false">{ask}</button></div>'
    if len(shown) > 1:
        names = "".join(f'<button type="button" aria-pressed="false">{html.escape(row["model"])}</button>' for row in shown)
        buttons += f'<div class="which" role="group" aria-label="Which one in 3D">{names}</div>'
    return f' data-scripts="{html.escape(json.dumps(scripts))}"', buttons, '<p role="status"></p>' + "".join(shape_lines(row, root) for row in shown)


def shape_lines(row: dict, root: str) -> str:
    """What stands under a shape: whose it is, the CAD file, how sure its measures are, and that nobody held it against the real part."""
    key, found, entry = f"pictures/3d/{row['id']}", model(row["id"]), picture_credits()[f"3d/{row['id']}"]
    part, name = found["part"], html.escape(row["model"])
    whose = f'<a href="{html.escape(entry["from"])}" rel="noopener">an open model by {html.escape(entry["by"])}</a> (<a href="{root}{key}.txt">{html.escape(entry["licence"])}</a>)'
    cad = f'<a href="{html.escape(part["cad"])}" rel="noopener">CAD file ({html.escape(part["cad"].rsplit(".", 1)[1].upper())})</a>'
    note = f" {html.escape(part['note'])}." if part.get("note") else ""
    return (
        f'<div data-shape hidden data-name="{name}" data-model="{key}.glb?{found["versions"][".glb"]}" data-about="{key}.json?{found["versions"][".json"]}">'
        f"<p>Drag to turn it. {name}, from {whose}. {cad}</p>"
        f"<p>{GRADES[part.get('grade') or '']}.{note} Not checked against the real part: measure yours before you make a case for it.</p></div>"
    )


# ---- files ----


def smaller(picture: Picture, size: int) -> bytes:
    image = Image.open(io.BytesIO(picture.content))
    image.thumbnail((size, size), Image.LANCZOS)
    return encoded(image, "WEBP", quality=82, method=6, alpha_quality=80)  # a see-through one gets a sixth lighter, and no eye sees it


def link_picture(picture: Picture) -> bytes:
    """The picture on the studio's wall, as a chat shows it beside a link."""
    wall, image = studio(), Image.open(io.BytesIO(picture.content)).convert("RGBA")
    image.thumbnail((LINK_SIZE[0], LINK_SIZE[1] if picture.see_through else LINK_SIZE[1] - 70), Image.LANCZOS)
    place = ((wall.width - image.width) // 2, (wall.height - image.height) // 2)
    if picture.on_white:
        image = multiplied(image, wall.crop((*place, place[0] + image.width, place[1] + image.height)))
    wall.alpha_composite(image, place)
    return encoded(wall.convert("RGB"), "JPEG", quality=86, optimize=True, progressive=True)


def general_link_picture(row: list[tuple[Picture, dict]]) -> bytes:
    """Some robots side by side on one floor at one scale, from pictures/line-up/."""
    wall, side, floor = studio(), 40, 70
    metres = [picture.width / measure["pixels_per_metre"] for picture, measure in row]
    scale = (wall.width - 2 * side) / sum(metres)  # pixels for a metre
    left = side
    for (picture, measure), width in zip(row, metres):
        ratio = scale / measure["pixels_per_metre"]
        image = Image.open(io.BytesIO(picture.content)).convert("RGBA")
        image = image.resize((round(picture.width * ratio), round(picture.height * ratio)), Image.LANCZOS)
        wall.alpha_composite(image, (round(left), round(wall.height - floor - measure["y"] * ratio)))
        left += width * scale
    return encoded(wall.convert("RGB"), "JPEG", quality=86, optimize=True, progressive=True)


def studio() -> Image.Image:
    width, height = LINK_SIZE
    column = Image.new("RGBA", (1, height))
    for y in range(height):
        at = y / (height - 1)
        (low, above), (high, below) = next(pair for pair in zip(STUDIO, STUDIO[1:]) if at <= pair[1][0])
        share = (at - low) / (high - low)
        column.putpixel((0, y), (*(round(a + (b - a) * share) for a, b in zip(above, below)), 255))
    return column.resize((width, height))


def multiplied(image: Image.Image, ground: Image.Image) -> Image.Image:
    return ImageChops.multiply(image.convert("RGB"), ground.convert("RGB")).convert("RGBA")


def encoded(image: Image.Image, kind: str, **options) -> bytes:
    file = io.BytesIO()
    image.save(file, kind, **options)
    return file.getvalue()


def write_pictures(site: Path) -> str:
    """Put every picture into the site, with its smaller copies and its link picture. Returns the version of the general link picture."""
    recipe = hashlib.sha256(Path(__file__).read_bytes()).digest()
    keys = sorted(path.relative_to(PICTURES).as_posix().removesuffix(".webp") for path in PICTURES.rglob("*.webp"))
    pictures = [picture for key in keys if (picture := find(key))]
    row = [(picture, measures()[name]) for name in tiles()["link_picture"] if (picture := find(f"line-up/{name}"))]

    jobs: list[tuple[str, bytes, Callable[[], bytes]]] = []  # where it goes, what it is made from, how it is made
    for picture in pictures:
        if picture.key.startswith("line-up/"):
            size = round(IN_ROW * max(picture.width, picture.height))
            jobs.append((f"medium/{picture.key}.webp", picture.content, functools.partial(smaller, picture, size)))
        else:
            jobs += [(f"{name}/{picture.key}.webp", picture.content, functools.partial(smaller, picture, size)) for name, size in COPIES.items()]
            jobs.append((f"links/{picture.key}.jpg", picture.content, functools.partial(link_picture, picture)))
    source = b"".join(picture.content for picture, _ in row) + json.dumps([measure for _, measure in row]).encode()
    jobs.append((f"links/{GENERAL}.jpg", source, functools.partial(general_link_picture, row)))

    CACHE.mkdir(parents=True, exist_ok=True)

    def make(job: tuple[str, bytes, Callable[[], bytes]]) -> Path:
        name, source, create = job
        kept = CACHE / (hashlib.sha256(recipe + name.encode() + source).hexdigest()[:24] + posixpath.splitext(name)[1])
        if not kept.is_file():
            fresh = kept.with_suffix(".new")  # a build that is stopped half-way leaves no broken file under the final name
            fresh.write_bytes(create())
            fresh.replace(kept)
        place(kept, site / "pictures" / name)
        return kept

    with ThreadPoolExecutor() as pool:
        used = set(pool.map(make, jobs))
    for old in set(CACHE.iterdir()) - used:
        old.unlink()
    for picture in pictures:
        place(PICTURES / f"{picture.key}.webp", site / "pictures" / f"{picture.key}.webp")
    for file in (PICTURES / "3d").glob("*.*"):
        place(file, site / "pictures" / "3d" / file.name)
    return hashlib.sha256((site / "pictures" / "links" / f"{GENERAL}.jpg").read_bytes()).hexdigest()[:8]


def place(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
