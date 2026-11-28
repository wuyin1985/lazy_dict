"""Build the separate component and stroke assets from Make Me a Hanzi data."""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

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


def build(source, output):
    output.mkdir(parents=True, exist_ok=True)
    count = 0
    with (
        (source / "dictionary.txt").open(encoding="utf-8") as dictionary,
        (source / "graphics.txt").open(encoding="utf-8") as graphics,
        (output / "hanzi-components.tsv").open("w", encoding="utf-8", newline="\n") as components,
        ZipFile(output / "hanzi-strokes-v1.zip", "w") as paths,
    ):
        for entry_line, glyph_line in zip(dictionary, graphics, strict=True):
            entry = json.loads(entry_line)
            glyph = json.loads(glyph_line)
            character = entry["character"]
            if character != glyph["character"]:
                raise ValueError(f"Source files are out of order at {character}")
            parts = colored_parts(entry, glyph["strokes"])
            if parts is None:
                continue
            labels, groups = parts
            for path in glyph["strokes"]:
                commands = {token for token in path.split() if token.isalpha()}
                if not commands <= PATH_COMMANDS:
                    raise ValueError(f"Unexpected path commands for {character}: {commands}")
            group_ids = ",".join(map(str, groups))
            components.write(f"{character}\t{''.join(labels)}\t{group_ids}\n")
            item = ZipInfo(f"{ord(character):x}.path")
            paths.writestr(item, "\n".join(glyph["strokes"]) + "\n", ZIP_DEFLATED, 9)
            count += 1
    print(f"Exported {count:,} decomposed glyphs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory containing dictionary.txt and graphics.txt")
    parser.add_argument("output", type=Path, help="Android assets directory")
    args = parser.parse_args()
    build(args.source, args.output)
