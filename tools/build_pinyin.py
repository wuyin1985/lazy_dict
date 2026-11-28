"""Export the tone-marked character and phrase readings used by the Android app."""

import argparse
from pathlib import Path
from unicodedata import name

from pypinyin.constants import PHRASES_DICT, PINYIN_DICT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    with args.output.open("w", encoding="utf-8", newline="\n") as output:
        for point, readings in sorted(PINYIN_DICT.items()):
            character = chr(point)
            if name(character, "").startswith("CJK "):
                output.write(f"{character}\t{readings.split(',', 1)[0]}\n")
        for phrase, readings in sorted(PHRASES_DICT.items()):
            if len(phrase) > 1 and len(readings) == len(phrase) and all(readings):
                pronunciation = " ".join(syllables[0] for syllables in readings)
                output.write(f"{phrase}\t{pronunciation}\n")


if __name__ == "__main__":
    main()
