"""Original drawings for objects and scenes without a suitable stock prop."""

INK = "#363a34"
CREAM = "#fff4d5"
WHITE = "#fffdf3"
YELLOW = "#ffd166"
RED = "#ef7864"
PINK = "#ffb4ac"
GREEN = "#90c777"
LEAF = "#4b9466"
BLUE = "#89cee7"
DEEP_BLUE = "#4998bd"
TAN = "#dbab76"
BROWN = "#ae7553"
STONE = "#abb4bb"

DRAWINGS = {}


def prop(draw):
    DRAWINGS[draw.__name__] = draw
    return draw


@prop
def sky(d):
    d.box((5, 8, 59, 55), BLUE, 8)
    d.oval((36, 15, 49, 28), YELLOW, BROWN, 1.6)
    d.shape([(10, 43), (10, 37), (15, 34), (21, 34), (23, 29), (29, 27),
             (35, 29), (38, 34), (46, 35), (49, 39), (47, 43)], WHITE)


@prop
def sit(d):
    d.line([(19, 23), (19, 44), (40, 44), (40, 54)], BROWN, 3)
    d.line([(19, 43), (19, 55)], BROWN, 3)
    d.oval((24, 9, 38, 23), TAN)
    d.line([(27, 28), (26, 41), (43, 41), (45, 53), (50, 53)], DEEP_BLUE, 7)
    d.line([(28, 28), (33, 34), (42, 34)], TAN, 5)
    d.dot(34, 16, 1.3)


@prop
def desk(d):
    d.box((9, 28, 15, 56), TAN, 2)
    d.box((49, 28, 55, 56), TAN, 2)
    d.box((6, 21, 58, 32), TAN, 2)
    d.box((16, 33, 37, 45), CREAM, 2)
    d.line([(23, 39), (30, 39)], BROWN)
    d.shape([(17, 20), (19, 12), (36, 12), (39, 20)], BLUE)


@prop
def han(d):
    d.box((10, 8, 54, 56), WHITE, 5, DEEP_BLUE)
    d.line([(32, 11), (32, 53)], "#c3e2ed", 1.4)
    d.line([(13, 32), (51, 32)], "#c3e2ed", 1.4)
    d.line([(31, 14), (33, 18)], width=2.8)
    d.line([(20, 24), (21, 20), (45, 20), (43, 24)], width=2.8)
    d.line([(24, 29), (40, 29), (32, 34), (33, 47), (31, 49), (27, 47)], width=2.8)
    d.line([(20, 39), (45, 39)], width=2.8)


@prop
def crow(d):
    d.line([(26, 45), (24, 55), (19, 55)], BROWN, 2.5)
    d.line([(34, 44), (34, 55), (41, 55)], BROWN, 2.5)
    d.shape([(12, 45), (20, 30), (27, 25), (28, 17), (34, 10), (43, 10),
             (50, 16), (57, 20), (50, 25), (46, 35), (40, 44), (30, 49)], "#51555b")
    d.shape([(15, 45), (27, 32), (40, 29), (36, 40), (29, 47)], "#798186")
    d.dot(43, 19, 2, WHITE)


@prop
def peel(d):
    d.shape([(16, 27), (23, 17), (31, 18), (36, 22), (45, 18), (52, 24),
             (53, 36), (47, 48), (39, 52), (33, 48), (27, 51), (21, 45)], CREAM)
    d.line([(34, 22), (35, 13), (39, 9)], BROWN, 2.6)
    d.line([(24, 25), (18, 31), (10, 36), (9, 43), (12, 49), (16, 49), (20, 45)], RED, 5)
    d.dot(39, 34, 1.6, BROWN)


@prop
def dust(d):
    d.oval((7, 36, 57, 54), "#e6e1d7", STONE, 1.5)
    for x, y, radius in [(17, 44, 2), (26, 48, 2.5), (33, 41, 2), (48, 44, 2),
                         (21, 18, 2.4), (36, 29, 2.6), (45, 12, 1.8), (11, 27, 1.9)]:
        d.dot(x, y, radius, "#737c7a")
    d.line([(17, 31), (22, 27), (27, 28)], STONE, 1.8)


@prop
def gold(d):
    d.shape([(9, 34), (19, 18), (44, 18), (56, 34), (50, 46), (13, 46)], YELLOW)
    d.line([(9, 34), (56, 34)])
    d.line([(20, 23), (29, 23), (24, 30)], CREAM, 2.6)
    d.line([(15, 39), (49, 39)], "#e19842")


def location(d, inside):
    d.box((9, 14, 49, 50), "#f5ead3", 3)
    d.box((15, 20, 43, 44), WHITE, 3, "#69826f")
    if inside:
        d.oval((23, 25, 35, 37), RED)
    else:
        d.oval((44, 43, 58, 57), RED)


@prop
def inside(d):
    location(d, True)


@prop
def outside(d):
    location(d, False)


@prop
def willow(d):
    d.line([(26, 57), (31, 41), (31, 27), (36, 15)], BROWN, 5)
    d.shape([(9, 26), (14, 14), (25, 8), (36, 8), (49, 13), (57, 24),
             (54, 32), (51, 24), (49, 46), (43, 29), (38, 43), (36, 24),
             (28, 48), (25, 25), (17, 43), (16, 26), (9, 35)], GREEN)
    d.line([(17, 57), (43, 57)], LEAF, 2)


@prop
def open_door(d):
    d.box((11, 8, 48, 56), TAN, 3)
    d.box((16, 13, 43, 55), "#e5ded0", 2)
    d.shape([(21, 12), (53, 6), (53, 55), (21, 58)], "#f8a75e")
    d.dot(28, 37, 2.1)


@prop
def grassland(d):
    d.oval((37, 10, 50, 23), YELLOW, BROWN, 1.6)
    d.shape([(5, 42), (15, 31), (27, 28), (38, 30), (49, 26), (59, 33),
             (59, 54), (5, 54)], GREEN)
    d.line([(11, 42), (22, 37), (34, 38), (46, 34), (55, 37)], LEAF, 2.6)
    d.line([(17, 49), (26, 46), (41, 47)], LEAF, 2)


@prop
def bend(d):
    d.shape([(5, 49), (16, 37), (39, 31), (42, 25), (38, 19), (23, 16),
             (25, 8), (42, 11), (52, 16), (57, 24), (53, 35), (44, 41),
             (25, 45), (16, 56)], STONE)
    d.line([(11, 50), (21, 41), (33, 38)], WHITE, 2.5)
    d.line([(42, 35), (49, 28), (48, 22)], WHITE, 2.5)
    d.line([(41, 16), (29, 12)], WHITE, 2.5)


@prop
def head(d):
    d.oval((14, 8, 50, 55), TAN)
    d.shape([(16, 32), (13, 20), (20, 11), (30, 7), (41, 10), (50, 19),
             (50, 28), (43, 22), (33, 21), (26, 25)], BROWN)
    d.dot(26, 34, 2)
    d.dot(39, 34, 2)
    d.arc((26, 36, 39, 46), 20, 160, BROWN)


@prop
def shadow(d):
    d.oval((34, 5, 50, 21), YELLOW, BROWN, 1.5)
    d.shape([(24, 16), (32, 16), (33, 38), (30, 43), (15, 43),
             (15, 36), (22, 35)], GREEN)
    d.shape([(15, 44), (31, 44), (44, 51), (57, 52), (57, 56), (38, 56),
             (24, 51), (15, 51)], STONE, None)


@prop
def tail(d):
    d.line([(29, 39), (43, 37), (51, 30), (52, 23), (48, 16)], INK, 7)
    d.line([(29, 39), (43, 37), (51, 30), (52, 23), (48, 16)], "#f8a75e", 3.7)
    d.box((17, 34, 37, 51), TAN, 8)
    d.shape([(8, 34), (9, 21), (15, 26), (22, 25), (28, 21), (29, 36),
             (24, 43), (15, 43), (8, 39)], TAN)
    d.dot(15, 34)
    d.dot(23, 34)
    d.line([(15, 54), (37, 54)], BROWN, 2)


@prop
def fish_tail(d):
    d.oval((7, 19, 42, 44), BLUE)
    d.shape([(40, 31), (55, 19), (55, 44)], "#f8a75e")
    d.dot(16, 28, 2)
    d.arc((14, 8, 59, 55), -60, 62, RED, 2.6)


@prop
def pencil_tip(d):
    d.shape([(20, 38), (44, 10), (55, 20), (30, 48)], YELLOW)
    d.shape([(20, 38), (30, 48), (10, 56)], TAN)
    d.shape([(13, 50), (17, 53), (10, 56)], INK)
    d.arc((5, 35, 42, 60), 24, 174, RED, 2.9)


@prop
def cow_horn(d):
    d.shape([(21, 24), (12, 17), (11, 10), (13, 7), (17, 14), (26, 18)], YELLOW)
    d.shape([(43, 24), (52, 17), (53, 10), (51, 7), (47, 14), (38, 18)], YELLOW)
    d.oval((13, 22, 51, 48), WHITE)
    d.oval((17, 35, 47, 51), PINK)
    d.dot(25, 31, 1.8)
    d.dot(40, 31, 1.8)
    d.arc((6, 4, 29, 24), 168, 310, RED, 2.1)
    d.arc((36, 4, 59, 24), 235, 370, RED, 2.1)


@prop
def lengths(d):
    d.box((9, 18, 28, 27), "#f8a75e", 2)
    d.box((9, 36, 55, 45), BLUE, 2)
    d.line([(8, 13), (8, 50)], STONE, 1.5)


@prop
def firecrackers(d):
    for x, y in [(13, 37), (31, 28), (47, 38)]:
        d.box((x-6, y-9, x+6, y+13), RED, 2)
        d.line([(x-4, y-3), (x+4, y-3)], YELLOW, 2)
        d.line([(x, y-9), (x, y-14)], BROWN, 1.7)
    for dx, dy in [(6, 0), (-6, 0), (0, 6), (0, -6), (4, -4), (-4, 4)]:
        d.line([(30 + dx, 11 + dy), (30 + dx*1.6, 11 + dy*1.6)], "#f8a75e", 2.4)


@prop
def highest(d):
    for x, y, fill in [(9, 36, BLUE), (26, 20, YELLOW), (43, 32, GREEN)]:
        d.box((x, y, x+13, 54), fill, 2)
    d.shape([(32, 9), (29, 14), (35, 14)], RED)


@prop
def pond(d):
    d.oval((6, 23, 58, 51), BLUE)
    d.arc((15, 29, 48, 46), 12, 158, DEEP_BLUE, 2.2)
    d.oval((35, 23, 49, 32), GREEN, LEAF, 1.5)
    d.line([(13, 27), (10, 17)], LEAF)
    d.line([(17, 27), (19, 14)], LEAF)


@prop
def plum(d):
    d.oval((10, 19, 51, 55), "#ad79a8")
    d.line([(31, 21), (33, 13), (39, 9)], BROWN, 2.5)
    d.shape([(35, 14), (42, 9), (52, 9), (47, 15), (40, 17)], GREEN)
    d.arc((15, 24, 42, 51), 185, 250, "#e4afd2", 2.5)


def name_wu(d):
    d.box((10, 11, 54, 54), WHITE, 5, DEEP_BLUE)
    d.box((27, 18, 39, 25), WHITE, 0, INK, 2.4)
    d.line([(22, 32), (43, 32)], width=2.5)
    d.line([(18, 39), (47, 39)], width=2.5)
    d.line([(33, 32), (31, 43), (24, 49), (19, 51)], width=2.5)
    d.line([(33, 40), (40, 47), (47, 50)], width=2.5)


DRAWINGS["name:吴"] = name_wu


@prop
def sum(d):
    d.box((5, 15, 59, 50), CREAM, 6, DEEP_BLUE)
    d.line([(16, 25), (16, 39)])
    d.line([(23, 32), (33, 32)])
    d.line([(28, 27), (28, 37)])
    d.line([(41, 26), (46, 25), (49, 28), (49, 31), (41, 38), (49, 38)])


@prop
def party(d):
    d.line([(9, 12), (9, 55)], INK, 2.7)
    d.shape([(9, 13), (54, 13), (54, 43), (9, 43)], "#d84a47")
    d.arc((22, 18, 44, 38), -85, 127, YELLOW, 3.5)
    d.line([(24, 37), (35, 24)], YELLOW, 3.2)
    d.line([(24, 23), (30, 19), (35, 22)], YELLOW, 3.1)


@prop
def well(d):
    d.box((12, 27, 52, 52), STONE, 7)
    d.oval((11, 22, 53, 38), "#bfe7f4")
    d.oval((18, 26, 46, 33), DEEP_BLUE)
    d.line([(15, 42), (49, 42)], "#737c7a", 1.7)
    d.line([(32, 42), (32, 51)], "#737c7a", 1.7)
    d.line([(15, 26), (15, 13), (49, 13), (49, 26)], BROWN, 3.2)
    d.line([(31, 13), (31, 25)], BROWN, 2.1)


@prop
def tiananmen(d):
    d.box((10, 38, 54, 55), RED, 1)
    for x in (18, 27, 37, 46):
        d.box((x-2.5, 44, x+2.5, 55), "#a83f38", 2)
    d.box((17, 24, 47, 37), RED, 0)
    d.shape([(8, 25), (19, 21), (23, 16), (41, 16), (45, 21), (56, 25)], YELLOW)
    d.shape([(15, 16), (24, 12), (29, 9), (35, 9), (40, 12), (49, 16)], YELLOW)
    d.dot(32, 30, 2.3, CREAM)


@prop
def playground(d):
    d.box((6, 14, 58, 51), RED, 18)
    d.box((13, 20, 51, 45), GREEN, 12, WHITE, 1.8)
    d.line([(32, 23), (32, 42)], WHITE, 1.6)
    d.oval((27, 28, 37, 37), GREEN, WHITE, 1.6)


@prop
def queue(d):
    for x, y in [(12, 38), (30, 25), (48, 12)]:
        d.oval((x-5, y, x+5, y+10), TAN)
        d.box((x-6, y+11, x+6, y+23), BLUE, 4)


@prop
def zongzi(d):
    d.shape([(9, 50), (28, 10), (33, 8), (38, 13), (56, 48),
             (52, 54), (16, 56)], GREEN)
    d.shape([(18, 33), (28, 11), (33, 8), (38, 13), (48, 34),
             (39, 30), (32, 33), (26, 30)], CREAM)
    d.line([(22, 32), (49, 43)], BROWN, 2.5)
    d.line([(42, 30), (18, 44)], BROWN, 2.5)


@prop
def jujube(d):
    d.oval((13, 18, 37, 50), "#bb5148")
    d.oval((30, 21, 52, 53), RED)
    d.arc((17, 24, 30, 44), 140, 244, PINK, 2.2)
    d.arc((34, 28, 48, 46), 141, 247, PINK, 2.2)
    d.line([(23, 18), (25, 13)], BROWN, 2)
    d.line([(40, 21), (43, 16)], BROWN, 2)


@prop
def net(d):
    d.line([(9, 55), (34, 27)], BROWN, 4)
    d.oval((20, 9, 56, 37), "#edf2e7")
    for x in (28, 36, 44, 50):
        d.line([(x, 13 + abs(37-x)/2), (x, 33 - abs(37-x)/3)], LEAF, 1.5)
    for y in (17, 23, 29):
        d.line([(23, y), (53, y)], LEAF, 1.5)


@prop
def body(d):
    d.oval((25, 6, 39, 20), TAN)
    d.shape([(23, 21), (41, 21), (51, 30), (47, 35), (40, 31), (39, 43),
             (42, 56), (35, 56), (32, 46), (29, 56), (22, 56), (25, 43),
             (24, 31), (17, 35), (13, 30)], BLUE)
    d.box((26, 26, 38, 42), CREAM, 3, DEEP_BLUE, 1.6)


def distance(d, spaces):
    for x in (32-spaces, 32+spaces):
        d.oval((x-7, 23, x+7, 37), BLUE)
    d.line([(32-spaces, 46), (32+spaces, 46)], INK, 2.3)
    d.line([(32-spaces, 41), (32-spaces, 49)])
    d.line([(32+spaces, 41), (32+spaces, 49)])


@prop
def near(d):
    distance(d, 9)


@prop
def far(d):
    distance(d, 20)


@prop
def jade(d):
    d.arc((18, 6, 46, 28), 175, 355, BROWN, 2.5)
    d.oval((13, 17, 51, 56), GREEN)
    d.oval((25, 29, 39, 44), WHITE)
    d.arc((18, 22, 46, 51), 12, 160, LEAF, 1.8)


@prop
def robe(d):
    d.shape([(22, 11), (28, 13), (36, 13), (42, 11), (56, 25), (50, 33),
             (43, 28), (46, 57), (18, 57), (21, 28), (14, 33), (8, 25)], "#b6a6df")
    d.line([(23, 14), (34, 27), (30, 56)], INK, 2.1)
    d.line([(38, 15), (27, 28)], CREAM, 2.6)
    d.line([(21, 35), (43, 35)], DEEP_BLUE, 2.6)


@prop
def whip(d):
    d.line([(14, 49), (26, 32)], BROWN, 5)
    d.line([(26, 32), (31, 25), (36, 17), (44, 12), (52, 14), (57, 20),
            (56, 29), (51, 35), (45, 37), (39, 34)], INK, 2.7)


@prop
def duckweed(d):
    d.oval((6, 22, 58, 50), BLUE)
    for x, y in [(18, 30), (30, 25), (43, 34), (25, 42), (41, 44)]:
        d.oval((x, y, x+8, y+5), GREEN, LEAF, 1.4)
    d.arc((13, 31, 48, 45), 25, 145, DEEP_BLUE, 1.6)


@prop
def spring(d):
    d.shape([(6, 32), (20, 20), (34, 19), (44, 26), (55, 44),
             (46, 49), (16, 45)], STONE)
    d.shape([(30, 27), (40, 27), (39, 33), (33, 38), (24, 43), (21, 49),
             (12, 54), (5, 50), (11, 43), (20, 39), (27, 33)], BLUE)
    d.line([(31, 31), (24, 37), (16, 41)], WHITE, 2)


@prop
def lily_pad(d):
    d.oval((7, 24, 57, 50), BLUE)
    d.shape([(32, 31), (44, 23), (39, 18), (31, 15), (20, 17),
             (13, 23), (13, 31), (20, 38), (31, 40), (41, 37), (46, 32)], LEAF)
    d.line([(19, 31), (31, 30), (39, 23)], GREEN, 1.9)
    d.arc((14, 29, 48, 44), 20, 155, DEEP_BLUE, 1.8)


def line_of_people(d, front_highlighted):
    for x, fill in [(14, RED if not front_highlighted else BLUE),
                    (32, BLUE), (50, RED if front_highlighted else BLUE)]:
        d.oval((x - 4.5, 25, x + 4.5, 34), TAN)
        d.box((x - 6, 37, x + 6, 53), fill, 4)
    d.line([(18, 14), (48, 14), (43, 9)], LEAF, 2.7)
    d.line([(48, 14), (43, 19)], LEAF, 2.7)


@prop
def ahead(d):
    line_of_people(d, True)


@prop
def behind(d):
    line_of_people(d, False)


@prop
def puzzle_fit(d):
    d.shape([(7, 20), (28, 20), (28, 29), (33, 28), (37, 32),
             (33, 36), (28, 35), (28, 47), (7, 47)], BLUE)
    d.shape([(31, 20), (57, 20), (57, 47), (31, 47), (31, 38),
             (35, 37), (40, 32), (35, 27), (31, 27)], GREEN)


@prop
def tiny(d):
    d.oval((10, 8, 48, 46), WHITE)
    d.oval((16, 14, 42, 40), "#bfe7f4", DEEP_BLUE, 1.7)
    d.dot(29, 26, 2.3, RED)
    d.line([(43, 41), (56, 54)], BROWN, 5)


@prop
def total_three(d):
    d.box((8, 18, 56, 44), CREAM, 6)
    for x in (19, 32, 45):
        d.oval((x-4.5, 26, x+4.5, 35), RED)
    d.line([(9, 49), (9, 54), (55, 54), (55, 49)], DEEP_BLUE, 2.2)
