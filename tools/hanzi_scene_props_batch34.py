"""Original props for the third and fourth character illustration batches."""

from functools import partial
from math import cos, pi, sin

from hanzi_scene_props import BLUE, BROWN, CREAM, DEEP_BLUE, GREEN, INK, LEAF, PINK, RED, STONE, TAN, WHITE, YELLOW
from hanzi_scene_props_batch2 import LILAC, ORANGE, PALE_BLUE, arrow, face, limbs, mark, person

DRAWINGS = {}


def draw_layers(drawing, layers):
    for method, args in layers:
        getattr(drawing, method)(*args)


def sketch(name, *layers):
    DRAWINGS[name] = partial(draw_layers, layers=layers)


def scene(draw):
    DRAWINGS[draw.__name__] = draw
    return draw


def box(fill, x0, y0, x1, y1, radius=3):
    return "box", ((x0, y0, x1, y1), fill, radius)


def oval(fill, x0, y0, x1, y1):
    return "oval", ((x0, y0, x1, y1), fill)


def poly(fill, *points):
    return "shape", (points, fill)


def line(fill, *points, width=2.5):
    return "line", (points, fill, width)


def dot(fill, x, y, size=2):
    return "dot", (x, y, size, fill)


def arc(fill, bounds, start, end, width=2.5):
    return "arc", (bounds, start, end, fill, width)


sketch("pot_lid", box(BLUE, 13, 35, 51, 52, 6), line(BLUE, (7, 37), (13, 37)),
       line(BLUE, (51, 37), (57, 37)), box(TAN, 27, 12, 37, 19, 3),
       poly(STONE, (10, 32), (18, 22), (26, 18), (38, 18), (46, 22), (54, 32)))

sketch("river_bank", box(BLUE, 7, 10, 57, 54, 6),
       poly(GREEN, (9, 11), (36, 11), (31, 23), (39, 31), (26, 42), (23, 54), (9, 54)),
       line(WHITE, (46, 17), (44, 25), (50, 31), width=1.9),
       line(BROWN, (30, 36), (40, 41), (49, 38)))

sketch("roof_beam", poly(CREAM, (7, 31), (32, 11), (57, 31)), box(BROWN, 11, 32, 53, 42, 2),
       box(TAN, 13, 42, 20, 55, 2), box(TAN, 44, 42, 51, 55, 2),
       line(TAN, (18, 37), (42, 37), width=1.8))


@scene
def hide_behind_tree(d):
    person(d, 45, 22, BLUE)
    d.box((22, 17, 40, 54), BROWN, 3)
    d.oval((8, 7, 45, 31), GREEN)
    d.line([(32, 38), (32, 49)], TAN, 2.2)


@scene
def firewood(d):
    for x, y in [(10, 26), (15, 36), (22, 44)]:
        d.shape([(x, y), (x+31, y-15), (x+38, y-9), (x+33, y-2), (x+1, y+8)], BROWN)
        d.oval((x-3, y-1, x+7, y+9), TAN)
    d.line([(31, 20), (34, 26), (36, 32), (39, 37)], CREAM, 3)


@scene
def closed_eyes(d):
    face(d, 32, 31, 20, False)
    for x in (24, 40):
        d.arc((x-5, 25, x+5, 35), 16, 163, INK, 2.5)
    d.arc((26, 34, 38, 43), 27, 156, BROWN, 1.8)


sketch("muddy_glass", poly(TAN, (15, 16), (49, 16), (44, 52), (20, 52)),
       oval(CREAM, 15, 10, 49, 23), oval(BROWN, 20, 15, 44, 22),
       dot(BROWN, 24, 35), dot(BROWN, 36, 39, 2.5), dot(BROWN, 32, 47, 1.5))

sketch("marsh", oval(GREEN, 7, 19, 57, 50), oval(BLUE, 18, 29, 46, 44),
       line(LEAF, (14, 28), (12, 18)), line(LEAF, (18, 28), (22, 16)),
       line(LEAF, (45, 28), (41, 17)), line(LEAF, (46, 28), (51, 17)))

sketch("gym_bar", box(RED, 13, 16, 20, 54), box(RED, 44, 16, 51, 54),
       box(STONE, 11, 19, 53, 25), line(BROWN, (7, 55), (57, 55)))

sketch("sluice", box(BLUE, 8, 27, 56, 51, 4), box(STONE, 10, 12, 18, 50),
       box(STONE, 46, 12, 54, 50), box(BROWN, 17, 19, 47, 35),
       line(TAN, (23, 25), (40, 25)), line(WHITE, (22, 42), (32, 39), (42, 43)))

sketch("lamb", oval(WHITE, 9, 19, 46, 44), oval(CREAM, 35, 17, 55, 36),
       oval(TAN, 49, 16, 57, 24), dot(INK, 49, 25, 1.5),
       line(BROWN, (17, 42), (15, 51), width=3), line(BROWN, (34, 42), (36, 51), width=3))

sketch("stool", box(TAN, 10, 19, 54, 32), box(BROWN, 15, 32, 23, 53, 2),
       box(BROWN, 42, 32, 50, 53, 2))

sketch("leak", poly(CREAM, (10, 12), (44, 12), (39, 45), (16, 45)),
       poly(BLUE, (15, 25), (41, 25), (39, 43), (18, 43)),
       dot(INK, 39, 33, 2.5), line(DEEP_BLUE, (40, 33), (50, 41)), oval(BLUE, 47, 46, 57, 54))

sketch("bookshelf", box(TAN, 8, 9, 56, 55), box(CREAM, 13, 14, 51, 49, 1),
       box(RED, 17, 17, 23, 30, 1), box(GREEN, 26, 18, 33, 30, 1), box(DEEP_BLUE, 38, 17, 46, 30, 1),
       line(BROWN, (14, 32), (50, 32)), box(LILAC, 19, 38, 45, 45, 2))


@scene
def falling(d):
    face(d, 15, 27, 7)
    limbs(d, [(21, 35), (30, 40), (42, 37), (52, 48)], BLUE, 5)
    limbs(d, [(29, 40), (38, 29), (49, 33)], BLUE, 4)
    limbs(d, [(24, 35), (26, 24)], TAN, 3)
    d.line([(9, 54), (54, 54)], BROWN, 2.6)
    arrow(d, (12, 9), (9, 17))


sketch("crane_bird", oval(WHITE, 13, 28, 41, 45),
       line(INK, (35, 37), (43, 27), (43, 15), (49, 12), width=7),
       line(WHITE, (35, 37), (43, 27), (43, 15), (49, 12), width=4),
       poly(TAN, (49, 10), (58, 15), (49, 17)), dot(RED, 47, 10, 2.4),
       line(BROWN, (26, 44), (19, 54)), line(BROWN, (32, 44), (33, 57)))


@scene
def silkworm(d):
    for i in range(5):
        x, y = 12+i*8, 36 - (4 if i in (0, 4) else 0)
        d.oval((x-5, y-6, x+6, y+6), CREAM)
    d.dot(48, 31, 1.4)
    d.line([(10, 48), (27, 46), (46, 49)], LEAF, 2.3)


sketch("earthworm", line(INK, (8, 36), (17, 27), (25, 30), (33, 42), (42, 45), (56, 31), width=8),
       line(PINK, (8, 36), (17, 27), (25, 30), (33, 42), (42, 45), (56, 31), width=5),
       line(BROWN, (29, 33), (33, 31), width=1.8))

sketch("oriole", oval(YELLOW, 13, 24, 46, 49), oval(YELLOW, 31, 13, 52, 34),
       poly(TAN, (50, 22), (58, 25), (50, 29)), poly(INK, (13, 41), (20, 29), (31, 33), (27, 43)),
       dot(INK, 45, 22), line(BROWN, (31, 49), (29, 54), (38, 54)))

sketch("levee", box(BLUE, 7, 28, 57, 54),
       poly(TAN, (8, 52), (8, 27), (27, 21), (45, 9), (56, 10), (52, 21), (26, 40)),
       line(BROWN, (11, 32), (25, 27), (45, 15)), line(WHITE, (30, 46), (40, 43), (51, 44)))


@scene
def peer_out(d):
    face(d, 34, 24, 10)
    d.box((19, 31, 40, 51), BLUE, 6)
    d.box((9, 9, 24, 55), TAN, 2)
    arrow(d, (47, 20), (55, 20))


@scene
def eyebrow(d):
    face(d, 32, 33, 20)
    d.arc((19, 22, 30, 31), 178, 348, BROWN, 3)
    d.arc((34, 22, 45, 31), 192, 359, BROWN, 3)
    mark(d, 42, 25, 8)


sketch("sprout_seed", oval(TAN, 17, 36, 47, 56), line(LEAF, (29, 45), (30, 26), (36, 14), width=3),
       poly(GREEN, (32, 27), (41, 15), (54, 14), (47, 24)),
       poly(GREEN, (29, 32), (22, 23), (12, 21), (17, 31)))

sketch("untie", arc(BROWN, (12, 16, 35, 40), 5, 328, 4),
       arc(BROWN, (30, 17, 53, 40), 215, 542, 4), line(BROWN, (31, 32), (23, 44), (11, 48)),
       line(BROWN, (32, 32), (44, 46), (57, 47)),
       line(DEEP_BLUE, (19, 52), (9, 52), (13, 48)), line(DEEP_BLUE, (47, 53), (57, 53), (53, 49)))


def blossom(d, x, y, petal_color, radius=9, petals=5, center=YELLOW):
    for i in range(petals):
        angle = i*2*pi/petals
        u, v = x+radius*cos(angle), y+radius*sin(angle)
        d.oval((u-radius*.61, v-radius*.61, u+radius*.61, v+radius*.61),
               petal_color, INK, 1.55)
    d.oval((x-4, y-4, x+4, y+4), center, BROWN, 1.15)


@scene
def azalea(d):
    d.line([(18, 53), (31, 33), (42, 29)], LEAF, 3)
    d.shape([(29, 43), (19, 32), (10, 34), (17, 43)], GREEN)
    blossom(d, 20, 24, PINK, 8)
    blossom(d, 44, 27, RED, 7)


sketch("cuckoo", oval(STONE, 17, 20, 50, 43), oval(STONE, 35, 13, 53, 31),
       poly(TAN, (50, 21), (58, 24), (50, 28)), dot(INK, 47, 20),
       poly(WHITE, (17, 34), (38, 35), (33, 43), (18, 44), (9, 53)),
       line(INK, (19, 36), (28, 39)), line(INK, (15, 42), (25, 45)))


@scene
def wrap_blanket(d):
    face(d, 32, 18, 9)
    d.shape([(18, 23), (46, 23), (51, 54), (13, 54)], LILAC)
    d.line([(20, 25), (42, 47), (47, 51)], WHITE, 3)


@scene
def neck(d):
    d.shape([(25, 23), (39, 23), (41, 40), (53, 46), (55, 55),
             (9, 55), (12, 46), (24, 40)], TAN)
    face(d, 32, 19, 11)
    mark(d, 32, 36, 9)


sketch("surname_deng", box(WHITE, 9, 10, 55, 55, 6),
       line(INK, (17, 23), (32, 23), (29, 34), (24, 43), (18, 47)),
       line(INK, (18, 33), (30, 42)), line(INK, (38, 22), (48, 22), (44, 29), (47, 34), (49, 39),
            (46, 44), (41, 44)), line(INK, (38, 22), (38, 49)))


@scene
def flowerbed(d):
    d.oval((8, 34, 56, 53), TAN)
    for x, y, color in [(17, 26, RED), (31, 17, YELLOW), (47, 26, LILAC)]:
        d.line([(x, y), (x, 42)], LEAF, 2.5)
        blossom(d, x, y, color, 4)


@scene
def grid(d):
    d.box((9, 9, 55, 55), WHITE, 3)
    for a in (24, 40):
        d.line([(a, 10), (a, 54)], DEEP_BLUE, 1.9)
        d.line([(10, a), (54, a)], DEEP_BLUE, 1.9)
    d.box((25, 25, 39, 39), YELLOW, 1, None)


@scene
def forehead(d):
    face(d, 32, 33, 20)
    d.arc((13, 11, 51, 43), 183, 359, BROWN, 4)
    mark(d, 32, 23, 8)


@scene
def help_up(d):
    person(d, 19, 17, GREEN)
    face(d, 46, 36, 7)
    limbs(d, [(44, 45), (36, 49), (51, 53)], BLUE, 6)
    limbs(d, [(25, 31), (36, 35), (41, 41)], TAN, 4)
    arrow(d, (55, 29), (55, 14))


sketch("pavilion", box(RED, 14, 29, 20, 51, 1), box(RED, 44, 29, 50, 51, 1),
       poly(YELLOW, (7, 30), (17, 25), (29, 13), (35, 13), (47, 25), (57, 30)),
       line(BROWN, (9, 52), (55, 52)), line(BROWN, (19, 44), (45, 44)))

sketch("thorny_branch", line(BROWN, (9, 52), (23, 39), (39, 22), (55, 10), width=4),
       poly(TAN, (18, 44), (14, 29), (25, 38)), poly(TAN, (34, 26), (31, 15), (40, 22)),
       poly(TAN, (42, 19), (51, 25), (47, 15)))

sketch("petal", poly(PINK, (32, 55), (17, 41), (12, 29), (14, 17), (23, 11),
                     (32, 15), (40, 9), (50, 14), (53, 24), (49, 39)),
       line(RED, (32, 47), (29, 31), (31, 22), width=2))

sketch("millstone", oval(STONE, 9, 29, 55, 53), oval(CREAM, 9, 21, 55, 40),
       oval(BROWN, 25, 25, 39, 34), line(BROWN, (32, 28), (45, 11), width=4),
       dot(TAN, 18, 29), dot(TAN, 21, 34))

sketch("flour", poly(TAN, (15, 19), (48, 19), (55, 49), (49, 54), (14, 54), (9, 49)),
       oval(WHITE, 16, 12, 47, 25), box(CREAM, 20, 29, 44, 45), line(BROWN, (25, 38), (39, 38)))


@scene
def sugarcane(d):
    for x, delta in [(20, 0), (34, 3)]:
        limbs(d, [(x, 56), (x+5, 26), (x+7, 12+delta)], GREEN, 7)
        for y in (29, 40, 50):
            d.line([(x-2, y), (x+7, y+1)], LEAF, 1.9)
    d.shape([(38, 24), (50, 12), (58, 10), (51, 22)], GREEN)


sketch("city_tower", poly(PALE_BLUE, (19, 55), (26, 44), (29, 29), (25, 15), (39, 15),
                         (35, 29), (38, 44), (45, 55)),
       line(DEEP_BLUE, (25, 50), (38, 41), (29, 31), (37, 22), (28, 16)),
       line(BROWN, (32, 15), (32, 8)), line(BROWN, (11, 55), (53, 55)))

sketch("gorge", poly(STONE, (7, 11), (22, 16), (25, 26), (20, 34), (24, 53), (7, 53)),
       poly(STONE, (57, 12), (42, 16), (37, 28), (43, 39), (41, 53), (57, 53)),
       poly(BLUE, (30, 21), (36, 25), (34, 34), (40, 42), (39, 54), (25, 54), (32, 46), (26, 37)))

sketch("thick_soup", poly(BLUE, (8, 33), (56, 33), (52, 44), (43, 52), (21, 52), (12, 44)),
       oval(BROWN, 8, 26, 56, 40), oval(TAN, 14, 29, 39, 36), line(BROWN, (35, 31), (53, 10), width=4))

sketch("alley", poly(TAN, (7, 8), (27, 23), (27, 42), (7, 56)),
       poly(CREAM, (57, 9), (38, 23), (38, 42), (57, 56)),
       poly(STONE, (27, 42), (38, 42), (51, 55), (14, 55)),
       line(BROWN, (15, 19), (15, 38)), line(BROWN, (47, 23), (47, 43)))


@scene
def mugwort(d):
    d.line([(31, 55), (32, 17)], LEAF, 3)
    for y, side in [(44, -1), (36, 1), (28, -1), (22, 1)]:
        d.shape([(32, y), (32+side*8, y-8), (32+side*18, y-11),
                 (32+side*14, y-4), (32+side*17, y), (32+side*8, y+2)], "#9cba9b")


@scene
def chrysanthemum(d):
    d.line([(32, 37), (31, 55)], LEAF, 3)
    d.shape([(32, 49), (43, 44), (51, 45), (43, 51)], GREEN)
    blossom(d, 32, 25, YELLOW, 13, 10, ORANGE)


sketch("tofu", poly(WHITE, (8, 23), (33, 12), (55, 24), (32, 34)),
       poly(CREAM, (8, 23), (32, 34), (32, 51), (8, 40)),
       poly("#eedca8", (32, 34), (55, 24), (55, 41), (32, 51)),
       dot(TAN, 23, 22, 1.4), dot(TAN, 36, 21, 1.3))

sketch("scallion", line(LEAF, (12, 54), (28, 30), (36, 17), (40, 9), width=8),
       line(GREEN, (18, 55), (33, 34), (49, 12), width=7),
       line(WHITE, (13, 53), (26, 35), width=5), line(CREAM, (18, 54), (31, 37), width=3.5))

sketch("steamer", box(TAN, 9, 31, 55, 49, 6), oval(CREAM, 9, 25, 55, 37),
       oval(WHITE, 18, 19, 34, 32), oval(WHITE, 34, 18, 49, 31),
       arc(DEEP_BLUE, (20, 6, 31, 18), 96, 285, 2), arc(DEEP_BLUE, (39, 6, 49, 19), 96, 285, 2))

sketch("sauce", oval(WHITE, 8, 22, 56, 47), oval(BROWN, 15, 27, 49, 42),
       line(TAN, (23, 33), (30, 31), (37, 33), width=1.8))

sketch("porridge", poly(BLUE, (8, 33), (56, 33), (53, 45), (43, 52), (20, 52), (12, 44)),
       oval(CREAM, 8, 28, 56, 39), dot(TAN, 21, 34, 1.55), dot(TAN, 29, 31, 1.5),
       dot(TAN, 38, 35, 1.55), dot(TAN, 44, 32, 1.35))

sketch("spray", box(BLUE, 8, 27, 29, 51, 4), box(CREAM, 13, 16, 36, 24, 3),
       line(DEEP_BLUE, (38, 21), (53, 16)), line(DEEP_BLUE, (39, 23), (56, 23)),
       line(DEEP_BLUE, (39, 25), (51, 31)))

sketch("tree_shade", oval(STONE, 8, 40, 56, 55), box(BROWN, 28, 18, 35, 47, 2),
       oval(GREEN, 12, 10, 51, 32), oval(YELLOW, 43, 6, 55, 18))

sketch("low_hill", poly(GREEN, (6, 50), (15, 41), (23, 30), (34, 21), (45, 30), (52, 40), (58, 50)),
       line(LEAF, (16, 44), (27, 34), (36, 30), width=2))

sketch("water_toy", box(BLUE, 9, 18, 48, 32, 5),
       poly(ORANGE, (18, 30), (33, 30), (34, 41), (29, 51), (20, 47)),
       box(YELLOW, 16, 10, 35, 20, 4), line(DEEP_BLUE, (49, 24), (58, 20)), dot(BLUE, 56, 31, 2.5))

sketch("rubber_band", arc(INK, (9, 17, 55, 47), 0, 360, 6),
       arc(ORANGE, (9, 17, 55, 47), 0, 360, 3))

sketch("shed", line(BROWN, (14, 55), (15, 28), width=3), line(BROWN, (49, 28), (50, 55), width=3),
       poly(BLUE, (7, 32), (17, 17), (45, 16), (57, 32)),
       line(DEEP_BLUE, (9, 35), (9, 39), width=2), line(DEEP_BLUE, (56, 35), (56, 39), width=2))

sketch("shallow_water", box(CREAM, 8, 18, 56, 53, 4),
       box(BLUE, 9, 36, 55, 52, 3), line(WHITE, (13, 40), (26, 38), (39, 40), (51, 39)),
       line(BROWN, (12, 51), (49, 51), width=2))

sketch("flood_door", box(TAN, 12, 10, 52, 54, 3), box(ORANGE, 21, 15, 42, 51),
       dot(INK, 36, 31), poly(BLUE, (6, 41), (16, 37), (26, 42), (37, 39),
                              (47, 42), (58, 39), (58, 54), (6, 54)),
       line(WHITE, (13, 45), (23, 44), (34, 46), (49, 45), width=2))

sketch("hoof", poly(TAN, (22, 10), (37, 10), (35, 28), (43, 39), (43, 52), (20, 54), (16, 49), (18, 32)),
       poly(BROWN, (18, 43), (42, 41), (43, 53), (20, 54), (16, 49)))

sketch("wardrobe", box(TAN, 11, 9, 53, 55, 3), box(CREAM, 15, 13, 49, 50, 2),
       line(BROWN, (32, 14), (32, 50)), dot(INK, 27, 33), dot(INK, 36, 33))

sketch("cave", poly(STONE, (7, 52), (13, 32), (24, 16), (40, 13), (51, 28), (58, 52)),
       poly("#53534d", (19, 52), (23, 38), (31, 30), (41, 30), (47, 42), (50, 52)),
       line(WHITE, (14, 37), (21, 25), width=2))

sketch("wall_hole", box(TAN, 8, 11, 56, 53, 2),
       poly(INK, (19, 28), (26, 20), (39, 22), (46, 33), (40, 45), (27, 46), (18, 38)),
       line(BROWN, (9, 21), (17, 21)), line(BROWN, (45, 45), (55, 45)))

sketch("cellar", poly(TAN, (6, 18), (58, 18), (58, 56), (6, 56)),
       poly("#655245", (12, 18), (23, 27), (26, 45), (49, 45), (53, 56), (13, 56)),
       box(BROWN, 32, 42, 51, 52, 2), oval(GREEN, 34, 34, 42, 43), oval(ORANGE, 43, 35, 51, 44))

sketch("temple", box(RED, 16, 29, 48, 53, 2),
       poly(YELLOW, (7, 30), (19, 23), (24, 16), (40, 16), (45, 23), (57, 30)),
       box(BROWN, 27, 35, 37, 53, 2), line(BROWN, (9, 54), (55, 54)))

sketch("stone_bridge", poly(STONE, (6, 37), (17, 26), (28, 22), (38, 23), (49, 29), (58, 38),
                            (58, 49), (49, 49), (39, 38), (32, 36), (24, 40), (17, 49), (6, 49)),
       line(BROWN, (11, 35), (24, 27), (38, 26), (53, 34)),
       line(DEEP_BLUE, (17, 53), (29, 50), (41, 54), (55, 51)))


@scene
def cicada(d):
    d.oval((26, 13, 39, 50), BROWN)
    d.shape([(30, 22), (18, 20), (13, 29), (20, 48), (29, 53), (35, 34)], PALE_BLUE)
    d.shape([(35, 22), (47, 20), (52, 29), (46, 47), (36, 53), (31, 34)], PALE_BLUE)
    d.dot(28, 16, 2)
    d.dot(37, 16, 2)
    d.line([(20, 28), (26, 44)], DEEP_BLUE, 1.5)
    d.line([(45, 28), (39, 44)], DEEP_BLUE, 1.5)


sketch("whistle", box(BLUE, 13, 25, 39, 43, 7), oval(BLUE, 29, 22, 49, 44),
       oval(WHITE, 35, 27, 45, 38), line(ORANGE, (50, 17), (57, 13)))

sketch("braid", oval(BROWN, 23, 9, 41, 22), oval(TAN, 18, 17, 36, 29),
       oval(BROWN, 25, 25, 43, 38), oval(TAN, 19, 34, 37, 45),
       oval(BROWN, 25, 42, 40, 55), box(RED, 24, 50, 41, 54))


@scene
def prone(d):
    d.box((10, 43, 54, 50), TAN, 3)
    d.line([(15, 49), (15, 57)], BROWN, 2.7)
    d.line([(50, 49), (50, 57)], BROWN, 2.7)
    face(d, 46, 29, 8)
    limbs(d, [(11, 37), (22, 37), (38, 33)], BLUE, 6)
    limbs(d, [(36, 36), (46, 40), (55, 38)], TAN, 3)


@scene
def reclined(d):
    d.box((7, 42, 57, 52), BLUE, 3)
    d.line([(11, 52), (11, 56)], BROWN, 3)
    d.line([(53, 52), (53, 56)], BROWN, 3)
    d.box((9, 34, 25, 42), WHITE, 3)
    face(d, 18, 30, 7, False)
    d.dot(17, 26, 1.2)
    limbs(d, [(26, 36), (37, 36), (46, 38), (52, 38)], GREEN, 6)
    d.line([(28, 33), (37, 35)], TAN, 2.7)


@scene
def centipede(d):
    for i in range(7):
        x = 11+i*7
        y = 32 - (2 if i % 2 else 0)
        d.line([(x, y+3), (x-3, y+11)], BROWN, 1.8)
        d.line([(x, y-3), (x-2, y-8)], BROWN, 1.8)
        d.oval((x-5, y-5, x+5, y+5), ORANGE, INK, 1.5)
    d.dot(55, 30, 1.4)


@scene
def sow(d):
    d.shape([(5, 45), (15, 38), (28, 42), (43, 38), (58, 43),
             (58, 55), (5, 55)], TAN)
    limbs(d, [(10, 12), (21, 16), (30, 21), (38, 19)], TAN, 6)
    for x, y in [(34, 29), (43, 32), (48, 24)]:
        d.oval((x-2, y-1, x+2, y+2), BROWN)


sketch("shovel_plant", poly(TAN, (7, 50), (12, 40), (26, 43), (36, 38), (55, 46), (57, 54), (7, 54)),
       line(LEAF, (36, 43), (36, 19), width=2.7), oval(GREEN, 37, 13, 51, 25),
       oval(GREEN, 23, 20, 37, 31), line(BROWN, (12, 13), (21, 39), width=4),
       poly(STONE, (14, 40), (23, 35), (28, 43), (25, 47), (20, 46)))

sketch("missing_piece", box(LILAC, 9, 10, 55, 54, 4),
       poly(WHITE, (32, 10), (32, 20), (37, 24), (38, 30), (33, 34), (33, 54), (55, 54), (55, 10)),
       line(DEEP_BLUE, (17, 20), (27, 20), width=2.1),
       line(DEEP_BLUE, (18, 39), (28, 39), width=2.1))


@scene
def wheel(d):
    d.oval((9, 10, 52, 52), CREAM)
    for i in range(6):
        x, y = 30+19*cos(i*pi/3), 31+19*sin(i*pi/3)
        d.line([(30, 31), (x, y)], BROWN, 2.8)
    d.oval((25, 26, 35, 36), TAN)
    d.line([(50, 31), (58, 34), (58, 43)], DEEP_BLUE, 2.5)


sketch("compass_tool", line(INK, (32, 14), (18, 49), width=6), line(INK, (32, 14), (48, 47), width=6),
       line(BLUE, (32, 14), (18, 49), width=3), line(TAN, (32, 14), (48, 47), width=3),
       oval(YELLOW, 27, 8, 37, 19), arc(RED, (16, 34, 53, 58), 6, 300, 2))

sketch("mop", line(BROWN, (48, 10), (29, 39), width=5),
       box(BLUE, 13, 38, 36, 47), line(DEEP_BLUE, (14, 45), (9, 52)),
       line(DEEP_BLUE, (22, 44), (19, 54)), line(DEEP_BLUE, (28, 44), (26, 53)),
       line(DEEP_BLUE, (34, 44), (32, 52)))

sketch("dustpan", poly(BLUE, (8, 35), (21, 24), (47, 24), (56, 41), (49, 51), (13, 51)),
       poly(PALE_BLUE, (9, 41), (54, 41), (50, 49), (13, 49)),
       line(BROWN, (35, 24), (47, 12), width=4), dot(INK, 21, 39))

sketch("trash_bag", poly(LILAC, (24, 15), (35, 15), (46, 28), (51, 44), (46, 54),
                         (17, 54), (12, 45), (17, 30)),
       box(BROWN, 22, 13, 38, 20, 3), line(WHITE, (19, 41), (24, 32), width=2.2))

sketch("cracked_ice", poly(PALE_BLUE, (8, 23), (26, 14), (46, 15), (56, 24), (52, 47), (32, 53), (9, 47)),
       line(DEEP_BLUE, (25, 16), (21, 28), (33, 31), (27, 39), (29, 51), width=2.8),
       line(WHITE, (39, 24), (46, 21), width=2.4))

sketch("broken_stick", poly(TAN, (8, 48), (27, 27), (29, 35), (35, 37), (18, 57)),
       poly(TAN, (28, 23), (45, 7), (54, 15), (38, 34), (32, 30)),
       line(BROWN, (14, 48), (24, 36)), line(BROWN, (39, 24), (46, 16)))

sketch("persimmon", oval(ORANGE, 9, 19, 56, 52),
       poly(GREEN, (19, 22), (27, 17), (25, 12), (33, 15), (40, 11),
            (40, 17), (49, 20), (38, 23), (31, 27)),
       line(TAN, (16, 32), (19, 28), width=2.4))

sketch("torch", line(BROWN, (20, 55), (33, 32), width=6),
       box(YELLOW, 24, 29, 42, 36), poly(ORANGE, (24, 29), (19, 20), (29, 12),
                                        (32, 6), (40, 12), (40, 19), (49, 13), (48, 25), (41, 30)),
       poly(YELLOW, (29, 27), (31, 21), (35, 16), (40, 24), (37, 29)))

sketch("grave_mound", poly(TAN, (7, 52), (15, 35), (28, 31), (43, 32), (56, 52)),
       box(STONE, 27, 12, 42, 38, 3), line(INK, (31, 21), (38, 21), width=1.7),
       line(GREEN, (10, 49), (13, 40)), line(GREEN, (50, 47), (55, 40)))


@scene
def brick_wall(d):
    d.box((7, 12, 57, 51), RED, 2)
    for y in (25, 38):
        d.line([(8, y), (56, y)], CREAM, 2.2)
    for x, y in [(21, 12), (41, 12), (32, 25), (21, 38), (41, 38)]:
        d.line([(x, y), (x, y+12)], CREAM, 2.2)


sketch("paste_brush", box(WHITE, 11, 28, 48, 53),
       poly(CREAM, (16, 41), (23, 32), (33, 33), (40, 38), (35, 47), (22, 47)),
       line(BROWN, (36, 36), (52, 12), width=5),
       box(ORANGE, 39, 23, 46, 31, 2))

sketch("slant", line(STONE, (8, 52), (56, 52), width=2.1),
       line(INK, (15, 49), (50, 13), width=9), line(TAN, (15, 49), (50, 13), width=5.4))

sketch("peeled_orange", oval(ORANGE, 11, 17, 49, 50),
       line(CREAM, (26, 20), (31, 31), (33, 44), width=2.4),
       line(CREAM, (16, 34), (23, 39), (32, 44), (45, 35), width=2.4),
       poly(YELLOW, (48, 29), (56, 31), (57, 43), (49, 52), (42, 46)))


@scene
def morning_glory(d):
    d.line([(17, 53), (27, 37), (34, 31)], LEAF, 3)
    d.shape([(28, 43), (19, 33), (10, 34), (17, 43)], GREEN)
    d.shape([(29, 38), (31, 22), (49, 17), (55, 28), (43, 40)], LILAC)
    d.oval((28, 11, 56, 32), LILAC)
    d.oval((38, 16, 49, 27), PINK, INK, 1.2)


sketch("fly_over_water", line(DEEP_BLUE, (6, 48), (20, 44), (32, 48), (45, 44), (57, 49)),
       poly(WHITE, (10, 28), (20, 18), (28, 23), (43, 12), (51, 12), (43, 26), (56, 25),
            (46, 35), (32, 36), (21, 32)),
       dot(INK, 18, 25, 1.5))


@scene
def squint(d):
    face(d, 32, 31, 21, False)
    for x in (23, 41):
        d.line([(x-5, 30), (x, 26), (x+5, 30)], INK, 2.7)
    d.arc((25, 33, 39, 43), 6, 172, BROWN, 2)


sketch("pottery", oval(CREAM, 24, 8, 43, 21),
       poly(TAN, (24, 16), (43, 16), (46, 26), (51, 38), (47, 49),
            (37, 53), (25, 51), (19, 45), (19, 31)),
       arc(BROWN, (18, 31, 52, 44), 17, 162, 2),
       line(BROWN, (10, 55), (56, 55), width=3))

sketch("dictionary", poly(DEEP_BLUE, (12, 9), (51, 9), (51, 47), (44, 54), (12, 54)),
       box(WHITE, 18, 46, 50, 51, 2), box(CREAM, 19, 15, 44, 31, 2),
       line(INK, (24, 23), (39, 23), width=1.8), line(INK, (29, 17), (29, 29), width=2))

sketch("brackets", line(DEEP_BLUE, (20, 9), (12, 19), (9, 32), (12, 45), (20, 55), width=4),
       line(DEEP_BLUE, (44, 9), (52, 19), (55, 32), (52, 45), (44, 55), width=4),
       dot(RED, 32, 32, 6))


@scene
def magistrate(d):
    face(d, 32, 29, 11)
    d.box((21, 12, 43, 22), INK, 4)
    d.line([(10, 18), (53, 18)], INK, 3.3)
    d.shape([(23, 40), (41, 40), (49, 54), (15, 54)], BLUE)
    d.box((28, 44, 36, 52), YELLOW, 1)


@scene
def bent_knee(d):
    limbs(d, [(15, 13), (27, 24), (39, 25), (28, 42), (23, 53)], TAN, 8)
    mark(d, 39, 26, 9)


@scene
def scholar(d):
    face(d, 32, 24, 11)
    d.shape([(20, 16), (25, 9), (39, 9), (44, 16)], INK)
    d.shape([(21, 36), (43, 36), (51, 55), (13, 55)], LILAC)
    d.shape([(28, 35), (32, 46), (36, 35), (35, 49), (29, 49)], WHITE)


sketch("forked_branch", line(INK, (31, 54), (32, 31), (44, 12), width=8),
       line(INK, (32, 31), (16, 14), width=8), line(TAN, (31, 54), (32, 31), (44, 12), width=5),
       line(TAN, (32, 31), (16, 14), width=5), oval(GREEN, 43, 9, 55, 20))

sketch("palace", box(RED, 14, 29, 50, 53, 2), box(STONE, 11, 50, 53, 56, 2),
       poly(YELLOW, (6, 31), (17, 23), (24, 15), (40, 15), (47, 23), (58, 31)),
       poly(YELLOW, (15, 16), (23, 10), (30, 7), (36, 7), (45, 16)),
       box(BROWN, 26, 35, 38, 51, 2), line(CREAM, (20, 37), (20, 49)),
       line(CREAM, (44, 37), (44, 49)))


@scene
def slim_person(d):
    face(d, 32, 13, 7)
    limbs(d, [(32, 23), (32, 43), (25, 54)], BLUE, 5)
    limbs(d, [(32, 43), (39, 54)], BLUE, 5)
    limbs(d, [(29, 25), (22, 35)], TAN, 3)
    limbs(d, [(35, 25), (42, 35)], TAN, 3)


@scene
def teeth(d):
    d.oval((8, 18, 56, 47), RED)
    for x in (14, 23, 32, 41):
        d.box((x, 23, x+9, 35), WHITE, 2)
    mark(d, 36, 29, 8)


@scene
def stomach(d):
    d.line([(28, 9), (29, 25), (23, 44)], PINK, 7)
    d.shape([(24, 32), (31, 23), (36, 15), (45, 16), (51, 23),
             (51, 35), (43, 46), (32, 52), (18, 49), (15, 43)], PINK)
    d.arc((24, 22, 46, 47), 34, 169, RED, 2.2)


@scene
def throat(d):
    d.shape([(18, 13), (34, 8), (46, 17), (51, 29), (45, 33),
             (43, 39), (37, 39), (38, 54), (21, 54), (21, 35)], TAN)
    d.line([(40, 28), (33, 29), (29, 36), (29, 48)], PINK, 3.2)
    mark(d, 30, 40, 8)


sketch("residue", poly(WHITE, (12, 15), (52, 15), (48, 53), (16, 53)),
       oval(CREAM, 12, 10, 52, 21), line(BROWN, (19, 46), (45, 46), width=2.1),
       dot(LEAF, 24, 44, 2.5), dot(BROWN, 32, 47, 2), dot(LEAF, 41, 43, 2.2))


@scene
def dandelion(d):
    d.line([(31, 32), (27, 55)], LEAF, 3)
    d.oval((15, 8, 47, 39), WHITE)
    for i in range(10):
        angle = 2*pi*i/10
        x, y = 31+13*cos(angle), 23+13*sin(angle)
        d.line([(31, 23), (x, y)], STONE, 1.45)
        d.dot(x, y, 1.8, DEEP_BLUE)
    d.line([(44, 20), (55, 14)], STONE, 2)
    d.dot(56, 13, 2, DEEP_BLUE)


@scene
def dandelion_bloom(d):
    d.line([(32, 39), (30, 55)], LEAF, 3)
    d.shape([(32, 47), (42, 41), (52, 43), (45, 49)], GREEN)
    blossom(d, 32, 26, YELLOW, 11, 10, ORANGE)


@scene
def gather_balls(d):
    for x, y, color in [(25, 32, RED), (37, 31, BLUE), (32, 43, YELLOW)]:
        d.oval((x-5, y-5, x+5, y+5), color)
    arrow(d, (6, 40), (19, 40))
    arrow(d, (58, 40), (46, 40))


sketch("perched_bird", line(BROWN, (7, 49), (57, 44), width=4),
       oval(BLUE, 14, 23, 43, 45), oval(BLUE, 34, 13, 51, 31),
       poly(YELLOW, (50, 22), (59, 25), (50, 28)), dot(INK, 45, 21, 1.6),
       line(BROWN, (26, 44), (26, 47), width=2))


@scene
def bent_arm(d):
    limbs(d, [(18, 49), (31, 45), (43, 31), (34, 16), (25, 16)], TAN, 9)
    mark(d, 41, 37, 9)


sketch("beach", poly(BLUE, (7, 22), (57, 22), (57, 52), (7, 52)),
       poly(TAN, (7, 37), (17, 33), (27, 37), (37, 35), (47, 39),
            (57, 34), (57, 53), (7, 53)),
       line(WHITE, (10, 34), (17, 30), (27, 34), (42, 32), width=2),
       oval(YELLOW, 44, 9, 55, 20))

sketch("soak", poly(CREAM, (8, 19), (55, 19), (51, 53), (13, 53)),
       poly(BLUE, (11, 31), (53, 31), (50, 52), (14, 52)),
       box(TAN, 22, 34, 43, 48, 2), line(WHITE, (16, 35), (47, 35), width=2))

sketch("treetop", box(BROWN, 28, 20, 36, 55), oval(GREEN, 10, 14, 53, 40),
       oval(GREEN, 19, 9, 43, 30), arc(RED, (20, 6, 45, 29), 17, 344, 2.7))

sketch("moss_stone", poly(STONE, (7, 44), (11, 29), (23, 18), (39, 16), (51, 26), (56, 45), (47, 51), (17, 51)),
       poly(LEAF, (13, 34), (19, 25), (29, 22), (34, 24), (44, 22), (50, 29),
            (46, 36), (35, 34), (29, 40), (18, 38)), dot(GREEN, 24, 29, 2.3), dot(GREEN, 41, 29, 2.1))

sketch("river_join", box(GREEN, 7, 9, 57, 55, 4),
       poly(BLUE, (21, 10), (29, 10), (30, 25), (35, 38), (34, 54), (26, 54), (27, 39), (22, 24)),
       poly(BLUE, (56, 14), (56, 24), (45, 28), (34, 39), (28, 33), (41, 21)),
       line(WHITE, (26, 14), (26, 23), (32, 35), width=1.9))

sketch("spinning_top", box(TAN, 28, 13, 37, 24),
       poly(RED, (11, 29), (26, 24), (40, 24), (53, 29), (43, 42), (32, 52), (21, 43)),
       line(WHITE, (16, 32), (47, 32)), arc(DEEP_BLUE, (8, 13, 56, 48), 191, 342, 2.5))

sketch("bamboo_shoot", poly(TAN, (16, 53), (19, 37), (25, 22), (31, 9), (38, 12),
                           (43, 26), (48, 41), (49, 53)),
       poly(GREEN, (17, 48), (26, 37), (32, 45), (40, 36), (48, 48), (49, 53), (16, 53)),
       line(BROWN, (25, 30), (34, 35), (41, 28)))


def fish(d, body_color, fin_color, marks):
    d.shape([(42, 29), (54, 18), (55, 45), (42, 36)], fin_color)
    d.shape([(7, 33), (13, 22), (24, 15), (35, 17), (45, 27), (46, 36),
             (38, 44), (25, 47), (14, 43)], body_color)
    d.dot(16, 29, 1.9)
    d.arc((19, 24, 34, 43), -78, 79, fin_color, 2.2)
    for x, y in marks:
        d.dot(x, y, 1.55, fin_color)


@scene
def carp(d):
    fish(d, ORANGE, RED, [(27, 22), (32, 28), (36, 23), (39, 30)])


@scene
def crucian(d):
    fish(d, STONE, DEEP_BLUE, [(28, 21), (35, 23), (31, 29)])


@scene
def height_difference(d):
    d.box((12, 30, 27, 54), GREEN, 3)
    d.box((37, 12, 52, 54), BLUE, 3)
    arrow(d, (32, 30), (32, 13), RED)
    d.line([(9, 55), (56, 55)], BROWN, 2)


@scene
def split_apples(d):
    for x, y in [(17, 20), (47, 20), (17, 43), (47, 43)]:
        d.oval((x-6, y-5, x+6, y+7), RED)
        d.line([(x, y-5), (x+1, y-8)], BROWN, 1.7)
    d.line([(32, 11), (32, 53)], DEEP_BLUE, 2.2)


sketch("relay_baton", line(INK, (13, 47), (50, 16), width=13),
       line(ORANGE, (13, 47), (50, 16), width=8),
       line(YELLOW, (18, 47), (47, 22), width=2.3))

sketch("tiles", poly(TAN, (9, 47), (17, 16), (49, 16), (55, 47)),
       line(RED, (25, 17), (22, 46), width=3),
       line(RED, (34, 17), (34, 47), width=3),
       line(RED, (43, 17), (46, 46), width=3),
       line(BROWN, (12, 33), (52, 33), width=2.5))

sketch("porcelain", box(WHITE, 23, 12, 41, 22),
       poly(WHITE, (23, 20), (41, 20), (46, 29), (50, 42), (45, 51), (19, 51), (14, 42), (18, 29)),
       poly(BLUE, (32, 29), (38, 37), (32, 45), (26, 37)),
       line(DEEP_BLUE, (20, 48), (44, 48), width=2))

sketch("surname_zhao", box(WHITE, 9, 9, 55, 55, 6),
       line(INK, (17, 22), (33, 22)), line(INK, (18, 31), (34, 31)), line(INK, (25, 15), (25, 43)),
       line(INK, (25, 39), (34, 39)), line(INK, (20, 36), (15, 48)),
       line(INK, (20, 41), (29, 49), (49, 49)), line(INK, (37, 25), (47, 39)),
       line(INK, (48, 25), (38, 39)))

sketch("water_jar", poly(TAN, (16, 19), (47, 19), (51, 29), (49, 46), (44, 53),
                         (20, 53), (14, 46), (12, 30)), oval(BLUE, 15, 13, 48, 26),
       line(BROWN, (18, 43), (44, 43)))


@scene
def wide_eyes(d):
    for x in (19, 44):
        d.oval((x-9, 19, x+9, 44), WHITE)
        d.oval((x-4, 27, x+4, 38), BLUE)
        d.dot(x+1, 32, 2.8)
    d.line([(13, 14), (22, 12)], BROWN, 2.6)
    d.line([(37, 12), (47, 14)], BROWN, 2.6)


@scene
def eye_socket(d):
    face(d, 32, 32, 20)
    d.oval((33, 24, 45, 36), WHITE)
    d.dot(40, 30, 2.4)
    mark(d, 39, 30, 10)


sketch("mandarin_duck", oval(ORANGE, 11, 27, 52, 47), oval(GREEN, 35, 11, 53, 32),
       poly(RED, (51, 19), (59, 23), (50, 27)),
       poly(LILAC, (19, 31), (23, 18), (33, 25), (39, 37), (27, 39)),
       line(WHITE, (37, 25), (44, 26), (49, 22), width=2.4), dot(INK, 47, 19, 1.5),
       line(DEEP_BLUE, (10, 52), (18, 50), (27, 52), (46, 50), (56, 52)))


@scene
def plum_blossom(d):
    d.line([(11, 51), (30, 40), (48, 17)], BROWN, 3.9)
    d.line([(30, 39), (45, 43)], BROWN, 2.5)
    blossom(d, 38, 20, PINK, 8)
    blossom(d, 50, 42, RED, 5)


sketch("ripple", oval(PALE_BLUE, 8, 27, 56, 50), oval(BLUE, 16, 31, 48, 46),
       oval(PALE_BLUE, 23, 34, 41, 43), dot(DEEP_BLUE, 32, 37, 2.4),
       oval(BLUE, 29, 14, 35, 22))

sketch("glass_ring", box(CREAM, 9, 12, 55, 53, 3),
       arc(DEEP_BLUE, (15, 25, 48, 46), 0, 359, 2),
       dot(BLUE, 42, 21, 2.5), dot(BLUE, 50, 40, 1.9))


@scene
def dragonfly(d):
    d.oval((32, 11, 58, 24), PALE_BLUE)
    d.oval((6, 12, 32, 24), PALE_BLUE)
    d.oval((34, 25, 57, 36), PALE_BLUE)
    d.oval((7, 25, 30, 36), PALE_BLUE)
    limbs(d, [(32, 16), (32, 54)], BLUE, 5)
    d.oval((26, 11, 38, 21), GREEN)
    for y in (28, 37, 45):
        d.line([(30, y), (34, y)], DEEP_BLUE, 1.6)


sketch("food_wrap", poly(BLUE, (11, 30), (53, 30), (49, 44), (41, 51),
                         (22, 51), (15, 44)), oval(WHITE, 11, 25, 53, 38),
       poly(PALE_BLUE, (9, 26), (22, 15), (55, 22), (50, 33), (16, 34)),
       line(WHITE, (27, 21), (46, 26), width=2.4))

sketch("dagger", poly(STONE, (22, 43), (33, 24), (53, 10), (52, 22), (31, 47)),
       line(WHITE, (35, 35), (49, 17), width=2),
       line(BROWN, (19, 39), (33, 49), width=4),
       line(INK, (22, 45), (11, 54), width=7), line(TAN, (22, 45), (11, 54), width=4))


@scene
def team_two(d):
    person(d, 19, 17, BLUE)
    person(d, 46, 17, GREEN)
    mark(d, 46, 44, 12)


sketch("plow", line(BROWN, (13, 10), (36, 32), width=5),
       poly(STONE, (21, 43), (43, 29), (52, 34), (39, 48), (26, 49)),
       line(BROWN, (7, 55), (57, 55), width=2.5), line(BROWN, (10, 49), (17, 47), width=2))

sketch("crumpled_paper", poly(WHITE, (14, 17), (29, 14), (43, 19), (53, 30),
                              (48, 46), (35, 52), (17, 46), (11, 33)),
       line(STONE, (20, 18), (26, 33), (37, 26), (46, 30)),
       line(STONE, (16, 38), (26, 33), (35, 45), (45, 40)))

sketch("cushion", poly(LILAC, (12, 22), (20, 16), (46, 16), (53, 22),
                        (54, 44), (48, 49), (18, 49), (10, 44)),
       arc(WHITE, (18, 23, 46, 41), 6, 170, 2.5), dot(PINK, 30, 37, 2))


@scene
def upper_muscle(d):
    limbs(d, [(14, 47), (29, 47), (37, 33), (30, 20), (38, 14)], TAN, 9)
    d.oval((20, 30, 42, 48), TAN)
    d.arc((23, 31, 41, 45), 194, 346, RED, 2.7)


@scene
def algae(d):
    d.box((8, 13, 56, 52), PALE_BLUE, 5)
    for x, y in [(20, 28), (34, 21), (44, 31)]:
        d.line([(x, 49), (x-4, 41), (x+1, 34), (x-2, y)], LEAF, 3.5)
    d.dot(17, 22, 2.2, DEEP_BLUE)
    d.dot(48, 22, 2.2, DEEP_BLUE)


sketch("cell_diagram", box(CREAM, 8, 11, 56, 53, 3),
       box(GREEN, 11, 14, 31, 31, 1), box(GREEN, 33, 14, 53, 31, 1),
       box(GREEN, 11, 33, 31, 50, 1), box(GREEN, 33, 33, 53, 50, 1),
       dot(LILAC, 21, 22, 3.3), dot(LILAC, 43, 22, 3.3), dot(LILAC, 21, 42, 3.3),
       dot(LILAC, 43, 42, 3.3), arc(RED, (13, 34, 29, 49), 7, 344, 2.4))

sketch("coal", poly("#51555b", (9, 43), (17, 26), (34, 14), (47, 23),
                     (55, 42), (47, 51), (16, 52)),
       poly("#737c7a", (16, 30), (34, 15), (41, 27), (29, 33), (20, 39)),
       line(STONE, (32, 39), (40, 35), width=2))

sketch("unique_shape", oval(BLUE, 9, 24, 23, 39), oval(BLUE, 25, 24, 39, 39),
       box(ORANGE, 44, 24, 58, 39, 2), line(RED, (48, 17), (54, 17), width=2.4))

sketch("door_gap", box(TAN, 12, 9, 51, 55, 3),
       poly(ORANGE, (18, 12), (37, 9), (36, 55), (18, 53)), dot(INK, 29, 33),
       box(DEEP_BLUE, 38, 15, 45, 50, 1), arc(RED, (32, 23, 50, 41), 10, 348, 2.4))

sketch("pliers", oval(INK, 27, 26, 37, 36),
       poly(STONE, (28, 30), (15, 18), (16, 9), (24, 12), (32, 21), (34, 30)),
       poly(STONE, (35, 29), (32, 23), (41, 12), (48, 11), (49, 20), (40, 30)),
       line(RED, (31, 33), (15, 51), width=7), line(RED, (35, 33), (50, 51), width=7))

sketch("fence", box(TAN, 8, 27, 56, 33, 2), box(TAN, 8, 42, 56, 48, 2),
       box(BROWN, 12, 17, 18, 53, 2), box(BROWN, 29, 17, 35, 53, 2),
       box(BROWN, 46, 17, 52, 53, 2))

sketch("radish", poly(WHITE, (16, 25), (25, 21), (39, 24), (46, 31), (41, 43),
                       (32, 51), (24, 55), (24, 48), (18, 43), (14, 35)),
       poly(GREEN, (28, 27), (23, 19), (18, 14), (27, 12), (33, 18), (35, 13),
            (44, 9), (47, 14), (43, 20), (35, 26)),
       line(STONE, (22, 34), (27, 36), width=1.6))

sketch("oval_shape", oval(BLUE, 8, 19, 56, 47),
       line(WHITE, (14, 33), (50, 33), width=2.1))


@scene
def intestine(d):
    d.box((10, 12, 55, 53), CREAM, 6)
    curve = [(19, 48), (17, 21), (22, 17), (47, 17), (49, 22), (48, 45), (43, 49),
             (38, 45), (38, 28), (33, 24), (27, 27), (26, 37), (30, 42), (34, 39)]
    limbs(d, curve, PINK, 4.7)


sketch("vinegar", box(RED, 23, 8, 41, 17),
       poly(BROWN, (24, 17), (40, 17), (44, 25), (44, 53), (20, 53), (20, 25)),
       box(CREAM, 23, 31, 41, 45, 2), oval(ORANGE, 29, 33, 35, 43))

sketch("inkstone", oval(STONE, 9, 30, 53, 51), oval(INK, 17, 33, 43, 46),
       line(BROWN, (34, 36), (51, 13), width=4),
       poly(TAN, (30, 34), (38, 39), (33, 45), (27, 46)))

sketch("broken_plate", poly(WHITE, (9, 19), (27, 14), (35, 24), (28, 30),
                              (35, 39), (30, 46), (18, 45), (9, 39)),
       poly(WHITE, (39, 19), (53, 22), (56, 34), (49, 45), (36, 48),
            (42, 38), (34, 30), (41, 25)),
       line(DEEP_BLUE, (12, 29), (21, 24), width=2),
       line(DEEP_BLUE, (45, 25), (52, 32), width=2))


@scene
def chest(d):
    face(d, 32, 16, 8)
    d.shape([(22, 27), (42, 27), (50, 49), (45, 54), (19, 54), (14, 49)], BLUE)
    mark(d, 32, 36, 10)


sketch("dried_fruit", oval(TAN, 8, 21, 58, 52), oval(CREAM, 13, 23, 53, 46),
       oval(ORANGE, 18, 26, 29, 37), oval(RED, 29, 31, 40, 43), oval(TAN, 39, 26, 50, 36),
       line(BROWN, (23, 28), (24, 34), width=1.6), line(BROWN, (34, 33), (35, 39), width=1.6))

sketch("ship", poly(STONE, (8, 37), (57, 37), (49, 49), (17, 49)),
       box(STONE, 19, 26, 48, 37, 2), box(PALE_BLUE, 25, 22, 39, 29, 2),
       line(INK, (33, 23), (33, 10), width=2.5), poly(RED, (33, 11), (45, 13), (33, 18)),
       line(DEEP_BLUE, (9, 54), (20, 52), (31, 54), (45, 52), (56, 54)))

sketch("dough", box(TAN, 9, 27, 55, 54, 7), oval(CREAM, 15, 32, 48, 50),
       line(BROWN, (12, 26), (40, 17), width=8), line(TAN, (12, 26), (40, 17), width=5),
       arc(BROWN, (23, 36, 41, 48), 16, 166, 1.8))

sketch("off_center", box(CREAM, 8, 9, 56, 55, 4),
       line(STONE, (32, 13), (32, 51)), line(STONE, (12, 32), (52, 32)),
       oval(RED, 37, 34, 49, 46))


@scene
def vine(d):
    curve = [(9, 53), (17, 36), (26, 25), (38, 17), (48, 15), (54, 21),
             (51, 29), (44, 32), (38, 29), (41, 23)]
    d.line(curve, LEAF, 3.4)
    d.shape([(23, 29), (11, 21), (16, 16), (26, 18), (29, 24)], GREEN)
    d.shape([(31, 22), (30, 11), (40, 9), (42, 14), (37, 19)], GREEN)
    d.shape([(17, 37), (27, 38), (36, 36), (33, 45), (24, 47)], GREEN)


@scene
def shade_umbrella(d):
    face(d, 32, 40, 7)
    d.box((25, 48, 39, 57), BLUE, 4)
    d.oval((45, 7, 57, 19), YELLOW, BROWN, 1.5)
    d.line([(32, 21), (32, 31)], INK, 2.4)
    d.shape([(7, 30), (13, 21), (22, 17), (32, 16), (43, 18),
             (52, 23), (57, 30), (45, 27), (33, 29), (19, 27)], LILAC)
    d.line([(39, 30), (39, 52), (44, 54)], BROWN, 2.4)


sketch("upright_stick", box(TAN, 26, 8, 38, 53),
       line(BROWN, (32, 16), (32, 45), width=2),
       line(STONE, (11, 54), (52, 54), width=2.4))


@scene
def rail_cars(d):
    d.line([(7, 47), (58, 47)], BROWN, 2.3)
    for x, color in [(7, BLUE), (25, GREEN), (43, RED)]:
        d.box((x, 24, x+14, 40), color, 3)
        d.box((x+4, 27, x+10, 32), WHITE, 1, INK, 1.2)
        d.dot(x+4, 41, 2.3)
        d.dot(x+10, 41, 2.3)
        if x < 43:
            d.line([(x+14, 37), (x+18, 37)], INK, 1.9)
