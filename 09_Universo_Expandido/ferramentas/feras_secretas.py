"""
feras_secretas.py — as criaturas dos três eventos secretos (dados/monstros_secretos.json).

Mesmo contrato de feras.py: uma função por espécie, fn(q, v), com q = quadro (0 ou 1)
e v = id da variante, ou "". Ficam em arquivo próprio pra não entrar por engano no
Bestiário, no Livro do Mundo nem no jogo.
"""
import math
from pixel import Sprite, tom

ARCO = {"iris_vermelha": "#e0383a", "iris_laranja": "#f08a2a", "iris_amarela": "#f4d83a", "iris_verde": "#3ac05a",
        "iris_azul": "#3a9af0", "iris_anil": "#4a4ad0", "iris_violeta": "#a04ae0"}


def iris(q, v):
    s = Sprite(46, 48)
    luz = ARCO.get(v, "#5a5e66")
    c = "#7a7e88" if not v else tom("#7a7e88", -.12)
    k = q * 4 if v else 0
    s.pol([(18, 20), (4, 4 + k), (1, 26 + k), (8, 22 + k), (12, 30), (18, 28)], tom(c, -.15)).pol([(28, 20), (42, 4 + k), (45, 26 + k), (38, 22 + k), (34, 30), (28, 28)], tom(c, -.25))
    s.lin([(17, 21), (4, 5 + k)], luz if v else c, 1).lin([(29, 21), (42, 5 + k)], luz if v else c, 1)
    s.pol([(14, 18), (32, 18), (34, 38), (12, 38)], c).el(10, 30, 20, 44, c).el(26, 30, 36, 44, c)
    s.pol([(8, 42), (20, 42), (21, 47), (6, 47)], tom(c, .06)).pol([(26, 42), (38, 42), (40, 47), (25, 47)], tom(c, .06))
    s.el(14, 6, 32, 22, tom(c, .08)).pol([(15, 10), (11, 0), (20, 7)], c).pol([(31, 10), (35, 0), (26, 7)], c)
    s.pol([(18, 16), (28, 16), (26, 21), (20, 21)], tom(c, -.4), False).px("#e8e4d8", (19, 17), (22, 17), (24, 17), (27, 17))
    s.el(18, 24, 28, 34, tom(c, -.5), False)
    if v:
        s.el(19, 25, 27, 33, luz).luz(tom(luz, .6), (21, 27), (22, 27), (21, 28)).luz(luz, (18, 12), (19, 12), (18, 13), (19, 13), (27, 12), (28, 12), (27, 13), (28, 13))
    else:
        s.px(tom(c, -.5), (18, 12), (19, 12), (27, 12), (28, 12))
    return s.fim()


PODRE, CARNE, CAROCO = "#7a8a5a", "#a85a5a", "#d88a8a"


def _carocos(s, *pts):
    for x, y, r in pts:
        s.el(x - r, y - r, x + r, y + r, CAROCO).px("#fff0c8", (x - r // 2, y - r // 2)).px("#8a2a3a", (x + 1, y + 1))


def matilhagrudada(q, v):
    g = v == "matilha_inchada"
    s = Sprite(58, 44 if g else 36)
    b = 8 if g else 0
    for i, x in enumerate((8, 15, 21, 28, 35, 41, 47)):
        d = (q if i % 2 else -q) * 2
        s.lin([(x, 22 + b), (x + d, 28 + b), (x + d * 2 + (i % 3 - 1), 34 + b)], ("#8a5a34", "#5a5060", PODRE)[i % 3], 3, True)
    if g:
        s.el(4, 2, 52, 38, "#9a6a5a")
    s.pol([(5, 18 + b), (14, 10 + b), (34, 8 + b), (50, 14 + b), (50, 26 + b), (8, 27 + b)], CARNE).pol([(8, 14 + b), (20, 9 + b), (22, 24 + b), (10, 25 + b)], "#9a6a3a").pol([(24, 9 + b), (36, 9 + b), (36, 22 + b), (26, 24 + b)], "#5c5466")
    s.pol([(42, 12 + b), (56, 10 + b - q), (57, 18 + b), (46, 21 + b)], "#9a6a3a").px("#f4f0e0", (50, 18 + b), (52, 18 + b), (54, 18 + b)).luz("#c8ff6a", (51, 13 + b - q))
    s.pol([(38, 8 + b), (44, 0 + b + q), (51, 4 + b), (44, 11 + b)], PODRE).luz("#ffb04a", (46, 4 + b + q)).px("#f4f0e0", (49, 6 + b))
    s.pol([(0, 14 + b + q), (8, 12 + b), (9, 19 + b), (2, 20 + b)], "#5c5466").luz("#ff5a5a", (3, 15 + b + q))
    s.lin([(22, 9 + b), (19, 2 + b), (22, 0 + b + q)], "#c89a78", 2).px("#c89a78", (17, 1 + b), (20, 0 + b), (24, 0 + b + q))
    _carocos(s, (30, 12 + b, 2), (14, 21 + b, 2), (40, 22 + b, 3))
    if g:
        _carocos(s, (16, 10, 4), (34, 7, 5), (44, 16, 3))
    s.lin([(20, 12 + b), (20, 24 + b)], "#2a1c1c").lin([(37, 10 + b), (38, 24 + b)], "#2a1c1c").px("#e8e0c8", *[(19 + i % 2 * 2, 13 + b + i * 3) for i in range(4)], *[(36 + i % 2 * 2, 12 + b + i * 3) for i in range(4)])
    return s.fim()


def noivabolor(q, v):
    s = Sprite(44, 60)
    s.pol([(16, 26), (28, 26), (40, 57), (34, 59), (28, 56), (22, 59), (15, 56), (9, 59), (4, 56)], "#b8b890").pol([(20, 28), (25, 28), (29, 56), (15, 56)], tom("#b8b890", .25), False)
    for x, y in ((10, 50), (32, 48), (14, 42), (28, 38), (22, 52), (36, 55)):
        s.px("#6a7a4a", (x, y), (x + 1, y), (x, y + 1))
    s.lin([(17, 28), (9, 36 + q), (12, 42 + q)], "#a8b088", 3, True).lin([(27, 28), (36, 34 - q), (39, 28 - q)], "#a8b088", 3, True)
    s.el(14, 13, 30, 28, "#a89a80").el(20, 18, 28, 25, "#d8a030").px("#1a1008", (24, 20), (25, 20), (24, 21), (25, 21)).pol([(27, 22), (33, 24), (27, 26)], "#4a3c30")
    s.pol([(3, 16), (7, 6), (15, 1), (29, 1), (37, 6), (41, 16), (30, 14), (14, 14)], "#6a4a7a").luz("#d8ffb0", (10, 8), (18, 4), (27, 5), (34, 9))
    for i, x in enumerate((5, 9, 34, 38)):
        s.lin([(x, 15), (x + (q if i % 2 else -q), 30 + i * 2)], "#d8d8c0")
    _carocos(s, (12, 11, 2), (31, 11, 2), (21, 33, 2))
    s.luz("#d8ffb0", (39, 24 - q * 2), (41, 20 - q * 2), (2, 30 - q * 3), (6, 24 + q))
    return s.fim()


def escrivaninha(q, v):
    s = Sprite(72, 50)
    for i, (x, d) in enumerate(((16, -12), (22, -9), (28, -5), (44, 5), (50, 9), (56, 12))):
        k = q if i % 2 else -q
        s.lin([(x, 28), (x + d, 18 + k), (x + d * 1.5, 48)], "#4a3a5a", 3, True)
    for x, y, r in ((22, 10, 7), (33, 6, 8), (45, 9, 7), (38, 14, 6), (27, 15, 6)):
        s.el(x - r, y - r + 1, x + r, y + r, "#d8c8a0").px("#5a3a3a", (x, y), (x + 1, y + 1), (x - 1, y))
    s.pol([(12, 20), (60, 20), (64, 38), (8, 38)], "#7a6a58").ret(14, 22, 58, 25, "#5a4c40", False)
    s.el(20, 22, 52, 44, "#5a8a4a").ret(23, 33, 49, 38, "#6a1a2a", False).px("#f0ead0", *[(x, 33) for x in range(24, 49, 3)], *[(x + 1, 38) for x in range(24, 48, 3)])
    s.lin([(36, 35), (46, 40 + q * 2), (52, 40 + q * 2)], "#d86a7a", 3).ret(51, 37 + q * 2, 56, 43 + q * 2, "#a83a3a")
    s.luz("#ffe06a", (27, 27), (28, 27), (27, 28), (44, 27), (45, 27), (44, 28)).px("#101010", (28, 28), (45, 28))
    for x, d in ((6, -1), (66, 1)):
        s.pol([(x, 24 - q), (x + 5 * d, 16 - q), (x + 2 * d, 10 - q), (x - 4 * d, 16 - q), (x - 5 * d, 26)], "#93a0ad").px("#c0562a", (x, 20 - q), (x + d, 14 - q))
    _carocos(s, (16, 31, 3), (57, 32, 3))
    return s.fim()


def grifodespelado(q, v):
    s = Sprite(66, 46)
    c = "#c08a80"
    s.lin([(12, 28), (4, 24 + q), (2, 16)], c, 2)
    s.pol([(30, 22), (12, 2 + q * 10), (4, 12 + q * 8), (12, 14 + q * 5), (10, 22 + q * 3), (20, 20 + q * 2), (22, 28)], "#4a3a50").pol([(34, 22), (44, 1 + q * 10), (54, 8 + q * 8), (48, 12 + q * 4), (42, 26)], "#5a4860")
    s.luz("#ffe860", (14, 6 + q * 9), (18, 11 + q * 6), (23, 16 + q * 3), (43, 6 + q * 8), (42, 12 + q * 5), (40, 18))
    s.pol([(8, 24), (24, 20), (46, 18), (48, 30), (12, 34)], c)
    for x in (18, 24, 30, 36):
        s.lin([(x, 21), (x - 1, 32)], tom(c, -.3))
    for x, m in ((14, q), (20, -q), (38, q), (43, -q)):
        s.lin([(x, 32), (x + m * 2, 43)], tom(c, -.15), 2, True)
    s.pol([(42, 22), (46, 8), (52, 5), (58, 9), (56, 18), (50, 24)], tom(c, .1)).pol([(56, 9), (65, 14), (61, 18), (55, 15)], "#3a3430").luz("#ffffff", (53, 10)).px("#e8e0d0", (45, 15), (44, 18), (46, 12))
    s.pol([(27, 19), (29, 11), (31, 19)], "#f4f0e4")
    _carocos(s, (30, 28, 3), (48, 20, 2), (14, 28, 2))
    s.px("#a83a4a", (26, 36), (26, 39 + q), (36, 35), (12, 36 + q * 2))
    return s.fim()


def oquecresceu(q, v):
    m = v == "oquecresceu_alfa"
    W, H = (96, 74) if m else (70, 66)
    s = Sprite(W, H)
    c = "#96705a"
    if m:
        s.pol([(0, 73), (2, 40), (14, 22), (30, 14), (50, 6), (70, 14), (86, 26), (94, 44), (95, 73)], c)
        s.pol([(36, 73), (38, 46), (48, 38), (58, 46), (60, 73)], "#1a0c10").px("#f0ead0", *[(37 + i * 2, 52 + i % 2) for i in range(11)])
    else:
        for x, d in ((14, -q), (50, q)):
            s.pol([(x - 6, 44), (x + 10, 44), (x + 12 + d, 64), (x - 8 + d, 64)], tom(c, -.15))
        s.pol([(8, 48), (6, 26), (18, 10), (36, 4), (54, 12), (62, 30), (58, 50)], c)
        s.pol([(56, 24), (67, 34 + q * 2), (66, 52 + q * 2), (57, 48)], "#8a949e").px("#c05a2a", (60, 36), (62, 44)).pol([(10, 24), (0, 38 - q), (2, 56 - q), (10, 50)], "#5a7a3a")
        s.pol([(20, 32), (46, 30), (50, 42), (34, 50), (18, 44)], "#2a0c14").px("#f0ead0", *[(x, 33 + (x % 2)) for x in range(22, 46, 3)], *[(x, 44 + (x % 2)) for x in range(24, 46, 3)]).luz("#ffd040", (34, 34), (34, 35))
    base = ((14, 40, 5), (26, 26, 6), (44, 16, 7), (62, 20, 5), (78, 34, 7), (86, 54, 5), (22, 58, 6), (74, 60, 5), (12, 66, 4)) if m else ((18, 18, 5), (32, 10, 5), (47, 17, 6), (57, 40, 4), (13, 38, 4), (28, 56, 4))
    _carocos(s, *base)
    for x, y in (((30, 40), (66, 36), (52, 24)) if m else ((26, 22), (40, 24), (50, 29))):
        s.el(x - 2, y - 2, x + 3, y + 2, "#f4f0d8").px("#3a0a0a", (x + q, y), (x + q + 1, y))
    s.luz("#c8ff8a", *[(x, H - 4 - (x * 7 + q * 3) % 9) for x in range(6, W - 4, 11)])
    return s.fim()


def escorpiaomagma(q, v):
    o, f = v == "escorpiao_obsidiana", v == "escorpiao_filhote"
    c, l = ("#241c34", "#b08aff") if o else ("#3e3434", "#ff7a1a")
    def um(s, ox, oy, k):
        P = lambda *p: [(ox + x * k, oy + y * k) for x, y in p]
        e = max(1, round(3 * k))
        for i, x in enumerate((22, 29, 36, 43)):                      # patas dobradas, joelho pra cima
            d = q if i % 2 else -q
            s.lin(P((x, 40), (x - 6 + i * 3 + d, 32), (x - 9 + i * 5 + d * 2, 53)), tom(c, .1 if i % 2 else -.1), max(1, round(2 * k)), True)
        s.lin(P((13, 38), (5, 30), (4, 17), (11, 7), (22, 5 + q)), c, max(2, round(6 * k)), True)          # cauda
        for x, y in ((8, 33), (4, 24), (7, 12), (15, 6)):
            s.el(*[z for p in P((x - 4, y - 4), (x + 4, y + 4)) for z in p], tom(c, .05))
        s.pol(P((21, 1 + q), (30, 5 + q), (30, 18 + q * 2), (23, 9 + q)), l)
        for i, x in enumerate((10, 18, 26, 34)):                      # casca em gomos
            s.el(*[z for p in P((x, 28 - (i == 1 or i == 2) * 2), (x + 15, 47)) for z in p], tom(c, .06 * (i % 2)))
        s.pol(P((42, 30), (52, 31), (56, 37), (53, 45), (42, 46)), tom(c, .1))      # cabeça baixa
        s.lin(P((52, 44), (55, 48 + q)), "#d8c8a0", max(1, round(1.5 * k))).lin(P((49, 45), (50, 49 - q)), "#d8c8a0", max(1, round(1.5 * k)))
        for oy2, m in ((0, -q), (17, q)):                              # duas pinças abertas
            s.lin(P((46, 34 + oy2 * .5), (57, 26 + oy2 + m), (63, 24 + oy2 + m)), tom(c, .04), max(2, round(4 * k)), True)
            s.el(*[z for p in P((59, 17 + oy2 + m), (70, 30 + oy2 + m)) for z in p], tom(c, .12))
            s.pol(P((64, 18 + oy2 + m), (72, 12 + oy2 + m), (80, 17 + oy2 + m), (72, 18 + oy2 + m), (68, 23 + oy2 + m)), tom(c, .22)).pol(P((67, 28 + oy2 + m), (73, 24 + oy2 + m), (80, 23 + oy2 + m), (75, 30 + oy2 + m)), tom(c, .02))
            s.lin(P((61, 23 + oy2 + m), (66, 26 + oy2 + m)), l, max(1, round(1.4 * k)))
        for a, b in (((15, 34), (20, 31)), ((20, 31), (23, 39)), ((29, 30), (32, 38)), ((32, 38), (38, 34)), ((38, 34), (41, 41)), ((6, 27), (4, 21)), ((9, 11), (15, 7))):
            s.lin(P(a, b), l, max(1, round(1.4 * k)))
        s.luz("#fff0a0", *[(round(x), round(y)) for x, y in P((48, 34), (49, 34), (52, 35), (25, 8 + q))])
        s.luz(l, *[(round(x), round(y)) for x, y in P((30, 21 + q * 3), (29, 25 + q * 2))])
    if f:
        s = Sprite(82, 52)
        for ox, oy in ((0, 0), (40, 3), (16, 24)):
            um(s, ox, oy, .46)
        return s.fim()
    s = Sprite(83, 56)
    um(s, 0, 0, 1)
    if o:
        s.lin([(16, 30), (24, 28)], "#f0e8ff").lin([(33, 28), (38, 29)], "#f0e8ff").luz("#ffffff", (62, 19 - q), (63, 19 - q), (62, 36 + q))
    return s.fim()


def quatrofomes(q, v):
    n = v == "quatrofomes_ninhada"
    def um(s, ox, oy, k):
        P = lambda *p: [(ox + x * k, oy + y * k) for x, y in p]
        E = lambda x0, y0, x1, y1: (ox + x0 * k, oy + y0 * k, ox + x1 * k, oy + y1 * k)
        c = "#5a2434"
        s.pol(P((40, 26), (22, 2 + q * 12), (8, 6 + q * 12), (14, 14 + q * 8), (4, 22 + q * 6), (20, 24 + q * 3), (26, 34)), "#3a2a40").pol(P((44, 26), (58, 1 + q * 12), (70, 8 + q * 10), (62, 14 + q * 6), (56, 28)), "#4a3650")   # morcego
        s.lin(P((22, 3 + q * 12), (38, 27)), "#7a5a70", max(1, round(k)))
        for i, (x, y, r) in enumerate(((8, 52, 5), (16, 50, 7), (26, 46, 9), (37, 41, 10), (48, 36, 10))):   # sanguessuga
            s.el(*E(x - r, y - r * .8 + (q if i % 2 else 0), x + r, y + r * .8 + (q if i % 2 else 0)), tom(c, .06 * (i % 2)))
        for x, y in ((14, 43), (24, 37), (35, 31), (45, 26)):          # dragão
            s.pol(P((x - 3, y + 3), (x + 1, y - 5), (x + 4, y + 2)), "#c8882a")
        s.pol(P((30, 48), (28, 58), (34, 60), (38, 50)), "#7a3a2a").pol(P((46, 44), (46, 56), (53, 58), (54, 44)), "#7a3a2a").px("#f0e8d0", *[(round(a), round(b)) for a, b in P((28, 60), (31, 60), (34, 60), (46, 58), (49, 59), (52, 59))])
        s.luz("#ff9a3a", *[(round(a), round(b)) for a, b in P((38, 44), (40, 45), (42, 44), (36, 45), (44, 42))])
        s.el(*E(50, 20, 74, 44), c).pol(P((54, 22), (50, 8), (60, 18)), "#4a3650").pol(P((64, 20), (68, 7), (71, 22)), "#4a3650")   # cabeça e orelhas
        s.el(*E(56, 25, 75, 43), "#c84a5a").el(*E(59, 28, 73, 41), "#7a1424", False).el(*E(63, 31, 70, 38), "#1a0408", False)   # lampreia
        for r in (8, 5):
            for i in range(10):
                a = math.radians(i * 36 + r * 9 + q * 8)
                s.px("#fff4d8", (round(ox + (66 + math.cos(a) * r) * k), round(oy + (34.5 + math.sin(a) * r * .95) * k)))
    if n:
        s = Sprite(80, 50)
        for ox, oy in ((0, 0), (38, 2), (18, 20)):
            um(s, ox, oy, .5)
        return s.fim()
    s = Sprite(80, 62)
    um(s, 0, 0, 1)
    return s.fim()


def brasapenada(q, v):
    e = v == "brasapenada_estandarte"
    s = Sprite(56 if e else 44, 60)
    o = 6
    s.pol([(10, 20 + o), (28, 20 + o), (32, 44 + o), (26, 52 + q), (21, 47 + o - q), (15, 53 - q), (6, 46 + o)], "#5aa0e0").pol([(14, 22 + o), (24, 22 + o), (25, 42 + o), (19, 46 + o - q), (12, 42 + o)], "#c8ecff", False)
    s.lin([(11, 23 + o), (6, 32 + o)], "#5aa0e0", 4, True).lin([(27, 23 + o), (33, 28 + o - q)], "#5aa0e0", 4, True)
    s.el(11, 7 + o, 27, 22 + o, "#7ab8f0").pol([(9, 13 + o), (12, 4 + o), (26, 4 + o), (29, 13 + o)], "#3a5a8a").ret(8, 12 + o, 30, 13 + o, "#3a5a8a")
    for x, h in ((13, 7), (17, 11), (21, 8), (25, 5)):
        s.pol([(x - 2, 5 + o), (x + (q if h % 2 else -q), 5 + o - h), (x + 2, 5 + o)], "#8ad8ff").luz("#ffffff", (x, 3 + o))
    s.luz("#ffffff", (21, 16 + o), (22, 16 + o), (25, 16 + o), (26, 16 + o), (21, 17 + o), (25, 17 + o)).lin([(20, 20 + o), (25, 20 + o)], "#2a4a7a")
    if e:
        s.lin([(34, 2), (34, 56)], "#4a3a3a", 2, True).pol([(35, 3), (54, 6 + q * 2), (49, 13), (55, 20 - q * 2), (35, 22)], "#a83a2a").luz("#ffb04a", *[(x, 20 - (x + q) % 3) for x in range(38, 54, 3)]).luz("#fff0a0", (53, 7 + q * 2), (52, 19 - q))
        s.el(40, 9, 46, 15, "#e8d8a0")
    else:
        s.pol([(32, 30 + o - q), (38, 6), (43, 0 + q), (41, 12), (36, 32 + o - q)], "#8ad8ff").luz("#ffffff", (39, 10), (38, 16), (37, 22), (41, 4 + q)).ret(30, 28 + o - q, 37, 30 + o - q, "#3a5a8a")
    return s.fim()


def quebranto(q, v):
    """Fada-de-ferro (mesma paleta de "fadaferro" em gente.py) no porte de um tirano; o rosto de duas caras é uma máscara."""
    s = Sprite(116, 106)
    pele, barba, casaco, asa, ambar = "#a86a80", "#4a2a5a", "#5a4a6a", "#c8a8d0", "#e0a030"
    fe, pr, osso, rubro = "#9a5230", "#dce0ec", "#e8e0cc", "#c0182a"
    # asas: a membrana lilás de fada, rasgada, esticada em costelas com lâmina na ponta
    for d, x in ((-1, 50), (1, 66)):
        pts = [(x + d * a, b + q * 3) for a, b in ((37, 12), (44, 26), (42, 42), (32, 56))]
        for k, (ax, ay) in enumerate(pts):
            bx, by = pts[k + 1] if k < 3 else (x + d * 12, 66)
            s.pol([(x, 44), (ax, ay), ((ax + bx) / 2 - d * 8, (ay + by) / 2 + 2), (bx, by)], tom(asa, -.08 * k))
        for k, (ax, ay) in enumerate(pts):
            s.lin([(x, 44), (x + d * abs(ax - x) * .55, ay - 4 + k * 2), (ax, ay)], osso, 2, True)
            s.pol([(ax - d * 2, ay - 3), (ax + d * 5, ay + 13), (ax - d * 4, ay + 5)], "#b8c0cc")
        for a, b in ((20, 27), (28, 25), (31, 36), (24, 40), (27, 49), (18, 47)):
            s.ret(x + d * a, b + q * 2, x + d * a + 1, b + 1 + q * 2, ambar, False)
    # pernas e botas de mina
    s.pol([(40, 98), (43, 70), (57, 70), (56, 98)], "#3a2c40").pol([(59, 70), (72, 70), (77, 98), (61, 98)], "#3a2c40")
    s.ret(36, 96, 56, 103, "#1c1620").ret(60, 96, 81, 103, "#1c1620").ret(36, 96, 56, 97, "#8d969e").ret(60, 96, 81, 97, "#8d969e")
    # casaco aberto: ombro largo de ferrenho, barra em farrapo
    s.pol([(34, 42), (46, 37), (70, 37), (82, 42), (79, 70), (37, 70)], casaco)
    s.pol([(50, 38), (66, 38), (63, 66), (53, 66)], pele)
    s.pol([(37, 68), (57, 68), (54, 90), (47, 83), (42, 95), (38, 86), (31, 93)], casaco).pol([(59, 68), (79, 68), (85, 93), (78, 86), (74, 95), (69, 83), (62, 90)], casaco)
    s.lin([(50, 38), (53, 67)], tom(casaco, .35)).lin([(66, 38), (63, 67)], tom(casaco, -.4))
    s.ret(37, 66, 79, 70, ambar).ret(54, 64, 62, 72, "#8d969e").ret(57, 67, 59, 69, "#1a1420", False)
    # a emenda: sai da máscara e desce pelo peito, grampeada
    s.lin([(58, 40), (57, 47), (59, 53), (57, 59), (58, 64)], rubro, 2).luz("#ff4a5a", (58, 44), (57, 49), (59, 55), (57, 61))
    s.px(osso, *[(55 + k % 2 * 6, 46 + k * 3) for k in range(6)])
    # braços: começam malva e terminam em ferrugem (esquerda) e prata (direita)
    s.lin([(37, 46), (28, 58)], casaco, 9, True).lin([(28, 58), (25, 72 + q)], fe, 7, True)
    s.px("#e08a3a", (27, 62), (25, 66 + q), (28, 68 + q), (24, 70 + q))
    s.el(19, 69 + q, 30, 78 + q, fe)
    for a, b, c in ((20, 13, 82), (23, 19, 87), (26, 26, 88), (29, 32, 84)):
        s.pol([(a - 1, 75 + q), (a + 1, 75 + q), (b, c + q)], osso)
    s.lin([(79, 46), (87, 58)], casaco, 9, True).lin([(87, 58), (92, 59 - q)], pr, 7, True)
    s.el(31, 38, 45, 49, "#8d969e").el(71, 38, 85, 49, "#8d969e").px("#dfe6ea", (36, 41), (41, 42), (76, 41), (81, 42)).px("#4a4e58", (35, 45), (40, 46), (76, 46), (81, 45))
    # cabeça de fada-de-ferro: pele malva, orelha em ponta, barba roxa em tranças
    s.pol([(43, 23), (33, 17), (42, 31)], pele).pol([(73, 23), (83, 17), (74, 31)], pele)
    s.ret(42, 14, 74, 34, pele)
    s.pol([(41, 27), (75, 27), (76, 38), (69, 45), (66, 54), (62, 46), (58, 57), (54, 46), (50, 54), (47, 45), (40, 38)], barba)
    s.lin([(45, 33), (50, 50)], tom(barba, .22)).lin([(71, 33), (66, 50)], tom(barba, -.35)).ret(49, 49, 51, 50, ambar, False).ret(65, 49, 67, 50, ambar, False)
    s.pol([(72, 14), (77, 15), (79, 30), (77, 44), (80, 56), (73, 47), (71, 32)], "#f0f0f8").lin([(75, 18), (75, 44)], "#c4ccdc")
    s.lin([(42, 24), (48, 23)], "#2a1c22", 2).lin([(68, 23), (73, 24)], "#2a1c22", 2)      # a correia que prende a máscara
    # a máscara de duas caras, um pouco solta do rosto
    s.pol([(45, 15), (71, 15), (71, 31), (65, 38), (58, 42), (51, 38), (45, 31)], tom(pele, -.6), False)
    s.pol([(47, 14), (58, 12), (58, 41), (52, 37), (47, 31)], fe).pol([(58, 12), (69, 14), (69, 31), (64, 37), (58, 41)], pr)
    s.pol([(49, 20), (55, 22), (55, 26), (49, 24)], "#1a0c0c", False).pol([(67, 20), (61, 22), (61, 26), (67, 24)], "#10141f", False)
    s.luz("#ff3a3a", (52, 23), (53, 23), (52, 24), (53, 24)).luz("#8af0ff", (63, 23), (64, 23), (63, 24), (64, 24))
    s.lin([(52, 34), (58, 32)], "#2a0e10", 2).lin([(58, 32), (64, 30)], "#2a3044", 2)
    s.px("#e08a3a", (49, 28), (51, 30), (50, 17), (54, 29), (55, 17)).px("#9aa4bc", (66, 28), (65, 17), (62, 28))
    s.lin([(58, 12), (59, 18), (57, 24), (59, 30), (58, 41)], rubro).luz("#ff4a5a", (59, 18), (58, 28), (58, 37)).px(osso, (56, 16), (60, 16), (56, 36), (60, 36))
    # aro rebitado do povo ferrenho, que nele virou coroa
    s.pol([(41, 11), (37, 2), (46, 7), (49, 1), (53, 7), (58, 2), (58, 11)], "#5a4a40").pol([(58, 2), (63, 7), (67, 1), (70, 7), (79, 2), (75, 11), (58, 11)], "#c4ccdc")
    s.ret(40, 9, 76, 14, "#8d969e").px("#e4ecf0", (44, 11), (51, 11), (58, 11), (65, 11), (72, 11))
    # Berço-de-Garras
    x0, y0 = 93, 58 - q
    s.lin([(x0 - 2, y0 + 10), (x0 + 2, y0 - 6)], "#4a2a24", 3, True).lin([(x0 - 7, y0 - 6), (x0 + 11, y0 - 2)], "#c8b898", 3, True)
    s.pol([(x0, y0 - 6), (x0 + 3, y0 - 26), (x0 + 13, y0 - 50), (x0 + 15, y0 - 28), (x0 + 8, y0 - 5)], "#e0d4b8")
    for k in range(6):
        x, y = x0 + 2 + k * 1.8, y0 - 12 - k * 6
        s.pol([(x, y), (x - 7, y - 6), (x + 1, y - 4)], "#3a2c34")
    s.luz("#ff3a4a", (x0 + 5, y0 - 10), (x0 + 7, y0 - 18), (x0 + 9, y0 - 26), (x0 + 11, y0 - 34), (x0 + 12, y0 - 41))
    s.pol([(x0 - 4, y0 - 3), (x0 + 3, y0 - 3), (x0 + 3, y0 + 4), (x0 - 4, y0 + 4)], pr)
    return s.fim()


def _rodas(s, y, *xs):
    for x in xs:
        s.el(x - 3, y - 3, x + 3, y + 3, "#2a2a32").px("#8a949e", (x, y))


def autocobre(q, v):
    s = Sprite(44, 48)
    c = "#c8703a"
    _rodas(s, 44, 14, 28)
    s.pol([(15, 24), (27, 24), (30, 41), (12, 41)], c).ret(17, 28, 25, 34, "#f0ece0", False).px("#d03a3a", (21, 29), (21, 30), (21, 31), (21, 32), (19, 31), (20, 31), (22, 31), (23, 31), (21, 33))
    for i, (x, y) in enumerate(((2, 12), (0, 24), (4, 34), (38, 8), (42, 20), (38, 32))):
        k = q * (2 if i % 2 else -2)
        o = 15 if x < 20 else 27
        s.lin([(o, 26 + i % 3 * 3), ((o + x) / 2, y + 4 + k), (x + (2 if x < 20 else -2), y + k)], tom(c, -.1), 2, True).ret(x if x < 20 else x - 3, y - 4 + k, (x if x < 20 else x - 3) + 3, y + 1 + k, "#d8f0f0").lin([(x + 1 if x < 20 else x - 2, y - 7 + k), (x + 1 if x < 20 else x - 2, y - 4 + k)], "#e8ecf0")
    s.el(13, 10, 29, 25, tom(c, .1)).pol([(13, 11), (15, 4), (27, 4), (29, 11)], "#f0ece0").px("#d03a3a", (21, 6), (20, 7), (21, 7), (22, 7), (21, 8)).luz("#8affc8", (18, 16), (19, 16), (24, 16), (25, 16))
    s.lin([(18, 21), (24, 21)], "#5a2a14").px("#4aa88a", (14, 20), (15, 23), (27, 22), (13, 36), (28, 38), (16, 40), (26, 26))
    return s.fim()


def automercurio(q, v):
    s = Sprite(44, 46)
    c = "#b8c0cc"
    s.el(2, 36, 42, 45, c).pol([(12, 40), (14, 22), (30, 22), (33, 40)], c)
    s.lin([(15, 26), (7, 30 + q), (3, 24 - q)], c, 4, True).lin([(29, 26), (37, 28 - q), (41, 18 + q)], c, 4, True)
    s.pol([(1, 25 - q), (3, 15 - q), (5, 25 - q)], "#e8f0f8").pol([(39, 19 + q), (42, 8 + q), (43, 20 + q)], "#e8f0f8")
    s.el(14, 5, 30, 23, tom(c, .1)).pol([(16, 20), (19, 30 + q * 2), (21, 20)], tom(c, .1)).pol([(25, 19), (27, 27 - q), (29, 18)], tom(c, .1))
    s.el(18, 11, 21, 15 + q, "#1c2430", False).el(25, 11, 28, 14 + q, "#1c2430", False).lin([(20, 18), (26, 19)], "#1c2430", 1)
    s.luz("#ffffff", (17, 8), (18, 7), (19, 7), (16, 26), (16, 28), (8, 40), (12, 38)).px("#7a5ab0", (27, 34), (28, 36), (24, 42)).px("#4a9ab0", (30, 38), (20, 42))
    s.el(35, 38 - q * 2, 38, 41 - q * 2, c)
    return s.fim()


def autoouro(q, v):
    s = Sprite(42, 52)
    c = "#e8b830"
    s.pol([(8, 50), (13, 26), (29, 26), (34, 50)], c).pol([(17, 28), (25, 28), (27, 49), (15, 49)], tom(c, .35), False)
    s.lin([(13, 28), (5, 36 + q), (8, 43 + q)], c, 5, True).lin([(29, 28), (36, 34 - q), (33, 40 - q)], c, 5, True)
    s.el(11, 6, 31, 27, tom(c, .12)).pol([(11, 12), (13, 3), (21, 0), (29, 3), (31, 12)], "#f8f4e8").px("#c89020", (21, 3), (20, 4), (21, 4), (22, 4), (21, 5))
    s.lin([(16, 14), (18, 13), (19, 14)], "#5a3a08").lin([(24, 14), (25, 13), (27, 14)], "#5a3a08").px("#f07a6a", (15, 17), (28, 17))
    s.lin([(17, 20), (19, 22), (24, 22), (26, 20)], "#5a3a08")
    s.el(28, 36 - q, 39, 47 - q, "#3a4a4a").el(30, 38 - q, 37, 45 - q, "#6ab8a8", False).lin([(33, 47 - q), (28, 50), (20, 46)], "#2a3434", 2)
    s.luz("#ffffff", (14, 9), (15, 8), (16, 30), (16, 31), (16, 33), (24, 9)).luz("#fff8c0", (36 - q, 4), (4 + q, 14), (37, 20 + q))
    return s.fim()


def autoaco(q, v):
    s = Sprite(66, 54)
    c = "#8a96a4"
    for x in (12, 50):
        s.lin([(x, 34), (x - 3, 50)], tom(c, -.2), 4, True).lin([(x, 34), (x + 5, 50)], tom(c, -.3), 4, True)
    s.ret(4, 28, 58, 36, c).ret(4, 26, 58, 28, "#d8e8e8").px("#a83a3a", (30, 27), (31, 27), (36, 27), (22, 26)).lin([(16, 29), (16, 35)], "#6a4a2a", 2).lin([(42, 29), (42, 35)], "#6a4a2a", 2)
    s.lin([(31, 28), (28, 14), (40, 5)], c, 4, True).pol([(34, 3), (52, 3), (56, 12), (32, 12)], tom(c, .15)).luz("#fff8d0", *[(x, 12) for x in range(34, 55)], *[(x, 13) for x in range(37, 52, 2)])
    s.lin([(54, 30), (62, 20 - q)], c, 3, True).el(52, 8 - q, 65, 21 - q, "#c8d0d8").el(56, 12 - q, 61, 17 - q, "#5a6470")
    for i in range(10):
        a = math.radians(i * 36 + q * 18)
        s.px("#f4f8fc", (round(58.5 + math.cos(a) * 7), round(14.5 - q + math.sin(a) * 7)))
    s.lin([(8, 30), (2, 20 + q), (6, 12 + q)], c, 3, True).pol([(4, 12 + q), (3, 2 + q), (8, 11 + q)], "#e8f0f4")
    s.luz("#ff5a4a", (40, 7), (41, 7), (46, 7), (47, 7)).px("#4a5460", *[(x, 32) for x in range(8, 56, 6)])
    return s.fim()


def diretor(q, v):
    s = Sprite(78, 86)
    a, co, me, ou = "#7e8a98", "#c8703a", "#c0c8d4", "#e8b830"
    s.pol([(26, 84), (28, 56), (38, 56), (37, 84)], a).pol([(42, 56), (52, 56), (54, 84), (43, 84)], a).ret(22, 80, 38, 85, tom(a, -.3)).ret(42, 80, 58, 85, tom(a, -.3))
    s.pol([(18, 30), (60, 30), (56, 62), (22, 62)], "#eceff0").pol([(34, 30), (44, 30), (42, 62), (36, 62)], a, False).pol([(22, 60), (34, 60), (30, 76), (17, 78)], "#dfe4e6").pol([(44, 60), (56, 60), (61, 78), (48, 76)], "#dfe4e6")
    for i in range(6):
        y = 34 + i * 4
        s.lin([(35, y), (43, y + 1)], co).luz("#8affc8" if (i + q) % 2 else "#ffb060", (39, y))
    s.lin([(19, 33), (8, 44), (10, 58 + q * 2)], a, 6, True).lin([(59, 33), (70, 42), (68, 54 - q * 2)], a, 6, True)
    for x, k in ((5, 0), (9, 3), (13, 1)):
        s.pol([(x, 58 + q * 2), (x + 3, 58 + q * 2), (x + 1, 70 + k + q * 2)], "#e8f0f4")
    s.el(62, 52 - q * 2, 75, 65 - q * 2, me).pol([(65, 62 - q * 2), (68, 76), (70, 62 - q * 2)], me).luz("#ffffff", (65, 55 - q * 2), (66, 54 - q * 2))
    s.el(27, 6, 51, 32, ou).pol([(25, 13), (30, 4), (39, 1), (48, 4), (53, 13)], "#eceff0").px("#d03a3a", (39, 4), (38, 5), (39, 5), (40, 5), (39, 6)).lin([(32, 17), (35, 16), (36, 17)], "#4a2a04", 2).lin([(42, 17), (44, 16), (47, 17)], "#4a2a04", 2)
    s.luz("#ff4a3a", (34, 18), (35, 18), (44, 18), (45, 18)).lin([(33, 25), (36, 27), (43, 27), (46, 25)], "#4a2a04", 1).lin([(39, 9), (41, 18), (38, 24), (41, 31)], me, 2)
    s.ret(24, 38, 32, 46, "#f8f0c0").px("#a83a3a", (26, 40), (27, 40), (28, 40), (29, 40), (26, 42), (28, 42), (30, 42), (26, 44), (27, 44)).lin([(20, 48), (20, 56)], "#5a3a2a", 2)
    s.px("#4aa88a", (22, 34), (55, 36), (30, 58), (50, 60), (28, 70), (50, 74))
    return s.fim()


DESENHO = {k: v for k, v in globals().items() if callable(v) and v.__module__ == __name__ and not k.startswith("_")}
