"""Render the hand-authored character scenes onto a transparent WebP canvas."""

import re
from functools import lru_cache
from io import BytesIO
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont
from resvg_py import svg_to_bytes
from hanzi_scene_props import DRAWINGS
from hanzi_scene_props_batch2 import DRAWINGS as BATCH2_DRAWINGS
from hanzi_scene_props_batch34 import DRAWINGS as BATCH34_DRAWINGS


SIZE = 160
CANVAS = SIZE * 2
INK = "#363a34"
CREAM = "#fff4d5"
RED = "#ef7864"
BLUE = "#89cee7"
COLORS = {
    "#000": INK, "#000000": INK, "#fff": "#fffdf3", "#ffffff": "#fffdf3",
    "#fcea2b": "#ffd166", "#f1b31c": "#f8a75e", "#f4aa41": "#f8a75e",
    "#ea5a47": RED, "#d22f27": "#c94e46", "#ffa7c0": "#ffb4ac",
    "#b1cc33": "#90c777", "#5c9e31": "#4b9466", "#a57939": "#ae7553",
    "#f1c492": "#dbab76", "#debb90": "#dbab76", "#61b2e4": BLUE,
    "#92d3f5": "#bfe7f4", "#3f8fce": "#4998bd", "#9266cc": "#b6a6df",
    "#d0cfce": "#dce3e6", "#9b9b9a": "#abb4bb",
}
ORIGINAL_DRAWINGS = DRAWINGS | BATCH2_DRAWINGS | BATCH34_DRAWINGS


def read_batches(directory, existing):
    curriculum = read_curriculum(directory / "curriculum.tsv")
    if existing != curriculum.pop(0):
        raise ValueError("The original illustrations do not match the curriculum index")
    rows = []
    for batch_number, path in enumerate(sorted(directory.glob("[0-9][0-9][0-9].tsv")), 1):
        if path.stem != f"{batch_number:03d}":
            raise ValueError(f"{path}: missing earlier illustration batch")
        batch = []
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line or line.startswith("#"):
                continue
            character, caption, recipe = line.split("\t")
            if len(character) != 1 or character in existing or not caption or not recipe:
                raise ValueError(f"{path}:{number}: invalid or repeated character")
            existing.add(character)
            batch.append((character, caption, recipe))
        if {character for character, _, _ in batch} != curriculum[batch_number]:
            raise ValueError(f"{path}: the characters do not match the curriculum index")
        rows.extend(batch)
    return rows


def read_curriculum(path):
    batches = {}
    seen = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        character, _, batch = line.split("\t")
        if character in seen:
            raise ValueError(f"{path}: repeated character {character}")
        seen.add(character)
        batches.setdefault(int(batch), set()).add(character)
    return batches


class SceneRenderer:
    def __init__(self, archive, original, original_characters, drawing_class):
        self.archive = ZipFile(archive)
        self.original = original
        self.original_characters = original_characters
        self.drawing_class = drawing_class
        self.sprite = lru_cache(maxsize=640)(self.load_sprite)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.archive.close()
        self.sprite.cache_clear()

    def load_sprite(self, prop):
        if prop in self.original_characters:
            icon = self.original(prop)
        elif prop.startswith("@") and prop[1:] in ORIGINAL_DRAWINGS:
            drawing = self.drawing_class()
            ORIGINAL_DRAWINGS[prop[1:]](drawing)
            icon = drawing.image
        elif prop.startswith("@"):
            icon = self.symbol(prop[1:])
        else:
            points = [point for point in prop if point != "\ufe0f"]
            filename = "-".join(f"{ord(point):04X}" for point in points)
            possible = [filename + ".svg", filename + "-FE0F.svg"]
            # Some OpenMoji filenames retain variation selectors inside sequences.
            possible.insert(0, "-".join(f"{ord(point):04X}" for point in prop) + ".svg")
            artwork = next((name for name in possible if name in self.archive.NameToInfo), None)
            if artwork is None:
                raise KeyError(f"unknown drawing prop {prop} ({filename})")
            svg = self.archive.read(artwork).decode()
            svg = re.sub(
                r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b",
                lambda match: COLORS.get(match[0].lower(), match[0]), svg,
            )
            data = svg_to_bytes(svg_string=svg, width=240, height=240)
            icon = Image.open(BytesIO(data)).convert("RGBA")
        bounds = icon.getchannel("A").getbbox()
        if bounds is None:
            raise ValueError(f"empty drawing prop {prop}")
        return icon.crop(bounds)

    def render(self, recipe):
        canvas = Image.new("RGBA", (CANVAS, CANVAS))
        # A badge modifies the main object. Comparisons and actions use separate positions.
        if "+" in recipe:
            main, badge = recipe.split("+")
            self.place(canvas, main, (0.05, 0.14, 0.76, 0.94))
            self.place(canvas, badge, (0.64, 0.06, 0.94, 0.36), halo=True)
        elif "/" in recipe:
            top, bottom = recipe.split("/")
            self.place(canvas, top, (0.25, 0.04, 0.75, 0.46))
            self.place(canvas, bottom, (0.21, 0.53, 0.79, 0.95))
        elif ">" in recipe:
            before, after = recipe.split(">")
            self.place(canvas, before, (0.04, 0.24, 0.41, 0.80))
            self.place(canvas, "@right", (0.435, 0.41, 0.565, 0.59))
            self.place(canvas, after, (0.59, 0.24, 0.96, 0.80))
        else:
            props = recipe.split()
            if len(props) == 1:
                self.place(canvas, props[0], (0.07, 0.07, 0.93, 0.93))
            elif len(props) == 2:
                self.place(canvas, props[0], (0.045, 0.13, 0.47, 0.87))
                self.place(canvas, props[1], (0.53, 0.13, 0.955, 0.87))
            elif len(props) == 3:
                self.place(canvas, props[0], (0.30, 0.025, 0.70, 0.45))
                self.place(canvas, props[1], (0.08, 0.49, 0.48, 0.94))
                self.place(canvas, props[2], (0.52, 0.49, 0.92, 0.94))
            else:
                raise ValueError("expected one to three drawing props")
        return canvas.resize((SIZE, SIZE), Image.Resampling.LANCZOS)

    def place(self, canvas, prop, bounds, halo=False):
        left, top, right, bottom = (round(value * CANVAS) for value in bounds)
        sprite = self.sprite(prop)
        factor = min((right - left) / sprite.width, (bottom - top) / sprite.height)
        image = sprite.resize((max(1, round(sprite.width * factor)), max(1, round(sprite.height * factor))),
                              Image.Resampling.LANCZOS)
        x = (left + right - image.width) // 2
        y = (top + bottom - image.height) // 2
        if halo:
            padding = 4
            ImageDraw.Draw(canvas).rounded_rectangle(
                (x - padding, y - padding, x + image.width + padding, y + image.height + padding),
                radius=14, fill="#fffdf3",
            )
        canvas.alpha_composite(image, (x, y))

    @staticmethod
    def symbol(name):
        image = Image.new("RGBA", (180, 180))
        pen = ImageDraw.Draw(image)
        if name.isdecimal():
            count = int(name)
            if 1 <= count <= 10:
                cols = min(count, 3 if count != 10 else 4)
                rows = (count + cols - 1) // cols
                for index in range(count):
                    row, col = divmod(index, cols)
                    x = 90 + (col - (min(cols, count - row * cols) - 1) / 2) * 38
                    y = 90 + (row - (rows - 1) / 2) * 40
                    radius = 28 if count == 1 else 14
                    pen.ellipse((x-radius, y-radius, x+radius, y+radius), fill=RED, outline=INK, width=5)
            else:
                font = ImageFont.load_default(size=118 if len(name) <= 2 else (72 if len(name) <= 4 else 60))
                pen.text((90, 96), name, fill=INK, font=font, anchor="mm")
        elif name.startswith("digit:"):
            pen.text((90, 96), name.split(":")[1], fill=INK,
                     font=ImageFont.load_default(size=118), anchor="mm")
        elif name.startswith("color:"):
            color = name.split(":")[1]
            for x, y, radius in [(77, 93, 61), (132, 51, 21), (144, 131, 15)]:
                pen.ellipse((x-radius, y-radius, x+radius, y+radius), fill="#" + color, outline=INK, width=5)
        elif name in {"up", "down", "left", "right", "back"}:
            pen.line((18, 90, 150, 90), fill=INK, width=16)
            pen.line([(114, 52), (154, 90), (114, 128)], fill=INK, width=16, joint="curve")
            if name != "right":
                image = image.rotate({"up": 90, "down": 270, "left": 180, "back": 180}[name])
        elif name in {"focus", "link", "bar", "half", "circle", "square", "short", "long", "wide", "thin"}:
            if name in {"focus", "circle", "half"}:
                pen.ellipse((18, 18, 162, 162), fill=CREAM if name != "focus" else None, outline=INK, width=9)
                if name == "focus":
                    pen.ellipse((54, 54, 126, 126), outline=RED, width=12)
                elif name == "half":
                    pen.pieslice((29, 29, 151, 151), 90, 270, fill=RED)
            elif name == "link":
                for x, y in [(20, 89), (86, 30)]:
                    pen.rounded_rectangle((x, y, x+90, y+64), radius=32, outline=INK, width=9)
            else:
                width, height = {"bar": (140, 16), "square": (138, 138), "short": (70, 26),
                                 "long": (160, 26), "wide": (154, 80), "thin": (22, 154)}[name]
                pen.rounded_rectangle((90-width/2, 90-height/2, 90+width/2, 90+height/2),
                                      radius=7, fill=BLUE, outline=INK, width=6)
        elif name in {"question", "check", "cross", "plus", "minus", "equals", "quote", "exclaim"}:
            mark = {
                "question": "?", "check": "v", "cross": "x", "plus": "+",
                "minus": "-", "equals": "=", "quote": "“", "exclaim": "!",
            }[name]
            pen.rounded_rectangle((17, 17, 163, 163), radius=35, fill=CREAM, outline=INK, width=6)
            if name == "check":
                pen.line([(50, 94), (76, 119), (132, 61)], fill="#4b9466", width=13, joint="curve")
            else:
                if name == "quote":
                    mark = '"'
                pen.text((90, 89), mark, fill=INK, font=ImageFont.load_default(size=102), anchor="mm")
        else:
            raise ValueError(f"unknown scene symbol {name}")
        return image
