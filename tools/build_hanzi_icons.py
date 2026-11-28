"""Build the offline character illustrations with Pillow and resvg-py.

    python tools/build_hanzi_icons.py app/src/main/assets/hanzi-icons --openmoji path/to/openmoji-svg-color.zip

Use the OpenMoji 17.0.0 color SVG archive. The first 50 pictures are original
Pillow drawings. Later batches are composed in the same palette from illustrated
props and are described in hanzi_scenes/*.tsv.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw


INK = "#363a34"
CREAM = "#fff4d5"
WHITE = "#fffdf3"
YELLOW = "#ffd166"
ORANGE = "#f8a75e"
RED = "#ef7864"
PINK = "#ffb4ac"
GREEN = "#90c777"
LEAF = "#4b9466"
BLUE = "#89cee7"
DEEP_BLUE = "#4998bd"
LILAC = "#b6a6df"
TAN = "#dbab76"
BROWN = "#ae7553"
STONE = "#abb4bb"
SCALE = 6
SIZE = 160
PICTURES = {}


class Drawing:
    """Round outlines and a shared palette keep small pictures legible."""

    def __init__(self):
        self.image = Image.new("RGBA", (64 * SCALE, 64 * SCALE))
        self.draw = ImageDraw.Draw(self.image)

    def oval(self, bounds, fill, outline=INK, width=2.1):
        self.draw.ellipse(self.scaled(bounds), fill, outline, round(width * SCALE))

    def box(self, bounds, fill, radius=3, outline=INK, width=2.1):
        self.draw.rounded_rectangle(self.scaled(bounds), round(radius * SCALE),
                                    fill, outline, round(width * SCALE))

    def line(self, points, fill=INK, width=2.1):
        pixels = [self.scaled(point) for point in points]
        self.draw.line(pixels, fill, round(width * SCALE), joint="curve")
        radius = width * SCALE / 2
        for x, y in (pixels[0], pixels[-1]):
            self.draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill)

    def shape(self, points, fill, outline=INK, width=2.1):
        self.draw.polygon([self.scaled(point) for point in points], fill)
        if outline:
            self.line([*points, points[0]], outline, width)

    def arc(self, bounds, start, end, fill=INK, width=2.1):
        self.draw.arc(self.scaled(bounds), start, end, fill, round(width * SCALE))

    def dot(self, x, y, radius=1.5, fill=INK):
        self.oval((x - radius, y - radius, x + radius, y + radius), fill, None)

    @staticmethod
    def scaled(coordinates):
        return tuple(round(value * SCALE) for value in coordinates)


def picture(character, caption):
    def register(draw):
        PICTURES[character] = (caption, draw)
        return draw
    return register


@picture("日", "太阳")
def sun(d):
    for start, end in [((32, 5), (32, 11)), ((32, 53), (32, 59)),
                       ((5, 32), (11, 32)), ((53, 32), (59, 32)),
                       ((12, 12), (17, 17)), ((47, 47), (52, 52)),
                       ((12, 52), (17, 47)), ((47, 17), (52, 12))]:
        d.line([start, end], BROWN, 2.8)
    d.oval((15, 15, 49, 49), YELLOW)
    d.arc((20, 20, 43, 44), 202, 277, CREAM, 2.5)


@picture("月", "月亮")
def moon(d):
    d.shape([(40, 8), (31, 9), (22, 13), (15, 20), (11, 30), (12, 41),
             (17, 49), (25, 54), (35, 55), (45, 52), (52, 45), (56, 36),
             (49, 38), (41, 37), (34, 32), (31, 25), (32, 18), (35, 12)], YELLOW)
    d.line([(15, 34), (17, 42), (22, 47)], CREAM, 2.6)
    d.dot(50, 18, 2.2, DEEP_BLUE)


@picture("星", "星星")
def star(d):
    d.shape([(32, 8), (39, 23), (56, 25), (44, 37), (47, 54),
             (32, 46), (17, 54), (20, 37), (8, 25), (25, 23)], YELLOW)
    d.line([(28, 26), (32, 18), (35, 25)], CREAM, 2.5)
    d.dot(10, 46, 2, DEEP_BLUE)
    d.dot(53, 14, 2, DEEP_BLUE)


@picture("山", "高山")
def mountain(d):
    d.shape([(5, 53), (24, 19), (29, 24), (37, 10), (59, 53)], BLUE)
    d.shape([(27, 28), (37, 10), (47, 30), (42, 28), (38, 32), (34, 27)], WHITE)
    d.shape([(5, 53), (19, 32), (34, 53)], GREEN)


def drop(d, x, y, scale=1):
    points = [(0, -19), (-7, -9), (-12, -1), (-13, 5), (-11, 11), (-6, 15),
              (0, 17), (6, 15), (11, 11), (13, 5), (12, -1), (7, -9)]
    d.shape([(x + px * scale, y + py * scale) for px, py in points], BLUE)
    d.line([(x - 7 * scale, y + scale), (x - 7 * scale, y + 5 * scale),
            (x - 5 * scale, y + 8 * scale)], WHITE, 2.3)


@picture("水", "水滴")
def water(d):
    drop(d, 30, 30, 1.18)
    d.arc((9, 44, 51, 57), 12, 168, DEEP_BLUE, 2.7)
    d.dot(49, 25, 2.2, DEEP_BLUE)


@picture("火", "火苗")
def fire(d):
    d.shape([(33, 7), (37, 17), (36, 27), (42, 25), (46, 19), (51, 30),
             (53, 39), (50, 48), (43, 54), (34, 57), (23, 55), (15, 50),
             (11, 41), (13, 31), (21, 23), (20, 33), (26, 29), (30, 20)], RED)
    d.shape([(33, 30), (35, 39), (40, 37), (43, 44), (39, 51),
             (32, 53), (25, 51), (22, 45), (25, 39)], YELLOW, BROWN)


@picture("木", "木头")
def wood(d):
    d.shape([(16, 24), (44, 12), (50, 13), (55, 20), (56, 29), (54, 38),
             (25, 54), (16, 48)], BROWN)
    d.line([(30, 31), (50, 21)], TAN, 2.2)
    d.line([(34, 41), (53, 31)], TAN, 2.2)
    d.oval((8, 23, 35, 54), TAN)
    d.oval((14, 29, 29, 48), YELLOW, BROWN, 1.6)
    d.arc((18, 34, 25, 43), 55, 295, BROWN, 1.5)


@picture("林", "树林")
def woods(d):
    d.box((42, 36, 47, 56), BROWN, 2)
    d.shape([(44, 8), (32, 26), (37, 26), (29, 40), (59, 40), (51, 26), (55, 26)], LEAF)
    d.box((20, 42, 26, 57), TAN, 2)
    d.oval((7, 17, 38, 46), GREEN)
    d.line([(22, 50), (22, 31), (28, 28)])


@picture("草", "小草")
def grass(d):
    d.shape([(32, 53), (21, 49), (13, 36), (6, 31), (18, 33), (25, 41),
             (22, 25), (16, 15), (25, 19), (31, 30), (33, 16), (40, 9),
             (38, 26), (37, 40), (46, 25), (56, 22), (48, 36), (45, 47),
             (40, 53)], GREEN)
    d.line([(33, 49), (33, 34)], LEAF, 1.8)
    d.line([(12, 55), (52, 55)], BROWN, 2.7)


@picture("花", "花朵")
def flower(d):
    d.line([(32, 28), (32, 56)], LEAF, 3)
    d.shape([(32, 51), (24, 40), (15, 39), (20, 47)], GREEN)
    d.shape([(32, 55), (40, 44), (50, 42), (45, 51)], GREEN)
    for bounds in [(25, 7, 39, 25), (32, 15, 51, 29), (32, 24, 46, 41),
                   (18, 24, 32, 41), (13, 15, 32, 29)]:
        d.oval(bounds, PINK)
    d.oval((24, 17, 40, 33), YELLOW)


def cloud_shape(d, y, fill):
    points = [(9, 30), (6, 26), (6, 21), (9, 17), (14, 15), (19, 15),
              (21, 10), (25, 6), (32, 5), (39, 7), (44, 12), (46, 17),
              (51, 17), (56, 20), (58, 25), (56, 29), (51, 31), (13, 31)]
    d.shape([(x, py + y) for x, py in points], fill)


@picture("雨", "下雨")
def rain(d):
    cloud_shape(d, 6, STONE)
    for x, y in [(15, 43), (31, 45), (48, 43), (22, 53), (40, 54)]:
        d.line([(x, y), (x - 3, y + 5)], DEEP_BLUE, 3.2)


@picture("雪", "雪花")
def snow(d):
    for rays in [[(32, 8), (32, 56)], [(11, 20), (53, 44)], [(11, 44), (53, 20)],
                 [(25, 13), (32, 21), (39, 13)], [(25, 51), (32, 43), (39, 51)],
                 [(11, 28), (22, 27), (18, 17)], [(53, 36), (42, 37), (46, 47)],
                 [(11, 36), (22, 37), (18, 47)], [(53, 28), (42, 27), (46, 17)]]:
        d.line(rays, DEEP_BLUE, 2.9)
    for x, y in [(16, 10), (48, 10), (16, 54), (48, 54)]:
        d.dot(x, y, 2, BLUE)


@picture("云", "白云")
def cloud(d):
    cloud_shape(d, 13, WHITE)
    d.arc((12, 31, 47, 41), 35, 150, DEEP_BLUE, 2.6)


@picture("风", "刮风")
def wind(d):
    for points in [[(7, 19), (34, 19), (39, 17), (39, 13), (35, 11), (31, 13)],
                   [(9, 28), (51, 28), (56, 25), (55, 21), (51, 19), (47, 21)],
                   [(7, 37), (33, 37), (38, 40), (38, 44), (34, 47), (30, 44)]]:
        d.line(points, DEEP_BLUE, 3)
    d.shape([(43, 53), (47, 45), (56, 43), (53, 51), (49, 54)], GREEN)
    d.line([(42, 55), (50, 48)], LEAF, 1.7)


@picture("石", "石头")
def rock(d):
    d.shape([(7, 45), (10, 33), (22, 20), (36, 16), (47, 24), (55, 40),
             (52, 48), (44, 52), (17, 52)], STONE)
    d.shape([(10, 33), (22, 20), (36, 16), (42, 29), (28, 35), (18, 41)], "#dce3e6")
    d.line([(28, 35), (32, 47)], "#69737a", 1.8)


@picture("海", "大海")
def sea(d):
    d.oval((40, 11, 52, 23), YELLOW, BROWN, 1.6)
    d.shape([(6, 36), (12, 32), (19, 32), (26, 37), (33, 37), (39, 33),
             (47, 30), (53, 33), (58, 34), (58, 51), (6, 51)], BLUE)
    d.shape([(7, 44), (14, 40), (22, 41), (29, 45), (36, 45), (43, 40),
             (50, 39), (57, 42), (57, 50), (7, 50)], DEEP_BLUE, None)
    d.line([(10, 44), (15, 41), (21, 42), (29, 46), (36, 46),
            (44, 42), (51, 41), (54, 43)], WHITE, 2.5)


@picture("河", "小河")
def river(d):
    d.box((6, 9, 58, 55), GREEN, 7)
    d.shape([(38, 10), (26, 18), (24, 23), (31, 29), (44, 32),
             (48, 39), (43, 46), (26, 54), (14, 54), (26, 44), (29, 39),
             (27, 36), (15, 30), (11, 23), (16, 15), (25, 10)], BLUE)
    d.line([(20, 51), (32, 42), (36, 37), (32, 33)], WHITE, 2.3)
    d.dot(47, 23, 2.2, LEAF)


@picture("田", "农田")
def field(d):
    d.shape([(5, 54), (18, 24), (46, 24), (59, 54)], TAN)
    for x, end in [(25, 17), (33, 32), (41, 47)]:
        d.line([(x, 30), (end, 51)], BROWN, 2)
    for x, y in [(24, 28), (33, 28), (41, 28), (21, 36), (33, 36),
                 (44, 36), (17, 46), (32, 46), (47, 46)]:
        d.line([(x - 4, y - 4), (x, y), (x + 4, y - 4)], LEAF, 2.8)
    d.oval((43, 8, 53, 18), YELLOW, BROWN, 1.6)


@picture("土", "泥土")
def soil(d):
    d.shape([(7, 53), (11, 43), (18, 39), (27, 30), (38, 31), (46, 39),
             (55, 43), (58, 53)], BROWN)
    d.line([(32, 35), (33, 20)], LEAF, 2.5)
    d.shape([(33, 24), (25, 22), (20, 14), (29, 14), (33, 18)], GREEN)
    d.shape([(33, 20), (36, 13), (44, 10), (43, 17), (39, 21)], GREEN)
    for x, y in [(18, 47), (26, 40), (37, 47), (46, 45)]:
        d.dot(x, y, 1.9, CREAM)


@picture("冰", "冰块")
def ice(d):
    d.shape([(10, 19), (31, 9), (53, 18), (32, 30)], "#c2ecfb")
    d.shape([(10, 19), (32, 30), (31, 54), (11, 44)], BLUE)
    d.shape([(32, 30), (53, 18), (52, 43), (31, 54)], DEEP_BLUE)
    d.line([(17, 26), (17, 36)], WHITE, 2.5)
    d.dot(24, 43, 1.9, WHITE)


@picture("人", "一个人")
def person(d):
    d.oval((24, 6, 40, 22), TAN)
    d.dot(29, 13, 1.1)
    d.dot(35, 13, 1.1)
    d.arc((29, 14, 35, 19), 30, 150, BROWN, 1.2)
    d.shape([(24, 23), (40, 23), (48, 37), (43, 41), (39, 35), (39, 56),
             (33, 56), (32, 43), (31, 56), (25, 56), (25, 35), (21, 41),
             (16, 37)], BLUE)


@picture("手", "小手")
def hand(d):
    d.shape([(22, 55), (21, 47), (12, 36), (11, 31), (14, 28), (18, 29),
             (24, 35), (23, 14), (25, 10), (29, 10), (31, 15), (31, 27),
             (32, 9), (35, 6), (39, 8), (40, 12), (39, 27), (43, 13),
             (47, 12), (50, 16), (48, 30), (51, 22), (55, 22), (57, 26),
             (53, 43), (48, 49), (47, 55)], TAN)
    d.arc((22, 35, 45, 49), 201, 285, BROWN, 1.9)


@picture("口", "嘴巴")
def mouth(d):
    d.shape([(7, 29), (16, 22), (23, 20), (32, 24), (41, 20), (48, 22),
             (57, 29), (50, 38), (42, 43), (32, 45), (22, 43), (14, 38)], RED)
    d.shape([(13, 30), (22, 29), (32, 31), (43, 29), (51, 30), (43, 36),
             (32, 38), (21, 36)], WHITE)


@picture("耳", "耳朵")
def ear(d):
    d.shape([(17, 34), (13, 27), (14, 19), (18, 12), (24, 8), (33, 7),
             (41, 9), (47, 14), (50, 21), (49, 31), (44, 39), (37, 44),
             (34, 53), (28, 57), (22, 56), (18, 51), (18, 45), (22, 40)], TAN)
    d.line([(22, 26), (23, 21), (28, 17), (35, 17), (41, 22), (41, 29),
            (36, 35), (30, 37), (28, 44)], BROWN, 2.6)
    d.line([(29, 36), (28, 30), (32, 27), (36, 28)], BROWN, 2.1)


@picture("目", "眼睛")
def eye(d):
    d.shape([(5, 32), (12, 23), (21, 18), (32, 16), (43, 18), (52, 23),
             (59, 32), (52, 41), (43, 46), (32, 48), (21, 46), (12, 41)], WHITE)
    d.oval((20, 20, 44, 44), BLUE)
    d.dot(32, 32, 6.4)
    d.dot(34, 29, 2.6, WHITE)


@picture("足", "脚丫")
def foot(d):
    d.shape([(17, 29), (14, 24), (14, 17), (18, 11), (23, 11), (27, 15),
             (27, 21), (29, 14), (33, 13), (36, 16), (36, 22), (39, 17),
             (43, 17), (45, 21), (44, 26), (48, 23), (51, 25), (50, 30),
             (53, 30), (54, 34), (50, 39), (43, 42), (37, 46), (31, 54),
             (26, 57), (20, 56), (16, 52), (16, 46), (20, 37)], TAN)
    d.line([(26, 47), (29, 42), (36, 38)], BROWN, 1.9)


@picture("牙", "牙齿")
def tooth(d):
    d.shape([(14, 14), (21, 9), (27, 9), (32, 12), (38, 9), (44, 9),
             (51, 14), (53, 22), (50, 32), (46, 40), (42, 53), (38, 55),
             (35, 49), (34, 39), (32, 36), (29, 40), (28, 50), (25, 55),
             (21, 52), (17, 39), (13, 32), (11, 22)], WHITE)
    d.line([(25, 15), (32, 18), (39, 15)], DEEP_BLUE, 1.9)


@picture("牛", "奶牛")
def cow(d):
    d.shape([(19, 25), (12, 21), (10, 16), (11, 9), (16, 16), (23, 18)], CREAM)
    d.shape([(45, 25), (52, 21), (54, 16), (53, 9), (48, 16), (41, 18)], CREAM)
    d.oval((6, 23, 23, 34), WHITE)
    d.oval((41, 23, 58, 34), WHITE)
    d.oval((16, 15, 48, 54), WHITE)
    d.oval((18, 24, 29, 39), STONE, None)
    d.oval((15, 36, 49, 54), PINK)
    for x in (24, 40):
        d.dot(x, 29, 1.9)
        d.dot(x, 44, 2, BROWN)


@picture("马", "小马")
def horse(d):
    d.shape([(27, 19), (34, 15), (42, 16), (50, 23), (53, 46),
             (47, 54), (29, 53), (22, 41)], BROWN)
    d.shape([(24, 17), (26, 9), (30, 8), (34, 16), (40, 20), (42, 27),
             (38, 34), (27, 40), (23, 48), (16, 50), (9, 45), (9, 39),
             (16, 27)], TAN)
    d.shape([(26, 18), (34, 16), (41, 21), (41, 27), (34, 25),
             (33, 22), (27, 26)], BROWN)
    d.dot(24, 29, 2.1)
    d.dot(14, 41, 1.6)


@picture("羊", "绵羊")
def sheep(d):
    for x in (24, 40):
        d.box((x - 3, 42, x + 3, 56), STONE, 2)
    d.shape([(8, 28), (9, 20), (15, 17), (17, 12), (25, 10), (32, 14),
             (39, 10), (46, 12), (49, 17), (55, 20), (57, 27), (54, 33),
             (56, 40), (51, 46), (44, 46), (38, 51), (32, 49), (25, 51),
             (19, 46), (13, 45), (8, 40), (10, 34)], WHITE)
    d.oval((16, 25, 26, 33), TAN)
    d.oval((38, 25, 48, 33), TAN)
    d.oval((21, 21, 43, 43), TAN)
    d.dot(27, 30)
    d.dot(37, 30)
    d.arc((28, 33, 36, 39), 20, 160)


@picture("鱼", "小鱼")
def fish(d):
    d.shape([(40, 30), (55, 20), (55, 44), (40, 36)], ORANGE)
    d.shape([(6, 32), (12, 23), (20, 18), (29, 18), (38, 22), (46, 32),
             (38, 42), (29, 46), (20, 46), (12, 41)], BLUE)
    d.arc((18, 22, 31, 42), -65, 65)
    d.dot(16, 30, 2.3)
    d.line([(34, 30), (36, 32), (34, 34)], DEEP_BLUE, 2.3)


@picture("鸟", "小鸟")
def bird(d):
    d.line([(29, 46), (28, 54), (23, 54)], BROWN, 2.4)
    d.line([(36, 46), (35, 54), (40, 54)], BROWN, 2.4)
    d.shape([(20, 32), (8, 27), (12, 39), (23, 43)], DEEP_BLUE)
    d.shape([(43, 21), (57, 25), (46, 30)], ORANGE)
    d.shape([(18, 37), (22, 27), (27, 23), (28, 18), (33, 12), (40, 11),
             (46, 15), (49, 23), (47, 33), (43, 43), (36, 48),
             (25, 47), (19, 43)], BLUE)
    d.shape([(26, 33), (37, 32), (35, 38), (28, 42), (21, 42)], DEEP_BLUE)
    d.dot(42, 22, 2.1)


@picture("虫", "毛毛虫")
def bug(d):
    for x, y in [(13, 40), (23, 43), (34, 42), (44, 37)]:
        d.oval((x - 7, y - 7, x + 7, y + 7), GREEN)
        d.line([(x, y + 7), (x - 1, y + 10)], LEAF, 2.2)
    d.line([(44, 24), (41, 16)], INK, 2)
    d.line([(51, 24), (56, 18)], INK, 2)
    d.dot(41, 15, 2, LEAF)
    d.dot(56, 17, 2, LEAF)
    d.oval((37, 21, 57, 41), YELLOW)
    d.dot(44, 30)
    d.dot(51, 30)
    d.arc((44, 32, 51, 37), 15, 165, INK, 1.5)


@picture("狗", "小狗")
def dog(d):
    d.oval((13, 12, 51, 54), TAN)
    d.shape([(20, 13), (13, 13), (8, 22), (6, 34), (10, 42), (16, 39),
             (18, 27), (25, 17)], BROWN)
    d.shape([(44, 13), (51, 13), (56, 22), (58, 34), (54, 42), (48, 39),
             (46, 27), (39, 17)], BROWN)
    d.oval((20, 33, 44, 51), CREAM)
    d.dot(24, 28, 2)
    d.dot(40, 28, 2)
    d.oval((27, 35, 37, 41), INK, None)
    d.line([(28, 46), (32, 43), (36, 46)], INK, 1.6)


@picture("猫", "小猫")
def cat(d):
    d.shape([(10, 35), (13, 12), (24, 21), (40, 21), (51, 12), (54, 35),
             (53, 44), (46, 51), (32, 54), (18, 51), (11, 44)], ORANGE)
    d.shape([(15, 27), (16, 18), (22, 24)], PINK, None)
    d.shape([(49, 27), (48, 18), (42, 24)], PINK, None)
    d.dot(23, 34, 2.1)
    d.dot(41, 34, 2.1)
    d.shape([(28, 39), (36, 39), (32, 43)], BROWN)
    d.line([(26, 46), (32, 43), (38, 46)], INK, 1.6)
    for start, end in [((6, 35), (17, 39)), ((6, 44), (17, 43)),
                       ((47, 39), (58, 35)), ((47, 43), (58, 44))]:
        d.line([start, end], BROWN, 1.8)


@picture("瓜", "西瓜")
def watermelon(d):
    d.shape([(6, 23), (58, 23), (56, 36), (50, 46), (41, 52), (32, 54),
             (23, 52), (14, 46), (8, 36)], LEAF)
    d.shape([(8, 23), (56, 23), (53, 35), (47, 43), (40, 48),
             (32, 50), (24, 48), (17, 43), (11, 35)], RED)
    for x, y in [(19, 30), (32, 32), (45, 30), (26, 39), (38, 39)]:
        d.oval((x - 1.4, y - 2, x + 1.4, y + 2), INK, None)


@picture("米", "大米")
def rice(d):
    d.shape([(14, 18), (39, 18), (44, 28), (48, 43), (47, 51), (9, 51),
             (7, 43), (10, 30)], TAN)
    d.oval((13, 13, 40, 25), CREAM)
    d.oval((18, 31, 37, 45), CREAM, BROWN, 1.5)
    for x, y in [(23, 36), (27, 40), (32, 36), (47, 54), (55, 50), (56, 57)]:
        d.oval((x - 1.8, y - 3.2, x + 1.8, y + 3.2), WHITE, BROWN, 1.2)


@picture("豆", "豆子")
def bean(d):
    d.shape([(8, 39), (11, 28), (20, 21), (30, 20), (37, 21), (46, 16),
             (56, 10), (55, 23), (50, 34), (42, 43), (30, 48),
             (19, 48), (12, 45)], GREEN)
    for x, y in [(19, 36), (30, 34), (41, 29)]:
        d.oval((x - 4, y - 4, x + 4, y + 4), CREAM, LEAF, 1.6)
    d.oval((45, 45, 55, 54), GREEN)


@picture("饭", "米饭")
def meal(d):
    d.line([(29, 29), (54, 8)], BROWN, 2.8)
    d.line([(36, 32), (58, 13)], BROWN, 2.8)
    d.shape([(10, 35), (11, 29), (17, 26), (20, 21), (28, 19), (36, 22),
             (42, 23), (49, 28), (53, 35)], WHITE)
    d.shape([(7, 35), (57, 35), (53, 45), (46, 51), (38, 54),
             (26, 54), (18, 51), (11, 45)], BLUE)
    d.line([(23, 55), (41, 55)], INK, 2.3)
    d.line([(15, 42), (49, 42)], WHITE, 2.1)


@picture("奶", "牛奶")
def milk(d):
    d.shape([(17, 24), (22, 11), (41, 11), (48, 24), (48, 56), (17, 56)], WHITE)
    d.box((21, 7, 43, 15), BLUE, 2)
    d.shape([(17, 24), (48, 24), (42, 18), (23, 18)], BLUE)
    d.box((22, 30, 43, 49), CREAM, 4, DEEP_BLUE, 1.7)
    d.oval((26, 33, 39, 45), WHITE, INK, 1.4)
    d.oval((27, 39, 38, 45), PINK, None)
    d.dot(30, 37, 1.1)
    d.dot(35, 37, 1.1)


@picture("门", "房门")
def door(d):
    d.box((13, 8, 51, 57), TAN, 3)
    d.box((19, 13, 45, 57), ORANGE, 2)
    d.box((24, 18, 40, 34), CREAM, 2)
    d.dot(38, 42, 2.2)
    d.line([(8, 57), (56, 57)], BROWN, 2.5)


@picture("车", "小汽车")
def car(d):
    d.shape([(16, 30), (22, 19), (28, 16), (43, 16), (48, 20), (54, 32)], BLUE)
    d.line([(36, 17), (36, 32)], width=2)
    d.box((6, 30, 59, 47), RED, 5)
    d.oval((13, 40, 26, 53), INK)
    d.oval((40, 40, 53, 53), INK)
    d.dot(19.5, 46.5, 2.6, WHITE)
    d.dot(46.5, 46.5, 2.6, WHITE)
    d.box((8, 34, 15, 39), YELLOW, 2, None)


@picture("书", "一本书")
def book(d):
    d.shape([(6, 18), (17, 15), (27, 17), (32, 20), (38, 17), (48, 15),
             (58, 18), (58, 50), (48, 49), (37, 51), (32, 54), (26, 51),
             (16, 49), (6, 50)], LEAF)
    d.shape([(9, 14), (17, 12), (26, 14), (32, 18), (38, 14), (47, 12),
             (55, 14), (55, 45), (46, 44), (38, 46), (32, 49),
             (25, 46), (17, 44), (9, 45)], WHITE)
    d.line([(32, 19), (32, 47)], LEAF, 1.8)
    for y in (23, 31, 38):
        d.line([(15, y), (20, y), (26, y + 2)], DEEP_BLUE, 1.6)
        d.line([(38, y + 2), (44, y), (49, y)], DEEP_BLUE, 1.6)


@picture("笔", "铅笔")
def pencil(d):
    d.shape([(12, 41), (43, 10), (50, 8), (56, 14), (54, 21), (23, 52)], PINK)
    d.shape([(12, 41), (40, 13), (51, 24), (23, 52)], YELLOW)
    d.line([(18, 46), (45, 19)], ORANGE, 2.4)
    d.shape([(12, 41), (23, 52), (6, 58)], TAN)
    d.shape([(8, 51), (13, 56), (6, 58)], INK)


@picture("刀", "小刀")
def knife(d):
    d.shape([(25, 31), (45, 11), (51, 9), (56, 11), (55, 18), (50, 25),
             (34, 40)], STONE)
    d.line([(33, 32), (49, 17)], WHITE, 2.6)
    d.shape([(25, 30), (35, 40), (20, 55), (13, 56), (8, 51), (9, 46)], LEAF)
    d.dot(20, 45, 2, WHITE)


@picture("巾", "毛巾")
def towel(d):
    d.line([(8, 13), (56, 13)], BROWN, 4)
    d.shape([(16, 14), (21, 10), (44, 10), (48, 13), (48, 50), (43, 55),
             (36, 53), (30, 55), (24, 53), (18, 55), (14, 52), (14, 18)], LILAC)
    d.line([(41, 14), (41, 46)], "#78679d", 2)
    d.line([(18, 45), (37, 45)], WHITE, 3)
    d.line([(18, 39), (37, 39)], WHITE, 3)


@picture("船", "帆船")
def boat(d):
    d.line([(33, 8), (33, 44)], BROWN, 2.7)
    d.shape([(29, 12), (29, 37), (12, 37)], WHITE)
    d.shape([(37, 19), (48, 38), (37, 38)], YELLOW)
    d.shape([(7, 43), (58, 43), (48, 54), (16, 54)], RED)
    d.line([(7, 58), (15, 56), (24, 58), (33, 56), (43, 58), (54, 56)], DEEP_BLUE, 2.3)


@picture("房", "房子")
def house(d):
    d.box((15, 29, 50, 55), CREAM, 2)
    d.shape([(6, 31), (32, 8), (58, 31)], RED)
    d.box((22, 36, 32, 55), TAN, 1.5)
    d.box((37, 36, 45, 45), BLUE, 1.5)
    d.dot(29, 47, 1.1)
    d.line([(10, 56), (54, 56)], LEAF, 2.4)


@picture("果", "水果")
def fruit(d):
    d.oval((29, 24, 57, 52), ORANGE)
    d.line([(43, 25), (42, 19), (46, 16)], LEAF, 2.4)
    d.shape([(8, 34), (8, 26), (12, 20), (18, 19), (24, 23), (30, 19),
             (37, 20), (42, 26), (42, 34), (40, 42), (35, 51), (29, 53),
             (24, 50), (19, 53), (13, 50), (10, 43)], RED)
    d.line([(24, 23), (24, 16), (27, 11)], BROWN, 2.5)
    d.shape([(26, 17), (30, 10), (38, 10), (35, 16)], GREEN)
    d.line([(13, 30), (15, 25)], PINK, 2.2)


@picture("竹", "竹子")
def bamboo(d):
    d.box((22, 7, 30, 55), GREEN, 2)
    d.box((37, 15, 44, 57), GREEN, 2)
    for x, y in [(22, 21), (22, 36), (37, 28), (37, 44)]:
        d.line([(x, y), (x + 7, y)], LEAF, 2.1)
    d.shape([(22, 33), (13, 30), (7, 21), (15, 23)], LEAF)
    d.shape([(22, 45), (12, 44), (6, 49), (14, 51)], LEAF)
    d.shape([(44, 36), (49, 28), (57, 25), (56, 31), (51, 36)], LEAF)


def main():
    from hanzi_scene_renderer import SceneRenderer, read_batches

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--openmoji", required=True, type=Path)
    args = parser.parse_args()
    scenes = read_batches(Path(__file__).with_name("hanzi_scenes"), set(PICTURES))

    def original(character):
        drawing = Drawing()
        PICTURES[character][1](drawing)
        return drawing.image.resize((SIZE, SIZE), Image.Resampling.LANCZOS)

    def save(character, caption, icon, compression_method):
        icon.save(args.output / f"{ord(character):x}.webp", quality=84, method=compression_method)
        index.append(f"{character}\t{caption}\n")

    args.output.mkdir(parents=True, exist_ok=True)
    index = []
    for character, (caption, _) in PICTURES.items():
        save(character, caption, original(character), 6)
    with SceneRenderer(args.openmoji, original, set(PICTURES), Drawing) as renderer:
        for character, caption, recipe in scenes:
            try:
                save(character, caption, renderer.render(recipe), 4)
            except (KeyError, ValueError) as error:
                raise ValueError(f"{character} {caption}: {error}") from error
    (args.output / "index.tsv").write_text("".join(index), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
