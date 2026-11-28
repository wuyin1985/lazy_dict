"""Build component and stroke-order assets from Make Me a Hanzi data (requires Shapely 2)."""

import argparse
import json
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from hanzi_stroke_order import glyph_data

IDS_ARITY = {symbol: (3 if symbol in "⿲⿳" else 2) for symbol in "⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻"}
MAX_PARTS = 6
PATH_COMMANDS = {"M", "L", "Q", "C", "Z"}


def leaves(decomposition):
    found = {}
    symbols = iter(decomposition)

    def read(path):
        symbol = next(symbols)
        if symbol in IDS_ARITY:
            for child in range(IDS_ARITY[symbol]):
                read(path + (child,))
        elif path and symbol != "？":
            found[path] = symbol

    try:
        read(())
    except StopIteration:
        return {}
    return found if next(symbols, None) is None else {}


def colored_parts(dictionary, strokes):
    matches = dictionary["matches"]
    if len(matches) != len(strokes):
        raise ValueError(f"Stroke count differs for {dictionary['character']}")
    components = leaves(dictionary["decomposition"])
    used = {tuple(match) for match in matches if match is not None}
    parts = {path: symbol for path, symbol in components.items() if path in used}
    if not 2 <= len(parts) <= MAX_PARTS:
        return None
    indices = {path: index for index, path in enumerate(parts)}
    groups = [indices.get(tuple(match), -1) if match is not None else -1 for match in matches]
    return list(parts.values()), groups


def records(dictionary, graphics):
    for entry_line, glyph_line in zip(dictionary, graphics, strict=True):
        entry = json.loads(entry_line)
        glyph = json.loads(glyph_line)
        character = entry["character"]
        if character != glyph["character"]:
            raise ValueError(f"Source files are out of order at {character}")
        yield entry, glyph


def build_record(record):
    entry, glyph = record
    character = glyph["character"]
    paths = glyph["strokes"]
    medians = glyph["medians"]
    if len(paths) != len(medians) or any(len(median) < 2 for median in medians):
        raise ValueError(f"Missing stroke trajectories for {character}")
    for path in paths:
        commands = {token for token in path.split() if token.isalpha()}
        if not commands <= PATH_COMMANDS:
            raise ValueError(f"Unexpected path commands for {character}: {commands}")
    return character, colored_parts(entry, paths), glyph_data(paths, medians)


def build(source, output, jobs):
    output.mkdir(parents=True, exist_ok=True)
    glyph_count = part_count = 0
    with TemporaryDirectory(dir=output) as staging:
        components_path = Path(staging) / "hanzi-components.tsv"
        strokes_path = Path(staging) / "hanzi-strokes-v3.zip"
        with (
            (source / "dictionary.txt").open(encoding="utf-8") as dictionary,
            (source / "graphics.txt").open(encoding="utf-8") as graphics,
            components_path.open("w", encoding="utf-8", newline="\n") as components,
            ZipFile(strokes_path, "w") as paths,
            ProcessPoolExecutor(max_workers=jobs) as pool,
        ):
            for character, parts, data in pool.map(build_record, records(dictionary, graphics), chunksize=16):
                if parts is not None:
                    labels, groups = parts
                    group_ids = ",".join(map(str, groups))
                    components.write(f"{character}\t{''.join(labels)}\t{group_ids}\n")
                    part_count += 1
                item = ZipInfo(f"{ord(character):x}.path")
                paths.writestr(item, data, ZIP_DEFLATED, 9)
                glyph_count += 1
        components_path.replace(output / components_path.name)
        strokes_path.replace(output / strokes_path.name)
    print(f"Exported {glyph_count:,} stroke orders and {part_count:,} decomposed glyphs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory containing dictionary.txt and graphics.txt")
    parser.add_argument("output", type=Path, help="Android assets directory")
    parser.add_argument("--jobs", type=int, default=min(8, os.cpu_count() or 1))
    args = parser.parse_args()
    build(args.source, args.output, args.jobs)
