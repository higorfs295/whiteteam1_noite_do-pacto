"""
feras_jardim.py — os convidados que ninguém convidou, em Roxo como o Vinho, e as armas de Amaro.

Mesmo contrato de feras_futuras.py: fn(q, v), com q = quadro (0 ou 1) e v = id da
variante, ou "". As duas armas são figuras soltas, sem quadro nem variante.
"""
import math
from feras_futuras import _camada, _sobe, _curva, _flor, pretendente as _pretendente
from pixel import Sprite, tom

OURO, VINHO, PARRA = "#d8b45a", "#6a1f3a", "#4a7a42"


def pretendente(q, v):
    """O Trigésimo Primeiro é a mesma estátua, mais velha: musgo, rachadura dourada e pó escorrendo do olho."""
    im = _pretendente(q, "")
    if not v:
        return im
    im = im.copy()
    w, h = im.size
    px = im.load()
    for x in range(w):
        for y in range(h):
            r, g, b, a = px[x, y]
            if a and (x * 7 + y * 13) % 11 == 0 and y > h * .35 and r > 90:
                px[x, y] = (96, 128, 84, 255)
            elif a and r > 60 and abs(x - w * .5 - math.sin(y * .5) * 3) < 1:
                px[x, y] = (232, 190, 80, 255)
    return im


def retrato(q, v):
    s = _camada(76, 96)
    m = _camada(76, 96)
    m.ret(4, 6, 60, 92, "#c89a3a").ret(10, 12, 54, 86, "#4a2a34")
    for x, y in ((4, 6), (52, 6), (4, 84), (52, 84)):
        m.el(x - 1, y - 1, x + 9, y + 9, "#e0b850")
    for i in range(5):
        m.lin([(14 + i * 9, 14), (12 + i * 9, 84)], "#5a3440")
    _sobe(s, m)
    t = _camada(76, 96)
    t.pol([(14, 86), (18, 62), (34, 54), (54, 58), (66, 74), (64, 86)], "#3a2a5a").pol([(30, 60), (46, 60), (42, 70), (34, 70)], "#d8b8a0")
    t.lin([(60, 70), (72, 60 - q)], "#3a2a5a", 8, True).el(68, 55 - q, 75, 63 - q, "#d8b8a0").lin([(71, 56 - q), (75, 48 - q)], "#d8b8a0", 2)
    t.el(28, 26, 58, 60, "#e0c0a8").el(24, 14, 60, 36, "#c8c4cc").el(32, 6, 52, 22, "#d8d4dc").lin([(42, 14), (58, 8)], OURO, 2)
    t.lin([(35, 38), (42, 40)], "#4a3a3a", 2).lin([(48, 40), (55, 37)], "#4a3a3a", 2).el(37, 41, 42, 46, "#ffffff", False).el(48, 41, 53, 46, "#ffffff", False).px("#101018", (40, 43), (40, 44), (51, 43), (51, 44))
    t.lin(_curva([(39, 39), (44, 43), (39, 48), (34, 43), (39, 39)], 6), OURO).lin([(44, 43), (47, 43)], OURO).lin([(34, 44), (30, 58)], OURO).pol([(45, 44), (49, 51), (43, 51)], "#c8a088").lin([(40, 55), (46, 53), (52, 55)], "#8a2a3a", 2).lin([(41, 52), (51, 52)], "#a89a98")
    t.px("#f4f0e8", *[(33 + i * 3, 62 + (i * i - 7 * i) // -5) for i in range(8)])
    _sobe(s, t)
    return s.img


def javali(q, v):
    s = Sprite(108, 74)
    a = "#a8582a"
    s.el(6, 58, 102, 72, "#c8d0d8").el(14, 60, 94, 69, "#e8eef0", False)
    for x in (30, 42, 68, 78):
        s.lin([(x, 50), (x + (q if x in (30, 68) else 0), 62)], tom(a, -.15), 7, True)
    s.el(14, 16, 82, 56, a).el(20, 18, 70, 36, tom(a, .14), False)
    for i in range(5):
        s.lin([(26 + i * 11, 20), (22 + i * 11, 48)], tom(a, -.4)).lin([(22 + i * 11, 30 + i % 2 * 6), (34 + i * 11, 26 + i % 2 * 6)], tom(a, -.4))
    s.pol([(66, 18), (84, 16), (104, 34), (104, 44), (84, 50), (70, 46)], a).pol([(68, 18), (64, 6), (78, 16)], tom(a, -.1)).pol([(78, 16), (80, 4), (88, 18)], tom(a, -.1))
    s.el(94, 32, 106, 46, tom(a, .2)).px("#3a1a10", (100, 36), (104, 36)).el(88, 40, 100, 52, "#d82a2a").lin([(94, 40), (96, 35)], "#3a5a2a", 2).luz("#ffffff", (91, 43))
    s.pol([(84, 44), (80, 36), (87, 40)], "#f4ecd8").luz("#ffd84a", (84, 25), (85, 25), (84, 26)).lin([(80, 21), (87, 24)], "#3a1a10", 2)
    for x, y in ((12, 60), (20, 63), (88, 62), (96, 60), (56, 64)):
        s.el(x - 3, y - 2, x + 3, y + 2, PARRA)
    s.lin(_curva([(40, 12), (36, 6), (42, 2)], 6), "#e0d8d4", 1).lin(_curva([(54, 11), (50, 5), (56, 0)], 6), "#e0d8d4", 1).lin(_curva([(14, 32), (6, 28), (10, 20 + q)], 6), a, 3, True)
    return s.fim()


def colar(q, v):
    s = Sprite(80, 76)
    c = _curva([(40, 8), (16, 14), (10, 36), (28, 50), (52, 48), (62, 32), (48, 22), (30, 30), (36, 62), (62, 66), (72, 56 - q)], 8)
    for i in range(0, len(c) - 3, 4):
        x, y = c[i]
        xa, ya = c[min(i + 2, len(c) - 1)]
        a = math.atan2(ya - y, xa - x) + math.pi / 2
        for d in (-1, 1):
            s.lin([(x, y), (x + math.cos(a) * 7 * d, y + math.sin(a) * 7 * d + (q if i % 8 else 0))], OURO)
    for i in range(0, len(c) - 3, 4):
        x, y = c[i]
        r = 4 if i % 8 else 5
        s.el(x - r, y - r, x + r, y + r, "#f0e8ea").luz("#ffffff", (round(x) - 2, round(y) - 2))
    s.el(64, 46 - q, 78, 60 - q, OURO).el(68, 50 - q, 74, 56 - q, "#c0182a").luz("#ffd0d0", (70, 51 - q)).lin([(76, 58 - q), (79, 63 - q)], OURO, 2).lin([(70, 60 - q), (69, 65 - q)], OURO, 2)
    return s.fim()


def cortina(q, v):
    s = Sprite(84, 104)
    c = "#7a1a30"
    s.ret(2, 4, 82, 9, OURO).el(0, 2, 8, 11, OURO).el(76, 2, 83, 11, OURO)
    for i in range(6):
        x = 6 + i * 12
        s.pol([(x, 8), (x + 13, 8), (x + 14 + (i % 2) * q, 98), (x - 1, 100 - i % 2 * 3)], tom(c, (.08, -.12, 0, -.18, .05, -.1)[i]))
    s.pol([(34, 44), (50, 44), (54, 74), (48, 96), (36, 96), (30, 74)], "#12040a", False)
    for x in (33, 38, 43, 48):
        s.pol([(x, 44), (x + 4, 44), (x + 2, 51)], "#f0dca0", False)
    s.luz("#ffe08a", (38, 62), (39, 62), (46, 62), (47, 62)).luz("#c8a0a8", (40, 80), (45, 84))
    for x, d in ((14, 0), (70, 1)):
        s.lin(_curva([(x, 34), (x + 6 - d * 12, 40), (x + 8 - d * 16, 34)], 6), OURO, 3, True).lin([(x, 34), (x, 50 + q)], OURO, 2).pol([(x - 4, 50 + q), (x + 4, 50 + q), (x + 5, 62 + q), (x - 5, 62 + q)], OURO)
    s.lin([(24, 96), (31, 90), (36, 97)], "#d8b8a0", 3, True)
    s.pol([(52, 100), (60, 98), (64, 102), (52, 103)], "#1a1418")
    return s.fim()


def luvas(q, v):
    s = Sprite(96, 60)
    def luva(x, y, c, d=1, pe=True):
        s.ret(x - 6, y - 16, x + 6, y - 9, tom(c, .2)).el(x - 7, y - 11, x + 7, y + 2, c)
        for i, k in enumerate((-6, -2, 2, 6)):
            s.lin([(x + k, y - 1), (x + k + d * (1 if i % 2 == q else -1), y + 9)], c, 3, True)
        s.lin([(x + d * 6, y - 6), (x + d * 12, y - 2)], c, 3, True)
        for k in (-3, 0, 3):
            s.lin([(x + k, y - 7), (x + k, y - 3)], tom(c, -.3))
        s.px(OURO, (x, y - 13), (x + 1, y - 13))
    for x, y, c, d in ((14, 28, "#8a8a9a", 1), (80, 26, "#4a3a5a", -1), (46, 22, "#c8b48a", 1), (28, 44, "#f0ece4", 1), (64, 46, "#a82a3a", -1), (46, 48, "#2a2a34", 1), (84, 48, "#e8c8d0", -1), (10, 48, "#5a7a5a", 1)):
        luva(x, y, c, d)
    return s.fim()


def traca(q, v):
    m = v == "traca_arquivista"
    s = Sprite(104, 80) if m else Sprite(74, 58)
    k = 1.42 if m else 1
    c = "#a8a094" if not m else "#8a7a92"
    P = lambda *pts: [(37 * k + x * k, 30 * k + y * k) for x, y in pts]
    for d in (-1, 1):
        s.pol(P((d * 3, -6), (d * 20, -24 - q * 2), (d * 34, -20 - q * 2), (d * 32, 2), (d * 16, 8)), c).pol(P((d * 3, 2), (d * 24, 6), (d * 26, 20 + q), (d * 12, 22 + q), (d * 3, 12)), tom(c, -.14))
        x, y = P((d * 22, -10))[0]
        r = 6 * k
        s.el(x - r, y - r, x + r, y + r, "#3a3030", False).el(x - r + 2, y - r + 2, x + r - 2, y + r - 2, "#e8e0cc", False).px("#1a1418", (round(x), round(y)), (round(x) + 1, round(y)))
        for i in range(4):
            a = P((d * (12 + i * 5), 12 + i % 2 * 3))[0]
            s.px("#5a5048", (round(a[0]), round(a[1])), (round(a[0]) + 1, round(a[1])))
    x, y = P((0, 0))[0]
    s.lin([(x - 14 * k, y - 10 * k), (x + 14 * k, y - 10 * k)], "#3a3030")
    s.el(x - 5 * k, y - 14 * k, x + 5 * k, y + 18 * k, tom(c, .1)).el(x - 6 * k, y - 20 * k, x + 6 * k, y - 8 * k, tom(c, .2)).px("#1a1418", (round(x - 3), round(y - 14 * k)), (round(x + 3), round(y - 14 * k)))
    for d in (-1, 1):
        s.lin([(x + d * 2, y - 19 * k), (x + d * 8 * k, y - 27 * k)], "#5a5048")
    s.pol([(x - 5, y + 12 * k), (x + 9, y + 10 * k), (x + 11, y + 24 * k), (x - 3, y + 26 * k)], "#f4ecd8").lin([(x - 2, y + 15 * k), (x + 7, y + 14 * k)], "#6a5a4a").lin([(x - 1, y + 18 * k), (x + 8, y + 17 * k)], "#6a5a4a").el(x + 4, y + 20 * k, x + 14, y + 29 * k, c, False)
    if m:
        s.pol([(x - 9, y - 27), (x - 9, y - 38), (x - 4, y - 31), (x, y - 40), (x + 4, y - 31), (x + 9, y - 38), (x + 9, y - 27)], OURO)
    return s.fim()


def cisne(q, v):
    s = Sprite(104, 92)
    b = "#f0f0f4"
    s.el(2, 74, 100, 90, "#6a9ab8", False).el(10, 78, 92, 88, "#8abcd8", False)
    s.pol([(14, 60), (2, 48 + q), (10, 72)], b).el(12, 46, 82, 86, b)
    for i in range(7):
        s.pol([(26 + i * 6, 74), (8 + i * 5, 46 - i * 4 - q * 2), (20 + i * 6, 42 - i * 4 - q * 2), (44 + i * 5, 70)], tom("#dcdce6", .06 * (i % 3)))
    c = _curva([(72, 66), (88, 54), (84, 34), (72, 24), (74, 12), (84, 10)], 12)
    for x, y in c:
        s.el(x - 5, y - 5, x + 5, y + 5, b, False)
    for x, y in c[::1]:
        s.el(x - 5, y - 5, x, y + 3, "#ffffff", False)
    s.el(74, 3, 92, 19, b).pol([(89, 8), (103, 12), (90, 17)], "#e8762a").pol([(84, 8), (92, 8), (91, 13), (86, 13)], "#1a1418", False).luz("#ffffff", (87, 10)).lin([(82, 6), (90, 8)], "#1a1418", 1)
    s.pol([(74, 5), (73, -1 + 1), (78, 3), (81, 0), (84, 3), (89, 0), (89, 5)], OURO).px("#c0182a", (81, 3)).ret(68, 60, 84, 63, "#3a4a8a").el(73, 61, 79, 68, OURO)
    return s.fim()


def ponteira(q, v):
    s = Sprite(122, 118)
    r, p = "#6a4a34", "#7a8a6a"
    for a, b, y in ((40, 6, 112), (48, 26, 116), (58, 48, 117), (66, 72, 117), (76, 98, 116), (82, 116, 112)):
        s.lin(_curva([(a, 82), ((a + b) / 2, 96), (b, y)], 8), r, 8, True)
    s.pol([(30, 50), (90, 50), (96, 94), (26, 94)], "#5a3a5a").pol([(40, 58), (80, 58), (86, 98), (36, 98)], "#d8ccb0").ret(46, 66, 74, 74, "#8a3a4a").px("#f4ecd8", *[(49 + i * 3, 70) for i in range(9)])
    s.lin([(34, 56), (14, 70), (12, 88 + q)], p, 11, True).el(4, 84 + q, 22, 100 + q, p).lin([(88, 56), (108, 60), (108, 42 - q)], p, 11, True).el(99, 30 - q, 117, 46 - q, p)
    s.el(98, 22 - q, 118, 36 - q, "#8a94a0").ret(103, 26 - q, 113, 28 - q, "#1a1418", False).luz("#ffe08a", (108, 18 - q), (109, 18 - q), (108, 17 - q), (109, 17 - q))
    s.el(34, 10, 86, 56, p).pol([(34, 30), (26, 24), (36, 40)], p).pol([(86, 30), (94, 24), (84, 40)], p).el(52, 28, 68, 46, tom(p, .16)).px("#3a4a34", (56, 42), (64, 42))
    s.pol([(32, 28), (34, 10), (48, 2), (72, 2), (86, 12), (88, 28), (76, 18), (60, 22), (44, 18)], "#a83a4a").px("#f0d8d8", *[(38 + i * 7, 14 - (i % 3) * 3) for i in range(7)]).pol([(84, 24), (94, 30), (90, 36)], "#a83a4a")
    s.el(42, 28, 50, 34, "#f4f0d8", False).el(70, 28, 78, 34, "#f4f0d8", False).px("#1a1418", (46, 31), (47, 31), (73, 31), (74, 31)).lin([(40, 26), (51, 28)], "#3a4a34", 2).lin([(69, 28), (80, 26)], "#3a4a34", 2)
    s.lin([(48, 50), (60, 53), (72, 50)], "#3a2a2a", 2).pol([(51, 50), (55, 51), (53, 44)], "#f0e8d0", False).pol([(65, 51), (69, 50), (67, 44)], "#f0e8d0", False)
    for x, y in ((14, 104), (100, 108), (44, 110)):
        _flor(s, x, y, "#f4a0d4")
    return s.fim()


def bolor(q, v):
    s = Sprite(110, 78)
    f = "#a8b0a8"
    s.pol([(4, 44), (106, 44), (110, 76), (0, 76)], "#e0dccc").lin([(4, 48), (106, 48)], "#c0bca8")
    for x, y, r in ((22, 30, 13), (55, 24, 15), (88, 30, 13)):
        s.pol([(x - r, 46), (x - r + 3, y + 6), (x + r - 3, y + 6), (x + r, 46)], ("#5a3a4a", "#3a4a5a", "#5a4a3a")[(x // 30) % 3])
        s.el(x - r * .75, y - r, x + r * .75, y + r * .5, "#c8b8a4")
        for i in range(12):
            a = i * .53
            px, py = x + math.cos(a) * r * .7, y - r * .4 + math.sin(a) * r * .7
            s.el(px - 3, py - 3, px + 3, py + 3, tom(f, .1 * (i % 3)))
        s.px("#2a2020", (x - 4, y - 3), (x + 4, y - 3)).lin(_curva([(x - 4, y + 2), (x, y + 4), (x + 4, y + 2)], 4), "#8a3a3a", 1)
    for x in (16, 40, 70, 96):
        s.el(x - 8, 50, x + 8, 56, "#f4f4f0").el(x - 4, 48, x + 4, 54, f)
        for i in range(5):
            s.lin([(x - 4 + i * 2, 50), (x - 6 + i * 3, 42 - (i + q) % 3)], tom(f, .3)).px("#e8f0c8", (x - 6 + i * 3, 41 - (i + q) % 3))
    s.ret(50, 34, 57, 52, "#4a2a4a").ret(52, 28, 55, 35, "#4a2a4a").ret(51, 40, 56, 46, "#e8dcc0", False).luz("#ffe08a", (104, 26), (104, 27), (103, 28), (7, 26), (7, 27), (6, 28)).lin([(104, 30), (104, 46)], "#e8e0d0", 2).lin([(7, 30), (7, 46)], "#e8e0d0", 2)
    return s.fim()


def garcom(q, v):
    s = Sprite(52, 86)
    n = "#1c1826"
    s.lin([(20, 54), (18, 78)], n, 5).lin([(30, 54), (33, 78 - q)], n, 5).pol([(14, 78), (24, 78), (24, 82), (11, 82)], n, False).pol([(29, 78 - q), (38, 78 - q), (42, 82 - q), (29, 82 - q)], n, False)
    s.pol([(12, 28), (38, 28), (38, 56), (44, 70), (30, 58), (20, 58), (6, 70), (12, 56)], n, False).el(15, 6, 35, 28, n, False).pol([(18, 30), (32, 30), (25, 50)], "#4a4460", False).pol([(20, 30), (25, 33), (30, 30), (30, 35), (25, 33), (20, 35)], "#a82a3a", False)
    s.lin([(14, 32), (6, 44), (14, 52)], n, 5).lin([(37, 32), (44, 26), (44, 18 - q)], n, 5).el(30, 13 - q, 51, 18 - q, "#d8dce4").el(34, 5 - q, 47, 16 - q, "#e8ecf0").el(39, 2 - q, 42, 5 - q, "#d8dce4").pol([(10, 46), (18, 46), (17, 62), (12, 62)], "#e8e4dc")
    s.luz("#c8b8ff", (21, 16), (22, 16), (28, 16), (29, 16))
    return s.fim()


def raposa(q, v):
    s = Sprite(86, 90)
    r = "#c8602a"
    for i in range(4):                                                   # está na quarta cauda
        a = math.radians(150 + i * 26)
        c = _curva([(34, 62), (34 + math.cos(a) * 18, 62 - abs(math.sin(a)) * 14 - i * 5), (34 + math.cos(a) * 32, 50 - i * 12 + q)], 8)
        for k, (x, y) in enumerate(c):
            w = 3 + 5 * math.sin(min(1, k / len(c) * 1.1) * math.pi * .8)
            s.el(x - w, y - w, x + w, y + w, r if k < len(c) * .72 else "#f4ece0", k % 3 == 0)
    s.lin([(42, 66), (40, 84)], "#2a2a38", 6, True).lin([(54, 66), (56, 84)], "#2a2a38", 6, True).ret(36, 83, 44, 87, "#1a1418").ret(53, 83, 62, 87, "#1a1418")
    s.pol([(36, 38), (62, 38), (64, 68), (56, 76), (50, 62), (44, 76), (34, 68)], "#2e3a5a").pol([(43, 38), (56, 38), (50, 54)], "#f4f0e8", False).pol([(47, 42), (53, 42), (50, 52)], "#8a2a4a", False).px(OURO, (50, 57), (50, 61))
    s.lin([(38, 42), (30, 54), (36, 64)], "#2e3a5a", 6, True).lin([(61, 42), (72, 50), (74, 40 - q)], "#2e3a5a", 6, True).el(70, 34 - q, 78, 42 - q, "#2a1a14").pol([(72, 18 - q), (84, 20 - q), (82, 36 - q), (71, 33 - q)], "#f4ecd8").lin([(74, 23 - q), (81, 24 - q)], "#5a4a3a").lin([(74, 27 - q), (80, 28 - q)], "#5a4a3a").el(77, 29 - q, 81, 33 - q, "#c0182a", False)
    s.pol([(36, 18), (38, 2), (48, 12)], r).pol([(54, 12), (62, 0), (64, 18)], r).pol([(39, 13), (40, 6), (45, 12)], "#2a1a14", False).pol([(57, 11), (61, 5), (62, 13)], "#2a1a14", False)
    s.pol([(34, 18), (50, 10), (66, 18), (62, 32), (52, 42), (47, 42), (38, 32)], r).pol([(34, 22), (44, 28), (49, 42), (38, 34)], "#f4ece0", False).pol([(66, 22), (56, 28), (51, 42), (62, 34)], "#f4ece0", False).el(47, 37, 53, 42, "#1a1418")
    s.lin([(40, 24), (45, 26)], "#1a1418", 2).lin([(55, 26), (60, 24)], "#1a1418", 2).luz("#ffe08a", (43, 25), (57, 25)).lin(_curva([(53, 21), (62, 20), (62, 29), (54, 30), (53, 21)], 4), OURO).lin([(62, 28), (66, 44)], OURO)
    return s.fim()


def sosia(q, v):
    """Saiu do espelho: metade gente, metade caco. A figura é a de qualquer um."""
    s = Sprite(66, 92)
    s.pol([(8, 10), (34, 2), (60, 12), (62, 78), (34, 90), (6, 80)], "#5a4a6a").pol([(12, 13), (34, 6), (56, 15), (58, 75), (34, 86), (10, 76)], "#a8c8d8", False)
    s.pol([(12, 13), (30, 7), (14, 40)], "#c8e4ee", False).pol([(56, 44), (58, 75), (40, 83)], "#88a8bc", False)
    p, r = "#c89a80", "#7a2a4a"
    s.pol([(22, 44), (44, 44), (50, 84), (18, 84)], r).lin([(33, 46), (33, 82)], tom(r, -.4)).lin([(43, 48), (56, 56), (64, 50 - q)], r, 6, True).el(59, 44 - q, 65, 52 - q, p).el(22, 16, 44, 44, p).pol([(20, 30), (21, 16), (30, 10), (42, 12), (47, 26), (38, 20), (26, 22)], "#3a2028")
    s.pol([(33, 12), (46, 14), (44, 32), (38, 46), (50, 84), (34, 86)], "#d8ecf4", False, 110)
    for a, b in (((33, 10), (38, 28)), ((38, 28), (31, 44)), ((38, 28), (52, 34)), ((31, 44), (42, 62)), ((42, 62), (36, 86)), ((31, 44), (14, 52))):
        s.lin([a, b], "#ffffff")
    s.px("#1a1418", (28, 30), (29, 30)).luz("#ffffff", (39, 30), (40, 30)).lin([(28, 38), (34, 40), (41, 36)], "#8a2a3a", 1)
    for x, y in ((60, 6), (4, 60), (62, 84)):
        s.pol([(x, y), (x + 4, y + 3), (x + 1, y + 7)], "#c8e4ee")
    return s.fim()


def vespas(q, v):
    s = Sprite(86, 64)
    for i, (x, y, k) in enumerate(((20, 18, 1), (56, 12, 1), (40, 34, 1.5), (14, 46, .9), (70, 42, 1.1), (54, 54, .8))):
        d = 1 if i % 2 else -1
        y += q * d
        s.el(x - 9 * k, y - 11 * k, x - 1 * k, y - 1 * k, "#e8dcec", True, 200).el(x + 0 * k, y - 12 * k, x + 8 * k, y - 2 * k, "#e8dcec", True, 200)
        s.el(x - 7 * k, y - 4 * k, x + 7 * k, y + 5 * k, "#a84a8a")
        for t in (-3, 1, 5):
            s.lin([(x + t * k, y - 3 * k), (x + t * k, y + 4 * k)], "#2a1024", max(1, round(k)))
        s.el(x + d * 6 * k - 4 * k, y - 4 * k, x + d * 6 * k + 4 * k, y + 4 * k, "#e0a83a").px("#1a1418", (round(x + d * 8 * k), round(y - 1))).lin([(x - d * 7 * k, y + 1), (x - d * 12 * k, y + 4 * k)], "#2a1024", 1)
    s.luz("#f0a0ff", (30, 8), (31, 9), (66, 26), (67, 25), (8, 32), (76, 58), (30, 58))
    return s.fim()


def saturnal(q, v):
    """O baile que ninguém encerrou: uma roda de gente, um riso só, uma orquestra em cima."""
    s = Sprite(150, 118)
    s.el(4, 78, 146, 116, "#5a2a5a").el(14, 82, 136, 112, "#8a4a7a", False)
    cs = ("#c84a5a", "#4a7aa8", "#d8a83a", "#5a8a5a", "#8a5ab0", "#d87a3a", "#e8dcd0", "#3a4a6a")
    fig = []
    for i in range(14):
        a = i * math.pi / 7 + q * .12
        fig.append((75 + math.cos(a) * 60, 90 + math.sin(a) * 16, i))
    for x, y, i in sorted(fig, key=lambda f: f[1]):
        c, p = cs[i % 8], ("#d8b098", "#8a5a40", "#b88868", "#c0a0c8", "#7aa8c8")[i % 5]
        h = 20 + (i * 5) % 7
        s.pol([(x - 4, y - h + 4), (x + 4, y - h + 4), (x + (9 if i % 2 else 5), y + 3), (x - (9 if i % 2 else 5), y + 3)], c).el(x - 4, y - h - 5, x + 4, y - h + 4, p).lin([(x - 4, y - h + 7), (x - 11, y - h + 2 + i % 3)], p, 2).lin([(x + 4, y - h + 7), (x + 11, y - h + 3 - i % 3)], p, 2)
        s.lin([(x - 2, y - h), (x, y - h + 2), (x + 2, y - h)], "#4a1020").pol([(x - 5, y - h - 3), (x, y - h - 10 - i % 4), (x + 5, y - h - 3)], cs[(i + 3) % 8])
    s.pol([(30, 34), (44, 10), (75, 2), (106, 10), (120, 34), (104, 46), (75, 50), (46, 46)], "#3a1a44").pol([(42, 32), (75, 40), (108, 32), (98, 44), (75, 48), (52, 44)], "#f4e4c8", False)
    for x in range(48, 104, 6):
        s.lin([(x, 34), (x, 46)], "#8a6a7a")
    s.el(48, 14, 64, 28, "#f4e4c8", False).el(86, 14, 102, 28, "#f4e4c8", False).pol([(48, 21), (64, 21), (62, 28), (50, 28)], "#3a1a44", False).pol([(86, 21), (102, 21), (100, 28), (88, 28)], "#3a1a44", False)
    for i in range(9):
        a = math.pi + i * math.pi / 8
        s.luz(("#ffe08a", "#ff8ac0", "#8ae0ff")[i % 3], (round(75 + math.cos(a) * 66), round(58 + math.sin(a) * 52)), (round(75 + math.cos(a) * 66) + 1, round(58 + math.sin(a) * 52)))
    s.lin(_curva([(9, 58), (24, 24), (75, 6)], 8), "#8a6a9a").lin(_curva([(75, 6), (126, 24), (141, 58)], 8), "#8a6a9a")
    return s.fim()


# ------------------------------------------------------------ as armas do imperador
def _uva(s, x, y, r=5, c="#8a3a8e"):
    s.el(x - r, y - r, x + r, y + r, c).luz("#f0c0ff", (round(x - r * .4), round(y - r * .4)))


def bencao_de_baco():
    """O punhal: lâmina de vidro cheia de vinho, cabo de parreira viva. Pingos que não caem."""
    s = Sprite(74, 176)
    # lâmina em folha, com o vinho por dentro
    s.pol([(37, 172), (25, 140), (21, 108), (27, 82), (47, 82), (53, 108), (49, 140)], "#c8a8d8")
    s.pol([(37, 162), (29, 136), (26, 110), (31, 88), (43, 88), (48, 110), (45, 136)], "#7a1a4a", False).pol([(37, 158), (32, 134), (30, 112), (34, 92), (37, 92)], "#a82a62", False)
    s.lin([(37, 84), (37, 164)], "#e8c8e8").luz("#ffffff", (28, 100), (28, 101), (27, 102), (27, 103), (27, 104), (45, 128), (45, 129)).luz("#ff9ac8", (33, 120), (40, 104), (38, 140), (34, 148))
    for x, y in ((26, 120), (48, 118), (30, 146), (44, 148)):
        s.pol([(x, y - 3), (x + (4 if x > 37 else -4), y), (x, y + 3)], "#e8d0f0", False)
    # guarda: dois ramos que se abrem e fecham em cacho
    for d in (-1, 1):
        s.lin(_curva([(37, 80), (37 + d * 16, 74), (37 + d * 28, 82), (37 + d * 24, 92), (37 + d * 17, 88)], 10), "#6a4a2e", 6, True).lin(_curva([(37 + d * 10, 76), (37 + d * 20, 66), (37 + d * 30, 68)], 8), "#6a4a2e", 3, True)
        s.pol([(37 + d * 27, 70), (37 + d * 36, 60), (37 + d * 34, 72), (37 + d * 36, 78), (37 + d * 28, 76)], PARRA)
        for x, y in ((18, 94), (23, 97), (20, 101)):
            _uva(s, 37 + d * x, y, 3.6)
    s.el(28, 70, 46, 88, OURO).el(31, 73, 43, 85, "#5a1a4a").luz("#ff8ad8", (35, 77), (36, 77), (35, 78)).luz("#ffffff", (39, 81))
    # punho: dois ramos trançados, com folha nova
    s.ret(32, 32, 42, 70, "#4a2e1e")
    for i in range(6):
        s.lin([(31, 36 + i * 6), (43, 41 + i * 6)], "#8a6a3e", 3, True)
    s.lin(_curva([(42, 66), (50, 56), (42, 46), (32, 40)], 8), PARRA, 2, True).pol([(48, 58), (58, 52), (55, 62), (50, 63)], "#6aa04a").pol([(33, 42), (24, 36), (26, 46)], "#6aa04a")
    # pomo: a cabeça de Baco, sorrindo, com coroa de cachos
    s.el(25, 8, 49, 34, OURO).lin([(31, 19), (34, 18)], "#6a4a10", 2).lin([(40, 18), (43, 19)], "#6a4a10", 2).lin(_curva([(31, 26), (37, 30), (43, 26)], 6), "#6a4a10", 2).pol([(36, 20), (38, 20), (39, 24), (35, 24)], tom(OURO, .2), False)
    for x, y in ((25, 12), (30, 7), (37, 5), (44, 7), (49, 12)):
        _uva(s, x, y, 4.4)
    s.pol([(20, 16), (13, 8), (24, 9)], PARRA).pol([(54, 16), (61, 8), (50, 9)], PARRA)
    s.luz("#c82a6a", (37, 174), (36, 175), (37, 175))
    return s.fim()


def toque_do_delirio():
    """A manopla da mão esquerda, vista pelas costas da mão. O polegar fica do lado direito de quem olha."""
    s = Sprite(116, 172)
    b, e = "#7a4a78", "#4a2a4e"
    # antebraço: três placas, abrindo pro cotovelo
    for i, (y, w) in enumerate(((168, 38), (146, 33), (126, 29))):
        s.pol([(54 - w, y), (54 - w + 5, y - 28), (54 + w - 5, y - 28), (54 + w, y)], tom(b, .06 * i)).lin([(54 - w, y), (54 + w, y)], OURO, 3, True)
    s.lin(_curva([(26, 164), (44, 150), (62, 156), (72, 138), (58, 126), (40, 120), (46, 106)], 10), PARRA, 3, True)
    for x, y in ((32, 156), (66, 150), (70, 132), (46, 122)):
        s.pol([(x, y), (x + 9, y - 6), (x + 11, y + 2), (x + 4, y + 6)], "#6aa04a")
    # polegar, por trás da mão
    s.lin([(78, 92), (94, 78), (102, 62)], b, 15, True).lin([(94, 78), (103, 60)], tom(b, .1), 11, True).pol([(98, 62), (109, 60), (108, 44)], OURO)
    # costas da mão
    s.pol([(26, 104), (22, 76), (28, 62), (82, 62), (86, 78), (80, 104)], b).pol([(34, 100), (31, 78), (54, 68), (77, 78), (74, 100), (54, 106)], tom(b, .12))
    # dedos: três falanges e uma garra de ouro cada
    for i, (x, h) in enumerate(((31, 38), (46, 46), (61, 48), (76, 40))):
        dx = (i - 1.5) * 2.4
        for k in range(3):
            y = 62 - k * h / 3.6
            s.pol([(x - 7 + dx * k * .5, y + 2), (x - 6 + dx * (k + 1) * .5, y - h / 3.6), (x + 6 + dx * (k + 1) * .5, y - h / 3.6), (x + 7 + dx * k * .5, y + 2)], tom(b if k % 2 == 0 else e, .05 * k))
        yf = 62 - 3 * h / 3.6
        s.pol([(x - 5 + dx * 1.5, yf + 2), (x + 5 + dx * 1.5, yf + 2), (x + dx * 2, yf - 13)], OURO)
        _uva(s, x, 63, 5.6, "#b04ac0" if i % 2 else "#8a3a9e")
    # o olho de Baco, no meio: uma taça vista de cima
    s.el(40, 74, 68, 100, OURO).el(43, 77, 65, 97, "#3a0e2a", False).el(45, 80, 63, 95, "#a02a5a", False).lin(_curva([(48, 88), (52, 84), (57, 86), (57, 90), (53, 91)], 6), "#ff9ac8", 1).luz("#ffffff", (49, 83), (50, 83), (49, 84))
    for x, y in ((20, 58), (100, 40), (14, 84), (108, 86), (54, 6), (90, 20)):
        s.luz("#e08aff", (x, y), (x + 1, y), (x, y + 1)).luz("#ffe08a", (x + 3, y - 3))
    return s.fim()


FIGURAS = {"bencao_de_baco": bencao_de_baco, "toque_do_delirio": toque_do_delirio}
DESENHO = {k: v for k, v in globals().items() if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_") and k not in FIGURAS}
