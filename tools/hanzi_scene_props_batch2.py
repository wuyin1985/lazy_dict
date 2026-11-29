"""Original props and small scenes needed by the second character batch."""

from math import cos, pi, sin

from hanzi_scene_props import BLUE, BROWN, CREAM, DEEP_BLUE, GREEN, INK, LEAF, PINK, RED, STONE, TAN, WHITE, YELLOW


ORANGE = "#f8a75e"
LILAC = "#b6a6df"
PALE_BLUE = "#bfe7f4"
DRAWINGS = {}


def prop(draw):
    DRAWINGS[draw.__name__] = draw
    return draw


def mark(d, x, y, size=7):
    d.arc((x-size, y-size, x+size, y+size), 12, 348, RED, 2.5)


def arrow(d, start, end, color=DEEP_BLUE):
    x, y = end
    a, b = x-start[0], y-start[1]
    magnitude = (a*a + b*b) ** 0.5
    a, b = a/magnitude, b/magnitude
    d.line([start, end], color, 2.7)
    d.line([(x-6*a+4*b, y-6*b-4*a), end, (x-6*a-4*b, y-6*b+4*a)], color, 2.7)


def face(d, x, y, size=7, eyes=True):
    d.oval((x-size, y-size, x+size, y+size), TAN)
    if eyes:
        d.dot(x-size*0.3, y, 1.05)
        d.dot(x+size*0.3, y, 1.05)
        d.arc((x-size*0.36, y, x+size*0.36, y+size*0.65), 14, 166, BROWN, 1.3)


def person(d, x, y, shirt=BLUE):
    face(d, x, y)
    d.box((x-8, y+8, x+8, y+25), shirt, 4)
    d.line([(x-5, y+26), (x-5, y+34)], INK, 2.6)
    d.line([(x+5, y+26), (x+5, y+34)], INK, 2.6)


def limbs(d, points, color=BLUE, width=5):
    d.line(points, INK, width+2.7)
    d.line(points, color, width)


@prop
def eggshell(d):
    d.shape([(9, 34), (17, 24), (23, 31), (31, 19), (36, 28), (43, 23),
             (53, 31), (54, 40), (48, 51), (36, 56), (22, 54), (12, 46)], CREAM)
    d.shape([(42, 17), (50, 8), (56, 18), (50, 22)], CREAM)
    d.arc((15, 32, 50, 51), 21, 148, TAN, 2)


@prop
def rinse_rice(d):
    d.shape([(9, 33), (55, 33), (50, 45), (40, 52), (23, 52), (14, 45)], BLUE)
    d.oval((9, 27, 55, 39), PALE_BLUE)
    for x, y in [(17, 32), (24, 30), (30, 35), (38, 31), (45, 34), (51, 31)]:
        d.oval((x-2, y-1, x+2, y+1.4), WHITE, BROWN, 1)
    d.arc((15, 16, 48, 30), 203, 345, DEEP_BLUE, 2.5)
    arrow(d, (45, 19), (49, 24))


@prop
def doll(d):
    d.dot(18, 14, 5, BROWN)
    d.dot(46, 14, 5, BROWN)
    face(d, 32, 19, 12)
    d.arc((20, 6, 44, 24), 186, 351, BROWN, 3.8)
    limbs(d, [(27, 33), (18, 43), (13, 43)], TAN, 3)
    limbs(d, [(37, 33), (46, 43), (51, 43)], TAN, 3)
    d.shape([(26, 30), (38, 30), (45, 49), (19, 49)], LILAC)
    limbs(d, [(26, 50), (26, 56)], TAN, 3)
    limbs(d, [(38, 50), (38, 56)], TAN, 3)


@prop
def grass_patch(d):
    d.oval((6, 27, 58, 49), GREEN)
    for x, y in [(15, 19), (31, 14), (44, 21), (37, 29), (23, 32)]:
        d.line([(x-4, y), (x, y+7), (x+4, y)], LEAF, 2.4)


@prop
def transparent_glass(d):
    d.oval((16, 17, 46, 47), YELLOW, BROWN)
    d.box((23, 9, 56, 52), "#9dd8ed9c", 2, DEEP_BLUE)
    d.line([(38, 20), (49, 12)], WHITE, 2.4)
    d.line([(39, 30), (52, 19)], WHITE, 2.4)


@prop
def shoulder(d):
    person(d, 32, 15)
    limbs(d, [(24, 26), (17, 34), (14, 43)], BLUE, 4)
    limbs(d, [(40, 26), (47, 34), (50, 43)], BLUE, 4)
    mark(d, 42, 27, 8)


@prop
def waist(d):
    limbs(d, [(23, 52), (25, 33), (36, 24), (47, 25)], BLUE, 7)
    limbs(d, [(36, 26), (40, 37), (46, 44)], TAN, 3)
    face(d, 53, 26, 6)
    mark(d, 25, 33, 8)


@prop
def wood_stick(d):
    limbs(d, [(12, 51), (26, 38), (44, 15), (52, 11)], BROWN, 6)
    d.line([(25, 39), (37, 25)], TAN, 1.9)


@prop
def dipper(d):
    points = [(8, 13), (17, 25), (27, 32), (38, 31), (51, 26), (55, 44), (41, 48)]
    d.line(points+[points[3]], DEEP_BLUE, 1.8)
    for x, y in points:
        d.oval((x-3, y-3, x+3, y+3), YELLOW, BROWN, 1.2)


@prop
def pencil_lead(d):
    d.shape([(15, 43), (42, 13), (51, 21), (24, 51)], YELLOW)
    d.shape([(15, 43), (24, 51), (8, 56)], TAN)
    d.shape([(11, 51), (15, 54), (8, 56)], INK)
    d.line([(33, 39), (55, 16)], INK, 3)


def draw_box(d, x, y, side, color=TAN):
    h = side*0.19
    d.shape([(x, y+h), (x+side*0.5, y), (x+side, y+h), (x+side*0.5, y+2*h)], color)
    d.shape([(x, y+h), (x+side*0.5, y+2*h), (x+side*0.5, y+5*h),
             (x, y+4*h)], color)
    d.shape([(x+side*0.5, y+2*h), (x+side, y+h), (x+side, y+4*h),
             (x+side*0.5, y+5*h)], BROWN)


@prop
def open_box(d):
    draw_box(d, 10, 26, 44)
    d.shape([(10, 34), (5, 22), (30, 15), (32, 26)], TAN)
    d.shape([(32, 26), (38, 15), (59, 22), (54, 34)], TAN)
    d.shape([(10, 34), (32, 26), (54, 34), (32, 42)], "#936443")


@prop
def desk_lamp(d):
    d.box((11, 49, 45, 55), BLUE, 3)
    d.line([(23, 48), (18, 28), (31, 16)], DEEP_BLUE, 4)
    d.shape([(27, 17), (36, 10), (45, 12), (53, 23), (34, 30)], BLUE)
    d.oval((37, 22, 46, 30), YELLOW, BROWN, 1.4)
    for x, y in [(39, 35), (46, 34), (51, 31)]:
        d.line([(x, y), (x+2, y+4)], ORANGE, 1.7)


def glass(d, fill_to=None, crack=False):
    d.shape([(15, 14), (49, 14), (45, 50), (19, 50)], WHITE)
    if fill_to is not None:
        d.shape([(17, fill_to), (47, fill_to), (44, 49), (20, 49)], BLUE, DEEP_BLUE, 1.3)
    d.oval((15, 10, 49, 18), PALE_BLUE if fill_to is not None else WHITE)
    if crack:
        d.line([(38, 18), (33, 29), (39, 34), (34, 45)], INK, 2)


@prop
def full_glass(d):
    glass(d, 18)


@prop
def empty_glass(d):
    glass(d)


@prop
def cracked_cup(d):
    glass(d, crack=True)


@prop
def cup_bottom(d):
    glass(d)
    mark(d, 32, 50, 11)


@prop
def pour(d):
    d.shape([(7, 13), (24, 10), (37, 24), (25, 33)], PALE_BLUE)
    d.line([(37, 25), (42, 30), (44, 40)], DEEP_BLUE, 3.6)
    d.shape([(31, 39), (56, 39), (53, 54), (34, 54)], BLUE)
    d.oval((31, 36, 56, 42), PALE_BLUE)


@prop
def route_loop(d):
    d.arc((11, 14, 53, 51), 7, 348, DEEP_BLUE, 3.5)
    arrow(d, (42, 21), (51, 29))
    d.oval((27, 27, 37, 37), RED)


@prop
def broken_cookie(d):
    d.shape([(21, 10), (12, 15), (6, 27), (8, 43), (18, 51), (28, 52),
             (25, 43), (30, 36), (25, 26), (30, 15)], TAN)
    d.shape([(38, 12), (49, 17), (57, 31), (55, 44), (44, 52), (36, 51),
             (32, 43), (38, 36), (33, 27)], TAN)
    for x, y in [(18, 23), (18, 42), (40, 21), (47, 39)]:
        d.dot(x, y, 2.6, BROWN)


@prop
def carry_log(d):
    person(d, 30, 28)
    limbs(d, [(18, 18), (31, 16), (51, 12)], BROWN, 8)
    d.oval((11, 14, 22, 23), TAN)
    limbs(d, [(36, 39), (45, 37), (46, 17)], TAN, 3)


@prop
def basin(d):
    d.shape([(8, 26), (56, 26), (53, 40), (43, 50), (20, 50), (11, 41)], PINK)
    d.oval((8, 20, 56, 33), PALE_BLUE)
    d.arc((13, 22, 50, 31), 24, 155, DEEP_BLUE, 1.8)


@prop
def cotton(d):
    d.line([(30, 52), (32, 28)], LEAF, 3)
    d.shape([(32, 43), (18, 38), (16, 29), (27, 31)], GREEN)
    d.oval((15, 16, 34, 34), WHITE)
    d.oval((30, 16, 49, 34), WHITE)
    d.oval((22, 10, 42, 33), WHITE)
    d.shape([(15, 27), (22, 39), (34, 44), (48, 34), (37, 37), (30, 33), (24, 36)], GREEN)


@prop
def swallow(d):
    d.shape([(7, 35), (17, 27), (26, 29), (40, 12), (53, 10), (41, 28),
             (35, 35), (54, 43), (42, 44), (56, 53), (38, 50),
             (26, 42), (18, 43), (12, 39)], "#555c69")
    d.shape([(13, 35), (22, 33), (31, 36), (25, 42), (18, 42)], WHITE)
    d.dot(18, 32, 1.4)


@prop
def dry_clothes(d):
    d.line([(7, 17), (57, 17)], BROWN, 2.5)
    d.shape([(21, 17), (29, 19), (35, 19), (43, 17), (50, 27), (43, 32),
             (40, 28), (40, 51), (24, 51), (24, 28), (21, 32), (14, 27)], BLUE)
    d.dot(21, 17, 2.5, YELLOW)
    d.dot(43, 17, 2.5, YELLOW)
    d.oval((48, 35, 58, 45), YELLOW, BROWN, 1.3)


@prop
def belly(d):
    face(d, 32, 13, 7)
    d.oval((15, 20, 49, 47), BLUE)
    limbs(d, [(24, 44), (21, 54)], BLUE, 5)
    limbs(d, [(39, 44), (42, 54)], BLUE, 5)
    d.oval((25, 28, 39, 41), CREAM, DEEP_BLUE, 1.5)
    d.dot(32, 35, 1.3, BROWN)


@prop
def lake(d):
    d.shape([(6, 37), (16, 25), (29, 21), (45, 22), (54, 29), (58, 39),
             (51, 48), (32, 53), (17, 48)], BLUE)
    d.line([(15, 37), (27, 34), (40, 35), (49, 32)], WHITE, 2)
    d.line([(23, 44), (39, 43)], DEEP_BLUE, 2)
    d.shape([(39, 22), (45, 14), (51, 10), (54, 18), (57, 28), (49, 25)], GREEN)


@prop
def collar(d):
    d.shape([(18, 18), (27, 15), (37, 15), (46, 18), (57, 30), (47, 37),
             (43, 31), (43, 53), (21, 53), (21, 31), (17, 37), (7, 30)], BLUE)
    d.shape([(25, 15), (39, 15), (44, 26), (37, 31), (32, 25),
             (27, 31), (20, 26)], WHITE)
    mark(d, 32, 22, 14)


@prop
def bitten_apple(d):
    d.shape([(14, 20), (23, 17), (31, 22), (40, 17), (49, 20), (44, 26),
             (47, 31), (43, 35), (51, 40), (46, 48), (35, 52), (31, 49),
             (22, 52), (12, 45), (9, 32)], RED)
    d.line([(31, 21), (31, 14), (35, 9)], BROWN, 2.8)
    d.shape([(34, 14), (39, 9), (49, 9), (44, 15)], GREEN)


@prop
def lined_blocks(d):
    for i, fill in enumerate([RED, YELLOW, BLUE]):
        d.box((8+i*17, 22, 20+i*17, 43), fill, 2)
    d.line([(7, 46), (56, 46)], BROWN, 2)


@prop
def summit(d):
    d.shape([(6, 53), (32, 10), (58, 53)], BLUE)
    d.shape([(20, 30), (32, 10), (43, 29), (35, 27), (30, 32), (26, 28)], WHITE)
    mark(d, 32, 12, 8)


@prop
def round_child(d):
    face(d, 32, 14, 8)
    d.oval((17, 23, 47, 47), ORANGE)
    limbs(d, [(23, 29), (14, 32), (12, 40)], TAN, 4)
    limbs(d, [(41, 29), (50, 32), (52, 40)], TAN, 4)
    limbs(d, [(24, 45), (23, 55)], BLUE, 5)
    limbs(d, [(40, 45), (41, 55)], BLUE, 5)


def draw_tadpole(d, x, y, scale=1):
    limb = [(x-3*scale, y+3*scale), (x-9*scale, y+6*scale),
            (x-15*scale, y+3*scale), (x-22*scale, y+9*scale)]
    d.line(limb, LEAF, 2.7*scale)
    d.oval((x-7*scale, y-6*scale, x+7*scale, y+7*scale), GREEN, INK, 1.8*scale)
    d.dot(x+3*scale, y-1*scale, 1.2*scale)


@prop
def tadpole(d):
    d.oval((8, 12, 56, 49), PALE_BLUE)
    draw_tadpole(d, 42, 28, 1.3)
    d.line([(16, 26), (23, 23)], WHITE, 2)


@prop
def tadpoles(d):
    d.oval((6, 9, 58, 55), PALE_BLUE)
    for x, y, scale in [(28, 20, 0.68), (45, 30, 0.76), (32, 42, 0.72)]:
        draw_tadpole(d, x, y, scale)


@prop
def pocket(d):
    d.shape([(10, 14), (53, 14), (50, 44), (33, 53), (14, 44)], BLUE)
    d.line([(15, 20), (49, 20)], WHITE, 2.4)
    d.line([(19, 22), (21, 39), (33, 45), (45, 39), (47, 22)], DEEP_BLUE, 1.7)


@prop
def cape(d):
    face(d, 32, 14)
    d.shape([(26, 21), (38, 21), (51, 52), (32, 57), (13, 52)], LILAC)
    d.line([(31, 24), (31, 48)], WHITE, 1.9)
    d.oval((28, 22, 35, 29), YELLOW)


@prop
def squat(d):
    face(d, 27, 24)
    limbs(d, [(25, 33), (27, 45), (42, 40), (46, 51), (52, 51)], BLUE, 6)
    limbs(d, [(28, 34), (38, 35), (43, 39)], TAN, 3)
    d.line([(11, 55), (54, 55)], BROWN, 2)


@prop
def hair(d):
    face(d, 31, 34, 19)
    d.shape([(11, 30), (11, 19), (17, 10), (24, 9), (33, 7),
             (43, 11), (51, 19), (51, 32), (44, 25), (39, 27),
             (33, 22), (27, 26), (20, 23), (16, 31)], BROWN)
    d.line([(19, 18), (25, 14), (34, 13)], TAN, 2.1)


@prop
def belt(d):
    d.box((7, 24, 57, 40), BROWN, 4)
    d.box((18, 20, 35, 44), YELLOW, 3)
    d.box((22, 25, 31, 39), BROWN, 2)
    d.line([(24, 32), (30, 32)], YELLOW, 1.8)
    for x in (41, 47, 53):
        d.dot(x, 32, 1.3)


@prop
def water_pipe(d):
    limbs(d, [(12, 16), (12, 30), (16, 36), (43, 36), (48, 40), (48, 49)], BLUE, 11)
    d.box((8, 13, 17, 19), STONE, 1)
    d.box((42, 45, 54, 50), STONE, 2)
    d.dot(48, 55, 2.1, DEEP_BLUE)


@prop
def snowfall(d):
    for x, y in [(10, 17), (29, 10), (46, 19), (21, 35), (48, 40), (35, 49)]:
        for dx, dy in [(0, 5), (4, 3), (4, -3)]:
            d.line([(x-dx, y-dy), (x+dx, y+dy)], DEEP_BLUE, 1.8)


@prop
def hanger(d):
    d.arc((26, 9, 38, 20), 190, 402, BROWN, 2.8)
    d.line([(33, 19), (33, 23), (8, 40), (10, 45), (54, 45), (56, 40), (33, 23)], BROWN, 2.8)
    d.line([(16, 46), (48, 46), (45, 54), (19, 54), (16, 46)], RED, 2.8)


@prop
def sail(d):
    d.line([(32, 7), (32, 49)], BROWN, 2.6)
    d.shape([(29, 12), (29, 40), (11, 40)], WHITE)
    d.shape([(36, 19), (47, 39), (36, 39)], YELLOW)
    d.shape([(9, 46), (54, 46), (47, 54), (18, 54)], RED)
    mark(d, 27, 26, 12)


@prop
def bay(d):
    d.box((7, 9, 57, 55), BLUE, 7)
    d.shape([(10, 14), (26, 14), (36, 20), (29, 25), (23, 24), (17, 31),
             (20, 39), (30, 43), (41, 38), (52, 40), (54, 51), (10, 51)], GREEN)
    d.line([(31, 31), (38, 28), (45, 30)], WHITE, 2)


@prop
def hanging_rope(d):
    d.line([(12, 10), (52, 10)], BROWN, 3)
    limbs(d, [(32, 11), (32, 40), (33, 47), (36, 50)], TAN, 4)
    arrow(d, (47, 26), (47, 49))


@prop
def creek(d):
    d.shape([(6, 50), (12, 46), (27, 40), (36, 32), (29, 27), (19, 24),
             (15, 17), (22, 10), (31, 9), (29, 16), (43, 20), (49, 29),
             (41, 41), (27, 52), (17, 55)], BLUE)
    d.line([(14, 51), (30, 44), (43, 34)], WHITE, 1.9)
    d.oval((13, 35, 24, 39), STONE)
    d.oval((46, 41, 53, 46), STONE)


def trunk(d, color=BROWN, width=6):
    limbs(d, [(32, 54), (31, 34), (33, 20)], color, width)


@prop
def banyan(d):
    trunk(d, width=8)
    d.line([(31, 35), (18, 27)], BROWN, 4)
    d.line([(32, 36), (47, 29)], BROWN, 4)
    for x, y in [(15, 27), (24, 25), (43, 26), (52, 26)]:
        d.line([(x, y), (x-1, 49)], TAN, 2.4)
    for bounds in [(6, 15, 23, 32), (11, 9, 35, 29), (26, 11, 48, 29), (39, 14, 58, 32)]:
        d.oval(bounds, GREEN)


@prop
def wutong_leaf(d):
    d.shape([(32, 49), (19, 43), (10, 29), (18, 31), (14, 16), (25, 25),
             (25, 14), (31, 8), (37, 15), (39, 25), (51, 17), (46, 31),
             (55, 29), (44, 43)], GREEN)
    d.line([(32, 55), (32, 22)], LEAF, 2.3)
    d.line([(32, 39), (22, 33)], LEAF, 2)
    d.line([(32, 38), (43, 32)], LEAF, 2)


@prop
def wutong_tree(d):
    trunk(d, "#a9a58a", 7)
    for x, y in [(16, 30), (26, 24), (46, 24), (49, 34)]:
        d.line([(32, 44), (x, y)], BROWN, 3.1)
    for x, y in [(13, 28), (22, 17), (34, 13), (46, 17), (53, 28)]:
        d.shape([(x-7, y+4), (x-9, y-1), (x-4, y), (x, y-7),
                 (x+4, y), (x+8, y-1), (x+6, y+5), (x, y+7)], GREEN)


@prop
def pine(d):
    trunk(d, width=6)
    for x, y, width in [(14, 38, 32), (41, 30, 26), (24, 21, 25), (37, 14, 21)]:
        d.oval((x-width*0.49, y-6, x+width*0.49, y+5), LEAF)
    d.line([(18, 55), (48, 55)], BROWN, 2)


@prop
def cypress(d):
    trunk(d, width=5)
    d.shape([(31, 7), (36, 12), (43, 30), (43, 43), (37, 48),
             (25, 49), (20, 43), (21, 30), (26, 15)], LEAF)
    for x, y in [(28, 23), (34, 28), (24, 35), (32, 39), (38, 37)]:
        d.arc((x-3, y-3, x+3, y+3), 5, 175, GREEN, 1.5)


@prop
def birch(d):
    trunk(d, WHITE, 9)
    for y, x in [(34, 32), (40, 28), (46, 34), (51, 29)]:
        d.line([(x-3, y), (x+2, y+1)], STONE, 2)
    d.line([(31, 34), (20, 24)], INK, 2.6)
    d.line([(32, 38), (45, 28)], INK, 2.6)
    for x, y in [(17, 21), (37, 14), (48, 24)]:
        d.oval((x-10, y-6, x+9, y+8), "#a4cc6a")


@prop
def apricot(d):
    d.oval((10, 18, 52, 53), ORANGE)
    d.arc((20, 17, 48, 53), 99, 262, "#c47a49", 2.5)
    d.line([(31, 18), (34, 10)], BROWN, 2.5)
    d.shape([(34, 13), (39, 7), (49, 6), (47, 12), (40, 16)], GREEN)


@prop
def fir(d):
    trunk(d, width=5)
    d.shape([(32, 6), (43, 24), (39, 24), (50, 38), (45, 37), (54, 49),
             (11, 49), (20, 37), (15, 38), (26, 24), (21, 24)], "#428575")
    d.line([(32, 17), (32, 46)], GREEN, 1.9)


@prop
def osmanthus(d):
    d.line([(11, 53), (33, 34), (53, 11)], BROWN, 3)
    for points in [[(21, 45), (12, 28), (14, 23), (25, 32)],
                   [(42, 26), (43, 13), (55, 14), (52, 22)]]:
        d.shape(points, GREEN)
    for x, y in [(25, 17), (31, 22), (36, 15), (40, 8), (37, 31), (44, 37), (50, 29)]:
        d.oval((x-3.5, y-3, x+3.5, y+3), YELLOW, BROWN, 1)


@prop
def boundary(d):
    d.box((8, 15, 56, 47), GREEN, 4)
    d.shape([(33, 16), (29, 24), (34, 34), (31, 46), (53, 46), (55, 18)],
            BLUE, None)
    for points in [[(33, 15), (30, 22)], [(30, 26), (34, 33)], [(33, 38), (31, 47)]]:
        d.line(points, RED, 2.7)


@prop
def keyhole(d):
    d.box((11, 11, 53, 53), TAN, 8)
    d.shape([(27, 47), (28, 31), (24, 25), (25, 20), (29, 17),
             (35, 17), (39, 20), (40, 25), (36, 31), (37, 47)], INK)


def bird_body(d, colors):
    back, belly_color = colors
    d.shape([(10, 47), (20, 29), (32, 22), (34, 15), (44, 12), (52, 18),
             (58, 21), (52, 25), (48, 37), (42, 43), (31, 45), (20, 49)], back)
    d.shape([(28, 31), (39, 27), (49, 27), (45, 39), (36, 43), (25, 43)],
            belly_color)
    d.dot(46, 21, 1.6)
    d.line([(34, 45), (33, 52), (38, 52)], BROWN, 2)


@prop
def sparrow(d):
    bird_body(d, (BROWN, CREAM))
    d.dot(41, 28, 2, BROWN)


@prop
def magpie(d):
    bird_body(d, ("#525b68", WHITE))
    d.shape([(11, 44), (26, 42), (29, 44), (5, 54)], DEEP_BLUE)


@prop
def brocade(d):
    d.box((9, 11, 55, 53), LILAC, 4)
    d.line([(14, 14), (14, 50)], CREAM, 2.1)
    d.line([(50, 14), (50, 50)], CREAM, 2.1)
    for x, y in [(23, 23), (41, 23), (32, 33), (23, 43), (41, 43)]:
        d.shape([(x-4, y), (x, y-5), (x+4, y), (x, y+5)], YELLOW, BROWN, 1.2)


@prop
def geese(d):
    for x, y in [(12, 16), (22, 25), (32, 34), (42, 25), (52, 16)]:
        d.line([(x-6, y+1), (x-3, y-1), (x, y+3), (x+3, y-1), (x+6, y+1)],
               INK, 2.4)
    d.arc((12, 37, 53, 55), 191, 340, DEEP_BLUE, 2)


@prop
def deep_water(d):
    d.box((7, 16, 57, 53), BLUE, 4)
    d.line([(12, 19), (22, 17), (31, 20), (44, 17), (52, 19)], WHITE, 2.2)
    d.line([(13, 46), (49, 46)], DEEP_BLUE, 3)
    arrow(d, (33, 23), (33, 44), INK)


@prop
def seasons(d):
    for index, color in enumerate([GREEN, YELLOW, ORANGE, PALE_BLUE]):
        x, y = 7 + (index % 2)*27, 8 + (index//2)*26
        d.box((x, y, x+23, y+22), color, 3)
    d.line([(13, 23), (19, 17), (19, 13), (23, 16)], LEAF, 2)
    d.oval((40, 14, 50, 24), CREAM, BROWN, 1.4)
    d.shape([(12, 47), (16, 39), (24, 38), (23, 45), (17, 50)], RED)
    d.line([(40, 44), (50, 44)], WHITE, 1.8)
    d.line([(45, 39), (45, 49)], WHITE, 1.8)


@prop
def wheat(d):
    d.line([(22, 55), (43, 9)], BROWN, 2.2)
    for n in range(4):
        x, y = 25+n*4, 38-n*7
        d.oval((x-7, y-5, x+1, y+3), YELLOW, BROWN, 1.4)
        d.oval((x+2, y-1, x+10, y+7), TAN, BROWN, 1.4)
    d.oval((39, 8, 47, 17), YELLOW, BROWN, 1.4)


@prop
def fertilize(d):
    d.shape([(7, 31), (20, 31), (28, 52), (6, 52)], TAN)
    for x, y in [(10, 39), (17, 43), (21, 36), (39, 48), (46, 49), (50, 47)]:
        d.dot(x, y, 1.6, BROWN)
    d.line([(45, 50), (43, 29), (47, 20)], LEAF, 2.7)
    d.shape([(43, 36), (35, 33), (30, 25), (39, 26), (44, 32)], GREEN)
    d.shape([(45, 30), (49, 23), (57, 22), (53, 28), (45, 34)], GREEN)


@prop
def valley(d):
    d.shape([(6, 50), (6, 38), (16, 15), (24, 26), (32, 39),
             (39, 28), (49, 12), (58, 35), (58, 50)], GREEN)
    d.shape([(31, 38), (34, 38), (36, 44), (31, 50), (24, 50)], BLUE, None)


@prop
def bitter_melon(d):
    d.shape([(9, 50), (13, 38), (17, 32), (22, 32), (22, 25), (28, 20),
             (34, 21), (36, 15), (43, 14), (49, 9), (53, 11), (52, 16),
             (49, 20), (50, 25), (45, 33), (39, 33), (38, 38), (32, 43),
             (27, 42), (23, 48), (15, 53)], GREEN)
    d.line([(17, 47), (30, 38), (38, 27), (49, 16)], LEAF, 2.2)


@prop
def dashed(d):
    for x in (7, 24, 41):
        d.box((x, 27, x+12, 36), BLUE, 3)


@prop
def paper_flower(d):
    d.line([(33, 32), (31, 54)], LEAF, 2.7)
    d.shape([(31, 47), (22, 43), (15, 44), (22, 50)], GREEN)
    d.shape([(32, 13), (43, 10), (51, 22), (43, 32), (49, 41),
             (36, 44), (31, 38), (23, 45), (12, 36), (19, 27), (12, 18),
             (23, 10)], PINK)
    d.line([(19, 18), (31, 28), (43, 17)], RED, 1.7)
    d.line([(24, 38), (31, 28), (43, 35)], RED, 1.7)
    d.oval((27, 24, 35, 32), YELLOW, BROWN, 1.2)


@prop
def empty_purse(d):
    d.shape([(14, 28), (24, 18), (40, 18), (51, 31), (52, 47),
             (45, 54), (17, 53), (11, 45)], PINK)
    d.oval((19, 15, 45, 27), BROWN)
    d.box((20, 28, 43, 46), CREAM, 4, BROWN)
    d.line([(26, 37), (37, 37)], BROWN, 2.3)


@prop
def watering(d):
    d.shape([(10, 18), (29, 17), (31, 34), (11, 36)], BLUE)
    d.arc((5, 14, 22, 34), 60, 271, DEEP_BLUE, 2.8)
    d.shape([(31, 24), (42, 18), (47, 22), (33, 30)], PALE_BLUE)
    for x, y in [(48, 26), (50, 31), (52, 36)]:
        d.dot(x, y, 1.7, DEEP_BLUE)
    d.line([(47, 55), (46, 44)], LEAF, 2.7)
    d.oval((39, 37, 50, 46), PINK)
    d.line([(40, 55), (56, 55)], BROWN, 3)


@prop
def spilled_water(d):
    d.shape([(9, 16), (24, 10), (39, 27), (22, 37)], PALE_BLUE)
    d.oval((24, 22, 42, 32), BLUE)
    d.shape([(38, 30), (50, 37), (51, 41), (57, 45), (49, 52), (29, 52),
             (19, 46), (23, 43), (38, 44)], BLUE, DEEP_BLUE, 1.8)
    d.dot(53, 31, 2, DEEP_BLUE)


@prop
def shoelace(d):
    d.box((11, 24, 53, 53), BLUE, 13)
    d.line([(19, 38), (43, 38)], WHITE, 2.7)
    d.arc((13, 13, 33, 31), 35, 380, BROWN, 2.7)
    d.arc((31, 13, 51, 31), 167, 496, BROWN, 2.7)
    d.line([(32, 26), (27, 34)], BROWN, 2.5)
    d.line([(32, 26), (38, 34)], BROWN, 2.5)


@prop
def swing(d):
    d.line([(10, 54), (19, 11), (45, 11), (54, 54)], BROWN, 3)
    d.line([(26, 12), (22, 39)], INK, 2)
    d.line([(39, 12), (33, 39)], INK, 2)
    d.box((18, 39, 37, 43), BLUE, 2)
    d.arc((17, 40, 54, 53), 8, 145, DEEP_BLUE, 2)


@prop
def cage(d):
    d.box((10, 10, 54, 53), CREAM, 8)
    for x in (17, 24, 32, 40, 47):
        d.line([(x, 14), (x, 48)], BROWN, 1.9)
    d.shape([(39, 27), (54, 27), (59, 34), (59, 49), (51, 47), (39, 45)], WHITE)


@prop
def lean(d):
    d.line([(49, 10), (49, 55)], BROWN, 3.5)
    face(d, 39, 19, 6)
    limbs(d, [(44, 29), (30, 42), (22, 51)], BLUE, 6)
    limbs(d, [(32, 41), (33, 52)], BLUE, 5)
    limbs(d, [(38, 31), (32, 38), (25, 38)], TAN, 3)


@prop
def look_up(d):
    face(d, 23, 23, 10, False)
    d.dot(24, 19, 2)
    d.shape([(27, 24), (37, 18), (36, 28), (31, 30)], TAN)
    d.box((14, 35, 31, 52), BLUE, 5)
    arrow(d, (38, 25), (52, 11))


@prop
def measuring_gap(d):
    d.oval((7, 16, 18, 27), RED)
    d.oval((46, 16, 57, 27), RED)
    d.box((9, 34, 55, 45), YELLOW, 2)
    for x in range(13, 55, 6):
        d.line([(x, 36), (x, 41)], BROWN, 1.5)


@prop
def stamp_cut(d):
    d.box((14, 27, 54, 52), TAN, 3)
    d.line([(20, 45), (28, 34), (36, 43), (45, 34)], RED, 2)
    limbs(d, [(29, 33), (47, 13)], DEEP_BLUE, 5)


@prop
def steel_beam(d):
    d.shape([(9, 15), (20, 9), (55, 9), (47, 16), (47, 25), (43, 26),
             (43, 42), (49, 42), (49, 52), (39, 56), (10, 56), (10, 47),
             (17, 47), (17, 25), (9, 25)], STONE)
    d.line([(10, 16), (35, 16), (35, 26), (29, 26), (29, 46), (36, 46),
            (36, 55)], DEEP_BLUE, 2.6)


@prop
def clay(d):
    d.oval((13, 12, 52, 53), TAN)
    d.arc((17, 16, 48, 43), 89, 212, BROWN, 2.5)
    d.arc((25, 25, 43, 51), 264, 365, BROWN, 2)


@prop
def mud(d):
    d.shape([(8, 45), (6, 39), (15, 34), (25, 35), (32, 26), (44, 29),
             (46, 34), (55, 34), (59, 41), (53, 49), (38, 52), (23, 50)], BROWN)
    for x, y in [(19, 43), (32, 40), (41, 45), (47, 38)]:
        d.dot(x, y, 2.3, TAN)


@prop
def circle_of_people(d):
    d.oval((13, 12, 51, 51), WHITE, DEEP_BLUE, 2)
    for i in range(7):
        x, y = 32+22*cos(i*2*pi/7), 32+22*sin(i*2*pi/7)
        d.oval((x-4, y-4, x+4, y+4), RED if i == 0 else TAN)


@prop
def track(d):
    d.box((6, 16, 58, 49), RED, 16)
    d.box((14, 23, 50, 42), GREEN, 10)
    d.arc((9, 19, 55, 46), 3, 348, WHITE, 2.3)


@prop
def pagoda(d):
    for x, y, width in [(25, 11, 14), (21, 20, 22), (17, 30, 30), (12, 41, 40)]:
        d.box((x+5, y+4, x+width-5, y+13), TAN, 2)
        d.shape([(x, y+4), (x+width/2, y-2), (x+width, y+4)], RED)
    d.line([(10, 54), (54, 54)], BROWN, 2)


@prop
def floor_three(d):
    d.box((12, 10, 52, 55), TAN, 3)
    d.box((13, 11, 51, 23), BLUE, 2)
    for y in (22, 38):
        d.line([(13, y), (51, y)], INK, 2)
    for x in (20, 35):
        for y in (14, 27, 43):
            d.box((x, y, x+8, y+5), WHITE, 1, DEEP_BLUE, 1)
    arrow(d, (8, 23), (8, 13))


@prop
def waterfall(d):
    d.shape([(8, 47), (13, 17), (23, 12), (48, 12), (54, 21), (56, 49)], STONE)
    d.shape([(24, 14), (42, 14), (41, 24), (41, 36), (46, 47), (51, 53),
             (14, 53), (21, 43), (24, 33)], BLUE, DEEP_BLUE)
    d.line([(28, 21), (28, 39), (23, 47)], WHITE, 2.6)
    d.line([(36, 25), (36, 41)], WHITE, 2.1)
    d.dot(49, 37, 2.5, BLUE)


@prop
def fabric(d):
    d.shape([(10, 16), (23, 13), (34, 17), (47, 12), (54, 16), (52, 48),
             (44, 51), (32, 46), (22, 51), (10, 45)], LILAC)
    for x, y in [(20, 22), (37, 29), (46, 20), (18, 37), (31, 39)]:
        d.dot(x, y, 3.2, WHITE)
        d.dot(x, y, 1.3, ORANGE)


@prop
def stove(d):
    d.box((9, 29, 55, 48), STONE, 5)
    d.oval((17, 24, 47, 39), DEEP_BLUE)
    d.shape([(29, 36), (24, 30), (27, 23), (28, 17), (35, 25), (38, 20),
             (41, 28), (38, 35)], ORANGE)
    d.dot(44, 43, 2, WHITE)


@prop
def chimney(d):
    d.box((34, 29, 45, 43), RED, 2)
    d.shape([(9, 49), (30, 31), (56, 49)], TAN)
    d.line([(15, 50), (15, 55), (49, 55), (49, 50)], BROWN, 2.5)
    d.arc((27, 14, 45, 31), 158, 280, STONE, 3.5)
    d.arc((33, 7, 49, 25), 55, 186, STONE, 3.2)


@prop
def region(d):
    d.box((6, 11, 58, 53), PALE_BLUE, 5)
    d.shape([(14, 31), (21, 16), (37, 21), (48, 17), (52, 33), (36, 46),
             (26, 42), (14, 46)], GREEN)
    d.box((17, 24, 41, 45), None, 4, RED, 3)


@prop
def guardian(d):
    d.box((9, 9, 55, 56), CREAM, 4, RED)
    d.shape([(20, 23), (23, 16), (32, 12), (41, 16), (45, 23)], BLUE)
    face(d, 32, 28, 8)
    d.shape([(25, 35), (40, 35), (47, 50), (17, 50)], RED)
    d.shape([(25, 42), (32, 46), (40, 42), (40, 49), (32, 54), (24, 49)], YELLOW)


@prop
def immortal(d):
    face(d, 31, 16, 7)
    d.shape([(26, 22), (37, 22), (50, 41), (16, 41)], LILAC)
    d.line([(27, 25), (36, 34)], CREAM, 2.5)
    d.oval((9, 42, 30, 54), WHITE)
    d.oval((25, 40, 47, 56), WHITE)
    d.oval((44, 44, 57, 54), WHITE)


@prop
def grabbing(d):
    d.oval((24, 22, 42, 40), YELLOW)
    limbs(d, [(7, 15), (17, 24), (23, 28)], TAN, 5)
    limbs(d, [(57, 50), (48, 41), (42, 35)], TAN, 5)
    d.line([(27, 15), (31, 11)], RED, 2)
    d.line([(38, 48), (34, 53)], RED, 2)


@prop
def dense_tree(d):
    trunk(d, width=7)
    for x, y in [(16, 23), (22, 15), (34, 13), (45, 16), (51, 25),
                 (43, 31), (30, 32), (18, 30)]:
        d.oval((x-8, y-7, x+8, y+9), GREEN)
    d.line([(23, 39), (32, 34), (44, 40)], LEAF, 2)


@prop
def serve_rice(d):
    d.shape([(8, 41), (43, 41), (38, 51), (30, 55), (20, 55), (12, 50)], BLUE)
    d.oval((10, 34, 40, 44), WHITE)
    d.line([(37, 22), (53, 10)], BROWN, 4)
    d.oval((26, 18, 42, 30), CREAM)
    for x, y in [(31, 22), (37, 25), (31, 26)]:
        d.dot(x, y, 1, BROWN)


@prop
def center_person(d):
    d.oval((7, 8, 57, 56), None, DEEP_BLUE, 3)
    person(d, 32, 18, RED)


@prop
def hidden_bird(d):
    d.oval((12, 12, 44, 42), BLUE)
    d.shape([(18, 28), (7, 25), (18, 21)], YELLOW)
    d.dot(22, 23, 2.5)
    d.shape([(14, 51), (29, 32), (45, 25), (56, 23), (52, 40),
             (43, 48), (31, 53)], GREEN)
    d.line([(18, 53), (46, 34)], LEAF, 2.6)


@prop
def reflection(d):
    d.shape([(8, 28), (26, 12), (38, 26), (47, 18), (57, 28)], GREEN)
    d.line([(7, 33), (57, 33)], DEEP_BLUE, 2.7)
    d.shape([(8, 39), (26, 52), (38, 40), (47, 46), (56, 39)], BLUE, DEEP_BLUE)


@prop
def ditch(d):
    d.shape([(6, 22), (18, 22), (24, 42), (40, 42), (46, 22), (57, 22),
             (57, 53), (6, 53)], TAN)
    d.shape([(21, 32), (43, 32), (39, 43), (25, 43)], BLUE, DEEP_BLUE)
    d.line([(9, 19), (13, 14), (16, 18)], LEAF, 2)
    d.line([(46, 18), (50, 14), (55, 17)], LEAF, 2)


def hill(d, steep):
    peak = 9 if steep else 21
    d.shape([(7, 50), (14, 48), (22, 43), (30, 37), (40, peak+6),
             (47, peak), (57, peak+1), (57, 55), (7, 55)], GREEN)
    arrow(d, (28, 33 if steep else 33), (42, peak+4), DEEP_BLUE)


@prop
def slope(d):
    hill(d, False)


@prop
def steep_slope(d):
    hill(d, True)


@prop
def dense_woods(d):
    for x, y in [(20, 9), (41, 9), (28, 17), (7, 22), (48, 22),
                 (15, 33), (34, 31), (45, 38), (24, 46)]:
        d.line([(x+4, y+3), (x+4, y+14)], BROWN, 2.2)
        d.oval((x, y, x+11, y+10), GREEN)


@prop
def twig(d):
    limbs(d, [(12, 53), (28, 40), (40, 20), (53, 9)], BROWN, 4)
    d.line([(27, 40), (17, 30), (12, 23)], BROWN, 3)
    d.line([(37, 23), (31, 15), (31, 9)], BROWN, 3)
    d.line([(30, 35), (43, 35), (53, 28)], BROWN, 3)
    d.oval((45, 24, 57, 31), GREEN)


@prop
def pale(d):
    d.oval((9, 19, 31, 44), BLUE, DEEP_BLUE, 1.8)
    d.oval((34, 19, 56, 44), "#dfedf5", DEEP_BLUE, 1.8)
    arrow(d, (21, 52), (44, 52))


@prop
def reach_apple(d):
    face(d, 20, 25, 7)
    d.box((13, 34, 28, 51), BLUE, 5)
    limbs(d, [(27, 37), (34, 29), (43, 23)], TAN, 4)
    d.oval((43, 12, 57, 26), RED)
    d.line([(50, 13), (53, 8)], BROWN, 2)


@prop
def market(d):
    d.box((10, 25, 54, 54), TAN, 3)
    d.shape([(7, 26), (14, 13), (50, 13), (57, 26)], RED)
    for x in (17, 30, 43):
        d.line([(x+1, 15), (x-1, 24)], WHITE, 3.2)
    d.box((15, 30, 48, 42), CREAM, 2)
    for x, color in [(21, RED), (31, GREEN), (42, YELLOW)]:
        d.oval((x-3, 32, x+3, 39), color, BROWN, 1.1)


@prop
def nail(d):
    d.shape([(17, 44), (43, 17), (48, 22), (22, 49), (12, 55)], STONE)
    d.box((39, 13, 54, 20), STONE, 3)


@prop
def staple(d):
    d.box((12, 18, 51, 53), CREAM, 4)
    d.box((16, 15, 46, 49), WHITE, 3)
    for y in (25, 43):
        d.line([(19, y+3), (24, y), (28, y+3)], DEEP_BLUE, 2.4)
    d.line([(31, 27), (41, 27)], STONE, 2)
    d.line([(31, 36), (41, 36)], STONE, 2)


@prop
def rug(d):
    d.shape([(13, 20), (49, 20), (56, 47), (7, 47)], LILAC)
    d.line([(13, 40), (51, 40)], CREAM, 2.4)
    d.line([(13, 26), (49, 26)], CREAM, 2.4)
    for x in (13, 21, 29, 37, 45, 53):
        d.line([(x, 48), (x, 54)], BROWN, 2)


@prop
def qr(d):
    d.box((8, 8, 56, 56), WHITE, 3)
    for x, y in [(13, 13), (39, 13), (13, 39)]:
        d.box((x, y, x+12, y+12), WHITE, 1, INK, 2)
        d.box((x+4, y+4, x+8, y+8), INK, 0, None)
    for x, y in [(31, 16), (19, 31), (29, 30), (37, 32), (45, 30),
                 (45, 47), (49, 39), (32, 45), (40, 37), (48, 51)]:
        d.box((x, y, x+4, y+4), INK, 0, None)


@prop
def lift_box(d):
    person(d, 28, 22)
    draw_box(d, 25, 13, 27)
    limbs(d, [(23, 35), (27, 39), (37, 33)], TAN, 3)
    arrow(d, (57, 47), (57, 28))


def wilted_leaf(d, living):
    d.line([(18, 52), (22, 29), (28, 18), (38, 19)], BROWN, 3)
    d.shape([(37, 18), (48, 20), (55, 25), (54, 38), (43, 32), (36, 25)],
            YELLOW if living else TAN)
    d.line([(22, 40), (29, 37)], BROWN, 2)
    d.line([(14, 55), (31, 55)], BROWN, 2)


@prop
def wilt(d):
    wilted_leaf(d, True)


@prop
def dead_plant(d):
    wilted_leaf(d, False)
    d.shape([(21, 40), (12, 36), (9, 26), (17, 32)], BROWN)
    d.line([(42, 33), (51, 39)], BROWN, 1.8)


@prop
def wind_tree(d):
    limbs(d, [(20, 55), (28, 41), (38, 27)], BROWN, 5)
    d.oval((31, 17, 56, 35), GREEN)
    d.line([(8, 23), (18, 23), (21, 19), (22, 17)], DEEP_BLUE, 2.3)
    d.line([(7, 31), (18, 31), (23, 28)], DEEP_BLUE, 2.3)
    d.line([(11, 39), (18, 39)], DEEP_BLUE, 2.3)


@prop
def gourd(d):
    d.shape([(23, 26), (20, 21), (20, 15), (23, 10), (31, 8), (38, 12),
             (41, 20), (37, 27), (45, 35), (49, 45), (44, 54),
             (35, 58), (25, 56), (17, 51), (15, 42), (18, 35)], ORANGE)
    d.line([(31, 9), (34, 5), (40, 7)], BROWN, 2.3)
    d.arc((19, 34, 43, 55), 106, 245, CREAM, 2.6)


@prop
def reed(d):
    for x, y in [(20, 19), (32, 15), (44, 22)]:
        d.line([(x-4, 55), (x-2, 35), (x, y)], LEAF, 2.4)
        d.line([(x, y+5), (x+3, y-2), (x+7, y-9)], BROWN, 2.1)
        d.line([(x+1, y+2), (x-3, y-6)], TAN, 2.2)
        d.line([(x+4, y-3), (x+9, y-4)], TAN, 2)
        d.line([(x-2, 46), (x-9, 35)], LEAF, 2)
    d.line([(12, 56), (50, 56)], DEEP_BLUE, 2)


@prop
def similar_cats(d):
    for x, fill in [(17, ORANGE), (45, TAN)]:
        d.shape([(x-10, 34), (x-9, 21), (x-4, 26), (x+4, 26),
                 (x+9, 21), (x+10, 34), (x+6, 40), (x, 42), (x-6, 40)], fill)
        d.dot(x-3, 32, 1.05)
        d.dot(x+3, 32, 1.05)
        d.line([(x-2, 37), (x, 35), (x+2, 37)], BROWN, 1.6)


@prop
def rice_panicle(d):
    d.line([(17, 54), (25, 31), (32, 16), (40, 10), (50, 13),
            (55, 23)], LEAF, 2.8)
    stalks = [(30, 22, 37, 34), (34, 17, 43, 30), (41, 13, 49, 26),
              (47, 14, 54, 30)]
    for x, y, tip_x, tip_y in stalks:
        d.line([(x, y), (tip_x-3, tip_y-6), (tip_x, tip_y)], BROWN, 1.7)
        d.oval((tip_x-2.5, tip_y-1, tip_x+3, tip_y+5), YELLOW, BROWN, 1.2)
    d.shape([(20, 47), (14, 32), (8, 27), (11, 40), (17, 49)], GREEN)


@prop
def rub_hands(d):
    limbs(d, [(8, 35), (17, 33), (25, 25), (33, 23), (38, 27)], TAN, 6)
    limbs(d, [(56, 39), (47, 42), (38, 39), (29, 36), (25, 30)], TAN, 6)
    arrow(d, (20, 14), (40, 14))
    arrow(d, (42, 51), (22, 51))


@prop
def cured_pork(d):
    d.line([(17, 9), (50, 9)], BROWN, 2.4)
    d.line([(32, 10), (32, 20)], BROWN, 2.6)
    d.shape([(20, 21), (35, 17), (46, 23), (47, 47), (33, 54),
             (20, 49), (16, 34)], "#bd624a")
    d.line([(22, 23), (23, 37), (25, 47)], CREAM, 4)
    d.line([(39, 22), (43, 40), (41, 49)], PINK, 2.8)


@prop
def thin_paper(d):
    d.shape([(9, 20), (42, 13), (53, 25), (49, 36), (53, 42), (19, 50)], WHITE)
    d.line([(16, 47), (49, 39)], DEEP_BLUE, 1.6)
    d.arc((35, 16, 58, 34), -76, 87, DEEP_BLUE, 2)


@prop
def seal(d):
    d.oval((25, 9, 40, 23), RED)
    d.box((21, 19, 45, 32), RED, 3)
    d.box((12, 40, 53, 54), CREAM, 4)
    d.box((24, 43, 40, 51), WHITE, 1, RED, 2)
    d.line([(29, 43), (29, 50), (33, 48), (37, 49)], RED, 1.4)


@prop
def oil_bottle(d):
    d.box((24, 10, 40, 19), RED, 2)
    d.shape([(24, 18), (40, 18), (46, 28), (46, 53), (18, 53), (18, 28)], YELLOW)
    d.box((21, 32, 43, 46), CREAM, 3, BROWN, 1.3)
    d.shape([(32, 35), (36, 40), (35, 43), (29, 43), (28, 40)], ORANGE)


@prop
def leather_bag(d):
    d.arc((21, 8, 43, 34), 176, 362, BROWN, 3.4)
    d.box((9, 21, 55, 53), BROWN, 6)
    d.box((14, 25, 50, 45), TAN, 4)
    d.box((26, 38, 37, 49), YELLOW, 2)


@prop
def flat_box(d):
    d.shape([(7, 41), (19, 33), (32, 37), (45, 34), (57, 41), (53, 50),
             (14, 51)], TAN)
    d.line([(13, 44), (28, 43), (40, 46), (51, 44)], BROWN, 2.1)
    for x in (22, 42):
        arrow(d, (x, 12), (x, 31))


@prop
def carry_baskets(d):
    person(d, 32, 23)
    d.line([(7, 19), (57, 22)], BROWN, 3.6)
    for x, y in [(15, 41), (49, 43)]:
        d.line([(x, 21), (x-8, y), (x+8, y), (x, 21)], BROWN, 1.7)
        d.shape([(x-8, y), (x+8, y), (x+6, y+9), (x-6, y+9)], TAN)


@prop
def roots(d):
    d.shape([(7, 31), (57, 31), (57, 55), (7, 55)], TAN)
    d.line([(32, 25), (32, 45), (28, 52)], BROWN, 2.6)
    d.line([(31, 37), (23, 42), (19, 47)], BROWN, 2)
    d.line([(32, 42), (43, 45), (48, 51)], BROWN, 2)
    d.line([(32, 31), (32, 17)], LEAF, 2.8)
    d.shape([(32, 22), (21, 20), (17, 12), (28, 13)], GREEN)
    d.shape([(32, 19), (38, 10), (49, 9), (43, 17)], GREEN)


@prop
def splash(d):
    d.shape([(12, 15), (28, 10), (35, 21), (28, 31), (19, 34)], BLUE)
    d.oval((24, 15, 37, 28), PALE_BLUE)
    d.shape([(32, 32), (43, 36), (49, 27), (51, 40), (59, 46),
             (49, 48), (39, 55), (39, 47), (26, 47), (32, 41)], BLUE, DEEP_BLUE)
    d.dot(57, 35, 2.1, DEEP_BLUE)
    d.dot(43, 26, 2.1, DEEP_BLUE)


@prop
def drip(d):
    limbs(d, [(11, 14), (37, 14), (44, 21), (44, 27)], STONE, 7)
    d.line([(22, 9), (32, 9)], DEEP_BLUE, 3)
    d.shape([(44, 31), (37, 42), (38, 47), (44, 51), (50, 47),
             (51, 42)], BLUE, DEEP_BLUE)
    d.line([(40, 44), (42, 47)], WHITE, 1.8)


@prop
def week(d):
    d.box((8, 12, 56, 54), CREAM, 4)
    d.box((9, 13, 55, 23), BLUE, 3)
    d.line([(19, 9), (19, 17)], INK, 2.8)
    d.line([(45, 9), (45, 17)], INK, 2.8)
    for i in range(7):
        x = 15 + i % 4 * 9
        y = 30 + i // 4 * 11
        fill = PINK if i >= 5 else GREEN
        d.box((x, y, x+6, y+6), fill, 1, INK, 1)


@prop
def knocking(d):
    d.box((25, 9, 54, 55), TAN, 3)
    d.line([(31, 15), (31, 50)], BROWN, 2)
    d.dot(47, 34, 2)
    d.box((6, 39, 13, 48), BLUE, 2)
    d.box((12, 34, 23, 43), TAN, 3)
    for x, y in [(18, 14), (18, 21), (13, 23)]:
        d.line([(x, y), (x+4, y+2)], ORANGE, 2)


@prop
def bead_string(d):
    d.line([(9, 48), (23, 40), (39, 28), (55, 12)], BROWN, 2.4)
    for (x, y), color in zip([(19, 42), (28, 37), (37, 31), (45, 24), (50, 17)],
                             [YELLOW, RED, LILAC, BLUE, GREEN]):
        d.oval((x-5, y-5, x+5, y+5), color, INK, 1.8)


@prop
def three_ball_box(d):
    d.box((8, 18, 56, 49), TAN, 4)
    d.box((12, 22, 52, 45), CREAM, 3, BROWN)
    for x, color in [(20, RED), (32, GREEN), (44, BLUE)]:
        d.oval((x-5, 28, x+5, 38), color, INK, 1.5)


@prop
def name_liu(d):
    d.box((9, 11, 55, 54), WHITE, 6, DEEP_BLUE)
    strokes = [[(24, 19), (27, 23)], [(15, 27), (37, 27)],
               [(29, 29), (25, 38), (17, 45)], [(19, 33), (29, 41), (34, 46)],
               [(40, 27), (40, 41)], [(48, 20), (48, 46), (45, 48), (42, 45)]]
    for stroke in strokes:
        d.line(stroke, INK, 2.4)


@prop
def orchid(d):
    d.line([(20, 54), (35, 34), (40, 18)], LEAF, 3)
    d.shape([(20, 54), (13, 40), (15, 23), (23, 40)], GREEN)
    d.shape([(20, 54), (32, 45), (49, 44), (39, 49)], GREEN)
    for x, y in [(39, 19), (32, 29)]:
        d.oval((x-10, y-7, x+1, y+5), LILAC)
        d.oval((x-1, y-7, x+10, y+5), LILAC)
        d.oval((x-4, y+2, x+4, y+10), PINK)
        d.dot(x, y+1, 2.1, YELLOW)


@prop
def similar_shapes(d):
    for x, y, size, color in [(19, 34, 11, BLUE), (44, 30, 16, GREEN)]:
        d.shape([(x-size, y), (x, y-size), (x+size, y), (x+size, y+size),
                 (x-size, y+size)], color)
        d.box((x-3, y+3, x+3, y+size), WHITE, 1, DEEP_BLUE, 1.4)


@prop
def steps(d):
    d.shape([(8, 53), (8, 43), (22, 43), (22, 32), (36, 32),
             (36, 21), (50, 21), (50, 10), (58, 10), (58, 53)], BLUE)
    d.line([(23, 45), (23, 52)], DEEP_BLUE, 2)
    d.line([(37, 34), (37, 52)], DEEP_BLUE, 2)
    d.line([(51, 23), (51, 52)], DEEP_BLUE, 2)


@prop
def peaks(d):
    d.shape([(7, 54), (20, 22), (28, 32), (37, 10), (49, 35), (57, 54)], BLUE)
    d.shape([(28, 31), (37, 10), (46, 30), (40, 29), (37, 33), (34, 27)], WHITE)
    d.shape([(15, 34), (20, 22), (25, 31), (21, 30), (19, 34)], WHITE)


@prop
def burst_balloon(d):
    d.shape([(13, 31), (20, 29), (25, 35), (30, 29), (35, 39), (31, 44),
             (28, 46), (30, 51), (23, 51), (25, 46), (18, 43)], RED)
    d.shape([(32, 10), (45, 13), (47, 20), (40, 23), (39, 30), (32, 24),
             (27, 20)], RED)
    d.line([(27, 51), (34, 54), (33, 59)], BROWN, 2)
    for x, y, a, b in [(11, 17, 15, 22), (24, 7, 26, 13),
                       (51, 15, 56, 11), (52, 30, 59, 33), (46, 40, 50, 47)]:
        d.line([(x, y), (a, b)], ORANGE, 2.3)


@prop
def curtain(d):
    d.box((8, 12, 56, 49), CREAM, 3)
    d.shape([(9, 13), (29, 13), (26, 26), (21, 35), (18, 49), (9, 49)], RED)
    d.shape([(35, 13), (55, 13), (55, 49), (46, 49), (44, 36), (39, 26)], RED)
    d.line([(13, 32), (22, 34)], YELLOW, 2.9)
    d.line([(42, 34), (51, 32)], YELLOW, 2.9)
    d.line([(6, 53), (58, 53)], BROWN, 2.5)


@prop
def cliff(d):
    d.shape([(7, 54), (12, 13), (43, 13), (40, 27), (42, 35), (39, 53)], STONE)
    d.shape([(12, 13), (18, 9), (41, 9), (45, 14), (12, 17)], GREEN)
    d.line([(29, 23), (25, 39), (28, 46)], "#737c7a", 2)
    arrow(d, (53, 21), (53, 49), RED)


@prop
def path(d):
    d.shape([(9, 55), (23, 43), (36, 39), (40, 33), (32, 29), (26, 24),
             (30, 17), (44, 9), (50, 13), (39, 21), (41, 26), (49, 33),
             (45, 43), (28, 52), (24, 56)], TAN, BROWN, 2.1)
    for x, y in [(15, 28), (50, 22)]:
        d.line([(x, y), (x, y+9)], BROWN, 2.3)
        d.oval((x-6, y-10, x+6, y+2), GREEN)


@prop
def rowboat(d):
    d.shape([(9, 35), (24, 27), (45, 27), (56, 34), (46, 46), (22, 46)],
            TAN)
    d.line([(15, 35), (49, 35)], BROWN, 2.3)
    limbs(d, [(33, 39), (51, 17)], BROWN, 3.1)
    d.box((49, 10, 55, 21), RED, 2)
    d.line([(7, 52), (17, 50), (28, 52), (40, 50), (57, 51)], DEEP_BLUE, 2)


@prop
def thatched_house(d):
    d.box((13, 29, 51, 55), CREAM, 3)
    d.shape([(7, 32), (16, 21), (29, 11), (35, 11),
             (48, 21), (57, 32)], TAN)
    d.line([(14, 29), (22, 23)], BROWN, 1.8)
    d.line([(45, 27), (40, 21)], BROWN, 1.8)
    d.box((23, 38, 33, 55), BROWN, 2)
    d.box((38, 36, 46, 43), BLUE, 1)
