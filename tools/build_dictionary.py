"""Build the bundled SQLite dictionary from local copies of the upstream files."""

import argparse
import csv
import json
import re
import sqlite3
import unicodedata
from pathlib import Path

from opencc import OpenCC


SCHEMA = """
CREATE TABLE entries (
    plugin TEXT NOT NULL,
    term TEXT NOT NULL,
    headword TEXT NOT NULL,
    reading TEXT NOT NULL,
    definition TEXT NOT NULL,
    example TEXT NOT NULL,
    PRIMARY KEY (plugin, term)
) WITHOUT ROWID;
"""

INSERT = "INSERT OR IGNORE INTO entries VALUES (?, ?, ?, ?, ?, ?)"

BEGINNER = {
    "鲸": ("jīng", "鲸是一种生活在海里的哺乳动物。它用肺呼吸，会浮到水面换气。", "蓝鲸是世界上最大的动物。"),
    "蓝": ("lán", "像晴天的天空那样的颜色。", "天空是蓝色的。"),
    "洋": ("yáng", "大片相连的海水，如太平洋。\n也可以指外国的，如洋服。", "太平洋是世界上最大的洋。"),
    "潜": ("qián", "沉到水面下，也可以指藏起来、暗中行动。", "小鱼潜到了水底。"),
}


def key(term):
    term = unicodedata.normalize("NFKC", term).replace("’", "'")
    return re.sub(r"\s+", " ", term.strip()).lower()


def english_entries(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            word = row["word"].strip()
            reading = row["phonetic"].strip()
            definition = row["translation"].replace("\\n", "\n").strip()
            if re.fullmatch(r"[^\W_]+(?:['-][^\W_]+)*", key(word)) and definition:
                yield "en", key(word), word, reading, definition, ""


def chinese_entries(path):
    simplified = OpenCC("t2s")
    by_title = {}
    with path.open(encoding="utf-8") as source:
        for line in source:
            entry = json.loads(line)
            title = entry.get("word", "")
            if len(title) != 1 or not unicodedata.name(title, "").startswith("CJK "):
                continue
            if entry.get("lang_code") != "zh" or entry.get("pos") == "soft-redirect":
                continue
            readings, senses = by_title.setdefault(title, ({}, {}))
            for sound in entry.get("sounds", []):
                tags = set(sound.get("tags", []))
                if {"Mandarin", "Pinyin"} <= tags and "zh_pron" in sound:
                    if tags.intersection({"Chengdu", "Dongan", "Sichuanese", "Taiwanese"}):
                        continue
                    reading = sound["zh_pron"].split(" (", 1)[0].strip()
                    if reading:
                        readings[reading] = None
            for sense in entry.get("senses", []):
                if set(sense.get("tags", [])).intersection(
                        {"obsolete", "archaic", "alt-of", "form-of", "dialectal", "Cantonese",
                         "Hakka", "Min-Nan", "Teochew", "Wu"}):
                    continue
                for gloss in sense.get("glosses", []):
                    if "__NOTITLECONVERT__" in gloss or "的發音和釋義，請見" in gloss:
                        continue
                    definition = simplified.convert(re.sub(r"^\s*\^[†‡]+\s*", "", gloss.strip()))
                    if definition:
                        senses[definition] = None

    exact = []
    aliases = []
    for title, (readings, senses) in by_title.items():
        if not senses:
            continue
        contents = list(senses)
        definition = contents[0] if len(contents) == 1 else "\n".join(
            f"{number}. {text}" for number, text in enumerate(contents, 1)
        )
        entry = (title, " / ".join(readings), definition, "")
        title_key = key(title)
        exact.append(("zh", title_key, *entry))
        alias = key(simplified.convert(title))
        if alias != title_key:
            aliases.append(("zh", alias, *entry))
    # Prefer original headword spellings when a simplified alias is ambiguous.
    # An empty upstream headword identifies the short, independently written beginner entries.
    beginner = []
    for title, (reading, definition, example) in BEGINNER.items():
        spellings = [title] + [word for word in by_title if word != title and simplified.convert(word) == title]
        beginner.extend(("zh", key(word), "", reading, definition, example) for word in spellings)
    return beginner + exact + aliases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("english", type=Path, help="ECDICT ecdict.csv")
    parser.add_argument("chinese", type=Path, help="Kaikki Chinese Wiktionary 漢語 JSONL")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(".building")
    temporary.unlink(missing_ok=True)
    try:
        with sqlite3.connect(temporary) as database:
            database.executescript(SCHEMA)
            database.executemany(INSERT, english_entries(args.english))
            database.executemany(INSERT, chinese_entries(args.chinese))
            database.commit()
            database.execute("VACUUM")
            print(database.execute("SELECT plugin, count(*) FROM entries GROUP BY plugin").fetchall())
        database.close()
        temporary.replace(args.output)
    finally:
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
