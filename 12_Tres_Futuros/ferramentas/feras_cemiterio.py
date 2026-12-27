"""
feras_cemiterio.py — mutantes, assombros e máquinas de Cemitério das Fadas, e os dois povos mutantes.

Mesmo contrato de feras_futuras.py: fn(q, v), com q = quadro (0 ou 1) e v = id da
variante, ou "". Os povos (geminado, rebrotado) recebem só o quadro.
"""
import math
from PIL import Image
from feras_futuras import _camada, _sobe, _curva, _flor, conviva as _conviva
from pixel import Sprite, tom

PELE, GARRA, PANO = "#84987a", "#2a2a22", "#e8e4dc"
OLHO = "#e8ffb0"


def _garra(s, x, y, d=1, r=4, cor=PELE):
    s.el(x - r, y - r, x + r, y + r, cor)
    for a in (-r + 1, 0, r - 1):
        s.pol([(x + a - 1, y + d * 2), (x + a + 1, y + d * 2), (x + a * 1.4, y + d * (r + 6))], GARRA)


def _cara(s, x, y, r=8, cor=PELE, olhos=True, boca=True, cabelo=None):
    """Cabeça de conviva, de frente. Tudo o que é mutante aqui ainda tem uma destas em algum lugar."""
    s.el(x - r, y - r, x + r, y + r, cor)
    if cabelo:
        s.pol([(x - r, y - 1), (x - r + 1, y - r), (x, y - r - 2), (x + r - 1, y - r), (x + r, y - 1), (x + r * .4, y - r * .5), (x - r * .4, y - r * .5)], cabelo)
    if boca:
        s.pol([(x - r * .55, y + r * .3), (x + r * .55, y + r * .3), (x + r * .35, y + r * .95), (x - r * .35, y + r * .95)], "#3a0c14", False)
        for k in (-.4, 0, .4):
            s.px("#f0ead0", (round(x + r * k), round(y + r * .4)), (round(x + r * k), round(y + r * .5)))
    if olhos:
        k = max(1, round(r * .28))
        for d in (-1, 1):
            s.el(x + d * r * .42 - k, y - r * .25 - k, x + d * r * .42 + k, y - r * .25 + k, "#1a1a14", False)
            s.luz(OLHO, (round(x + d * r * .42), round(y - r * .25)))


def conviva(q, v):
    if v not in ("conviva_farda", "conviva_fundo"):
        return _conviva(q, v)
    im = _conviva(q, "")
    s = Sprite(*im.size)
    if v == "conviva_farda":
        s.pol([(20, 24), (52, 24), (49, 47), (23, 47)], "#6a6e58").ret(24, 30, 32, 38, "#565a46").ret(39, 30, 47, 38, "#565a46").lin([(35, 25), (35, 46)], "#44483a", 2).px("#c0182a", (28, 41), (29, 41), (30, 42), (42, 43), (43, 43))
        s.pol([(20, 12), (23, 3), (36, 0), (49, 3), (52, 12), (55, 14), (17, 14)], "#5e6650").lin([(17, 14), (55, 14)], "#3e4436", 2).ret(33, 4, 39, 9, PANO)
        s.lin([(20, 46), (12, 62)], "#3a3430", 4, True).lin([(12, 62), (10, 68)], "#8a929a", 2)
    else:
        for x, y in ((22, 27), (48, 30), (30, 44), (44, 44), (12, 36), (60, 34), (26, 8)):
            s.el(x - 3, y - 3, x + 3, y + 3, "#d8d0bc").px("#6a6458", (x, y))
        for x, d in ((25, -1), (33, 1), (44, 1), (49, -1)):
            s.lin(_curva([(x, 5), (x + d * 4, 14), (x + d * 2, 24), (x + d * 6, 34 + q)], 6), "#3a7a5a", 3, True)
        s.lin([(30, 48), (24, 60)], "#3a7a5a", 3, True).luz("#a8e8ff", (16, 66), (56, 65), (20, 58), (52, 56))
    s.fim()
    return Image.alpha_composite(im, s.img)


def nogente(q, v):
    g = v == "nogente_praca"
    W, H, R = (186, 180, 56) if g else (124, 120, 36)
    s = _camada(W, H)
    cx, cy = W / 2, H / 2 + 2
    n = 15 if g else 9
    for i in range(n):                                                    # braços e pernas pra todo lado
        a = i * 2 * math.pi / n + .2 + q * .05
        L = R * (1.24 + .16 * (i % 3))
        k = _curva([(cx + math.cos(a) * R * .7, cy + math.sin(a) * R * .7), (cx + math.cos(a + .16) * L * .9, cy + math.sin(a + .16) * L * .9), (cx + math.cos(a - .06) * L, cy + math.sin(a - .06) * L)], 6)
        c = _camada(W, H).lin(k, tom(PELE, (-.1, .05, -.2)[i % 3]), 8 if g else 7, True)
        x, y = k[-1]
        c.el(x - 4, y - 4, x + 4, y + 4, PELE)
        for d in (-.5, 0, .5):
            c.lin([(x, y), (x + math.cos(a + d) * 8, y + math.sin(a + d) * 8)], GARRA, 2)
        _sobe(s, c)
    m = _camada(W, H).el(cx - R, cy - R, cx + R, cy + R, tom(PELE, -.12))
    cores = ("#3a4a6a", "#6a3a3a", "#5a5a3a", "#5a3a6a", "#7a6a4a", "#3a5a4a")
    for i in range(n + 3):                                                # retalhos das roupas de cada um
        a, r = i * 2.4, R * (.3 + .55 * ((i * 7) % 10) / 10)
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        m.pol([(x - 9, y - 5), (x + 7, y - 8), (x + 10, y + 5), (x - 4, y + 9)], cores[i % 6])
    _sobe(s, m)
    lugares = [(0, 0, 12)] + [(math.cos(i * math.pi / 3 + .3) * R * .62, math.sin(i * math.pi / 3 + .3) * R * .62, 9 - i % 2) for i in range(6)]
    if g:
        lugares = [(0, -4, 15)] + [(math.cos(i * .785 + .2) * R * .64, math.sin(i * .785 + .2) * R * .64, 11 - i % 3) for i in range(8)]
    for i, (x, y, r) in enumerate(lugares):
        c = _camada(W, H)
        _cara(c, cx + x, cy + y, r, tom(PELE, (.1, -.05, .02)[i % 3]), cabelo=(None, "#3a2c24", "#8a8a80", "#5a2a1a")[i % 4])
        _sobe(s, c)
    return s.img


def espiamuro(q, v):
    s = _camada(112, 132)
    c = _curva([(28, 92), (30, 70), (22, 50), (34, 28), (58, 14), (80, 18), (90, 32 + q)], 12)
    p = _camada(112, 132)
    for i, (x, y) in enumerate(c):
        r = 5.6 - 1.8 * i / len(c)
        p.el(x - r, y - r, x + r, y + r, PELE, i % 4 == 0)
    for i in range(6, len(c) - 4, 9):
        x, y = c[i]
        p.el(x - 5.6, y - 5.6, x + 5.6, y + 5.6, tom(PELE, .1)).lin([(x - 4, y + 1), (x + 4, y + 1)], tom(PELE, -.35))
    b = _camada(112, 132).pol([(18, 88), (40, 88), (44, 116), (14, 116)], "#6a5a7a").lin([(29, 90), (29, 114)], "#4a3e58").px("#e0c890", (31, 96), (31, 103), (31, 110)).ret(17, 114, 26, 126, "#8a7a98").ret(32, 114, 41, 126, "#8a7a98")
    b.el(10, 122, 27, 131, "#c86a7a").el(31, 122, 48, 131, "#c86a7a").el(9, 121, 16, 127, "#f0dce0").el(30, 121, 37, 127, "#f0dce0")
    b.lin([(19, 92), (10, 104), (14, 114)], "#6a5a7a", 6, True).lin([(40, 92), (50, 100), (56, 96)], "#6a5a7a", 6, True)
    _garra(b, 15, 116), _garra(b, 57, 94, -1, 3)
    _sobe(s, b), _sobe(s, p)
    m = _camada(112, 132)                                                 # o muro por cima do qual ele olha
    m.ret(60, 52, 110, 131, "#8a8078")
    for y in range(52, 131, 10):
        m.lin([(60, y), (110, y)], "#6a625c")
        for x in range(62 + (y // 10 % 2) * 7, 110, 14):
            m.lin([(x, y), (x, y + 10)], "#6a625c")
    m.ret(57, 48, 111, 54, "#a89c90").px("#5a8a4a", (70, 55), (71, 57), (71, 59), (100, 55), (99, 58))
    _sobe(s, m)
    h = _camada(112, 132)
    _cara(h, 93, 36 + q, 11, PELE, cabelo="#8a8a80")
    h.lin([(84, 32 + q), (90, 30 + q)], "#5a5a50", 2).lin([(97, 30 + q), (103, 32 + q)], "#5a5a50", 2)
    _sobe(s, h)
    _garra(s, 76, 51, 1, 3), _garra(s, 106, 51, 1, 3)
    return s.img


def salgado(q, v):
    e = v == "salgado_estatua"
    s = Sprite(88, 92)
    p, c, l = ("#c8ccd0", "#e8ecf0", "#ffffff") if not e else ("#a8a8a4", "#c4c4c0", "#d8d8d4")
    s.pol([(28, 56), (42, 56), (39, 86), (24, 86)], tom(p, -.12)).pol([(46, 56), (60, 56), (66, 86), (50, 86)], tom(p, -.16)).pol([(18, 84), (42, 84), (42, 91), (15, 91)], p).pol([(47, 84), (68, 84), (73, 91), (47, 91)], p)
    s.pol([(20, 28), (68, 28), (62, 60), (26, 60)], p)
    dy = -14 if e else 0
    s.lin([(23, 32), (11, 44), (12, 60)], p, 11, True).lin([(65, 32), (78, 42 + dy), (77, 58 + 2 * dy + q)], p, 11, True)
    _garra(s, 12, 63, 1, 5, c), _garra(s, 77, 61 + 2 * dy + q, 1 if not e else -1, 5, c)
    _cara(s, 44, 17, 13, p, olhos=not e)
    for x, y, h, d in ((24, 30, 15, -6), (32, 27, 12, -2), (56, 27, 13, 3), (66, 31, 16, 7), (35, 8, 6, -3), (44, 6, 5, 0), (53, 8, 6, 4), (14, 46, 9, -6), (75, 46 + dy, 9, 6), (30, 60, 8, -5), (60, 60, 8, 5)):
        s.pol([(x - 4, y), (x + 4, y), (x + d, y - h)], c).lin([(x, y - 1), (x + d, y - h + 1)], l)
    for x, y in ((34, 38), (50, 44), (40, 50), (55, 36), (30, 48), (30, 72), (57, 74)):
        s.pol([(x - 4, y), (x, y - 4), (x + 4, y), (x, y + 4)], c).px(l, (x, y - 2), (x - 1, y - 1))
    if e:
        s.lin([(38, 14), (42, 15)], "#6a6a66", 1).lin([(47, 15), (51, 14)], "#6a6a66", 1).pol([(62, 28), (70, 24), (74, 28), (68, 30)], "#5a4a3a").el(70, 20, 76, 26, "#5a4a3a").px("#e8a030", (77, 23))       # um pardal que confia
    else:
        s.pol([(30, 34), (42, 34), (38, 58), (28, 58)], "#5a4a4a", False, 120)
    s.luz(l, (24, 20), (66, 18), (12, 36), (80, 34), (46, 0 + 1))
    return s.fim()


def encharcado(q, v):
    s = Sprite(94, 96)
    a = "#6aa0a0"
    s.el(8, 84, 88, 95, "#4a7a8a", False, 170)
    s.ret(30, 78, 42, 90, tom(a, -.2)).ret(52, 78, 64, 90, tom(a, -.2)).el(26, 86, 44, 94, tom(a, -.1)).el(50, 86, 68, 94, tom(a, -.1))
    s.el(12, 28, 82, 86, a).el(18, 34, 76, 82, "#8ac4c0", False).el(22, 40, 72, 80, "#a8dcd4", False, 170)
    for x, y, c, d in ((34, 56, "#e8a040", 1), (58, 64, "#d85a4a", -1), (46, 72, "#e8d060", 1)):
        s.el(x - 6, y - 3, x + 6, y + 3, c).pol([(x - d * 5, y), (x - d * 11, y - 4), (x - d * 11, y + 4)], c).px("#101018", (x + d * 4, y - 1))
    s.lin(_curva([(26, 78), (30, 68), (25, 60), (29, 52)], 6), "#3a7a4a", 2).lin(_curva([(68, 78), (64, 70), (69, 62)], 6), "#3a7a4a", 2)
    s.lin([(17, 46), (6, 58), (8, 70 + q)], a, 9, True).lin([(77, 46), (88, 56), (86, 68 - q)], a, 9, True)
    _garra(s, 8, 73 + q, 1, 4, a), _garra(s, 86, 71 - q, 1, 4, a)
    _cara(s, 47, 20, 14, tom(a, .08), cabelo="#2a4a4a")
    s.pol([(40, 26), (54, 26), (57, 40), (52, 52), (44, 52), (38, 40)], "#c8f0f0", False, 200)
    s.luz("#ffffff", (26, 40), (27, 39), (28, 38), (25, 42), (72, 50), (44, 34), (50, 42)).luz("#d8ffff", (36, 46), (62, 44), (55, 54), (40, 64))
    s.pol([(30, 44), (47, 48), (64, 44), (62, 50), (47, 54), (32, 50)], "#4a5a7a", False, 90)
    return s.fim()


def gaioleiro(q, v):
    s = Sprite(98, 98)
    r = "#4a3a34"
    s.pol([(34, 66), (46, 66), (43, 92), (30, 92)], r).pol([(52, 66), (64, 66), (69, 92), (55, 92)], r).pol([(26, 90), (45, 90), (45, 97), (23, 97)], PELE).pol([(54, 90), (71, 90), (75, 97), (54, 97)], PELE)
    s.pol([(24, 28), (74, 28), (70, 70), (28, 70)], r).el(28, 30, 70, 68, "#140c10", False)
    for x, y, d in ((40, 44, 1), (57, 40, -1), (48, 56, 1), (61, 57, -1), (36, 58, 1)):
        s.el(x - 5, y - 4, x + 5, y + 4, "#2c343c").el(x + d * 4 - 3, y - 7, x + d * 4 + 3, y - 1, "#2c343c").pol([(x + d * 7, y - 5), (x + d * 12, y - 4), (x + d * 7, y - 2)], "#c89a3a").luz("#ff6a5a", (x + d * 5, y - 5))
    for i in range(5):                                                    # as costelas abriram pra fora e viraram grade
        for d in (-1, 1):
            y = 33 + i * 8
            s.lin(_curva([(49, y), (49 + d * 15, y - 2), (49 + d * 24, y + 5), (49 + d * 16, y + 8)], 6), "#e0d8c0", 2, False)
    s.lin([(49, 30), (49, 68)], "#e0d8c0", 3, True)
    s.lin([(26, 32), (10, 40), (5, 28 + q)], PELE, 9, True).lin([(72, 32), (88, 40), (93, 28 - q)], PELE, 9, True)
    _garra(s, 5, 25 + q, -1, 4), _garra(s, 93, 25 - q, -1, 4)
    _cara(s, 49, 16, 12, PELE, cabelo="#2a2a24")
    s.el(80, 4, 92, 12, "#2c343c").pol([(82, 6), (72, 0), (80, 11)], "#1c2228").pol([(90, 6), (97, 1), (92, 11)], "#1c2228").luz("#ff6a5a", (88, 7))
    return s.fim()


def aprendiz(q, v):
    s = Sprite(76, 94)
    p, t = "#8e9e88", "#3a3a44"
    s.pol([(28, 56), (37, 56), (35, 88), (26, 88)], tom(t, -.2)).pol([(41, 56), (50, 56), (53, 88), (44, 88)], tom(t, -.2)).ret(23, 87, 36, 92, "#2a1a14").ret(43, 87, 56, 92, "#2a1a14")
    s.pol([(24, 30), (54, 30), (51, 60), (27, 60)], t).pol([(34, 30), (44, 30), (39, 46)], "#d8d4c8", False).pol([(37, 33), (41, 33), (42, 46), (39, 50), (36, 46)], "#7a2a34", False)
    # uma mão segura o caderno, a outra o lápis: dedos finos, um a mais
    s.lin([(27, 34), (18, 46), (26, 54)], t, 7, True).lin([(51, 34), (62, 44), (56, 53 - q)], t, 7, True)
    s.pol([(18, 46), (38, 42), (42, 58), (22, 62)], "#e8dcc0").lin([(28, 44), (32, 60)], "#b8a888").lin([(21, 50), (27, 49)], "#4a4a4a").lin([(22, 53), (28, 52)], "#4a4a4a").pol([(33, 48), (39, 47), (40, 54), (34, 55)], "#4a4a4a", False).pol([(34, 49), (38, 48), (39, 53), (35, 54)], "#e8dcc0", False).px("#c0182a", (36, 51))
    s.el(21, 54, 29, 61, p).el(51, 48 - q, 59, 56 - q, p)
    for i in range(5):
        s.lin([(22 + i * 1.8, 60), (20 + i * 2.6, 68)], p, 1).lin([(52 + i * 1.4, 49 - q), (46 + i * 2.6, 42 - q)], p, 1)
    s.lin([(49, 56 - q), (43, 44 - q)], "#d8a83a", 2)
    _cara(s, 39, 17, 12, p, olhos=False, boca=False, cabelo="#3a2c24")
    s.el(30, 11, 37, 18, "#f4f4e8", False).el(41, 11, 48, 18, "#f4f4e8", False).ret(34, 14, 36, 16, "#3a5a2a", False).ret(45, 14, 47, 16, "#3a5a2a", False)          # os olhos já acompanham conversa
    s.lin([(35, 24), (44, 23)], "#3a0c14", 1).px("#f0ead0", (36, 25), (43, 24)).lin([(30, 9), (36, 8)], "#3a2c24", 1).lin([(42, 7), (48, 9)], "#3a2c24", 1)
    # a chave, na ponta do cordão
    s.lin([(58, 60), (62, 74)], "#8a7a5a").el(59, 73, 66, 80, "#d8b45a").fura(61, 75, 64, 78).lin([(63, 80), (63, 88)], "#d8b45a", 2).px("#d8b45a", (65, 85), (65, 87))
    return s.fim()


def matilha(q, v):
    s = _camada(144, 84)
    for i, (x, y, k, c) in enumerate(((84, 8, .8, "#7a8a86"), (4, 10, .8, "#8a8a7a"), (46, 22, 1.15, "#8a9a88"))):
        l = _camada(144, 84)
        P = lambda *pts: [(x + a * k, y + b * k) for a, b in pts]
        d = q * (1 if i % 2 else -1)
        for a, b in ((8, 40 + d), (15, 42), (34, 42), (41, 40 - d)):
            l.lin(P((a, 26), (a + (2 if a > 20 else -2), 36), (a, b + 8)), tom(c, -.15), round(6 * k), True)
        l.pol(P((4, 16), (22, 12), (42, 12), (46, 24), (38, 32), (10, 32), (2, 26)), c).lin(P((4, 20), (-6 if i != 1 else 0, 14), (-2, 6)), c, round(5 * k), True)
        for a in range(8, 40, 6):
            l.pol(P((a, 14), (a + 5, 13), (a + 1, 6)), tom(c, -.3))
        l.lin(P((16, 18), (15, 28)), tom(c, -.4)).lin(P((22, 18), (21, 29)), tom(c, -.4)).lin(P((28, 18), (27, 29)), tom(c, -.4))
        l.pol(P((36, 2), (50, 0), (58, 4), (58, 14), (48, 22), (38, 18)), c).pol(P((38, 4), (37, -7), (44, 1)), c).pol(P((47, 1), (51, -8), (54, 2)), c)
        l.pol(P((50, 6), (68, 1), (69, 6), (58, 10), (68, 15), (64, 19), (50, 16)), tom(c, .08)).pol(P((55, 9), (66, 6), (59, 10), (65, 14), (56, 14)), "#3a0c14", False)
        l.px("#f0ead0", *[(round(a), round(b)) for a, b in P((58, 8), (62, 7), (65, 6), (59, 13), (63, 14))]).luz(OLHO, *[(round(a), round(b)) for a, b in P((49, 6), (50, 6))]).px("#101018", (round(x + 69 * k), round(y + 3 * k)))
        l.lin(P((37, 16), (47, 20)), "#5e6650", 3, True).px("#f0f0e0", (round(x + 42 * k), round(y + 20 * k)))
        _sobe(s, l)
    return s.img


def fila(q, v):
    s = _camada(156, 78)
    roupas = ("#6a3a3a", "#3a4a6a", "#5a5a3a", "#5a3a6a", "#7a6a4a", "#3a5a4a", "#6a4a3a")
    s.ret(0, 72, 122, 77, "#8a8c90", False)
    for i in range(6, -1, -1):
        x = 12 + i * 17
        h = (0, 4, -3, 2, 6, -2, 1)[i]
        l = _camada(156, 78)
        l.pol([(x - 5, 52), (x + 5, 52), (x + 4, 72), (x - 4, 72)], tom(roupas[i], -.3)).pol([(x - 7, 28 + h), (x + 7, 28 + h), (x + 6, 54), (x - 6, 54)], roupas[i])
        l.lin([(x + 2, 32 + h), (x + 11, 32 + h + (q if i % 2 else 0)), (x + 17, 31 + h)], roupas[i], 4, True).el(x + 14, 28 + h, x + 20, 34 + h, PELE)
        l.el(x - 6, 13 + h, x + 6, 27 + h, PELE).pol([(x - 6, 20 + h), (x - 6, 13 + h), (x + 1, 11 + h), (x + 5, 15 + h), (x - 2, 17 + h)], ("#3a2c24", "#8a8a80", "#2a2a24", "#6a3a1a")[i % 4]).luz(OLHO, (x + 4, 19 + h)).px("#3a0c14", (x + 4, 23 + h), (x + 5, 23 + h))
        if i in (1, 4):
            l.pol([(x - 8, 12 + h), (x + 8, 12 + h), (x + 5, 7 + h), (x - 5, 7 + h)], roupas[(i + 3) % 7])
        _sobe(s, l)
    g = _camada(156, 78).ret(126, 6, 154, 77, "#7a5a3a").ret(129, 16, 151, 44, "#c8d0c8").ret(129, 16, 151, 44, "#4a5a5a", False, 150).ret(124, 46, 155, 51, "#a87a4a")
    for x in (133, 138, 143, 148):
        g.lin([(x, 16), (x, 44)], "#d8b45a")
    g.ret(131, 7, 149, 13, "#e8dcc0").lin([(133, 10), (147, 10)], "#8a2a2a", 2).el(127, 41, 132, 46, "#d8b45a")
    _sobe(s, g)
    return s.img


def corposeco(q, v):
    s = _camada(90, 104)
    t = _camada(90, 104).pol([(50, 0), (76, 0), (72, 40), (78, 80), (89, 103), (42, 103), (54, 78), (52, 40)], "#5a4636")
    for x in (57, 63, 69):
        t.lin(_curva([(x, 0), (x + 2, 30), (x - 2, 60), (x + 3, 100)], 6), "#3e3026")
    t.lin([(72, 20), (86, 8)], "#5a4636", 5, True).lin([(80, 13), (88, 18)], "#5a4636", 2, True)
    _sobe(s, t)
    c, p = _camada(90, 104), "#a88a66"
    c.lin([(36, 58), (22, 70), (40, 84), (60, 80)], p, 5, True).lin([(42, 58), (50, 74), (68, 70 + q)], p, 5, True)
    c.pol([(26, 30), (46, 28), (46, 60), (32, 62)], p)
    for y in range(34, 56, 5):
        c.lin([(28, y), (44, y - 1)], tom(p, -.4))
    c.lin([(44, 32), (58, 26), (70, 32)], p, 5, True).lin([(28, 32), (18, 44), (34, 50), (56, 48)], p, 5, True)
    for x, y in ((70, 32), (56, 48), (60, 80), (68, 70 + q)):             # unhas de raiz, enfiadas na casca
        for a in (-.6, 0, .6, 1.2):
            c.lin([(x, y), (x + math.cos(a) * 9, y + math.sin(a) * 9)], "#3e2a1c", 2)
    c.el(14, 8, 38, 32, p).el(18, 16, 24, 23, "#1a100c", False).el(28, 16, 34, 23, "#1a100c", False).luz("#ffd890", (21, 20), (31, 20)).pol([(20, 26), (32, 26), (29, 31), (23, 31)], "#1a100c", False).px("#e8dcc0", (22, 26), (25, 26), (28, 26), (31, 26))
    for a, b in (((18, 9), (10, 2)), ((24, 8), (22, 0)), ((31, 9), (36, 2)), ((36, 14), (44, 11))):
        c.lin([a, b], "#5a4636", 2)
    c.lin([(26, 30), (30, 52)], "#e0d8c0", 2).pol([(26, 50), (36, 50), (36, 60), (26, 60)], "#e0d8c0").lin([(28, 53), (34, 53)], "#6a5a4a").lin([(28, 56), (34, 56)], "#c0182a")                       # a placa com o nome errado, riscada
    _sobe(s, c)
    return s.img


def bradador(q, v):
    s = Sprite(104, 100)
    for i, (r, a) in enumerate(((44, 40), (37, 60), (30, 90))):
        s.el(52 - r, 45 - r * .9 + q, 52 + r, 44 + r * .9 + q, ("#b8c8d8", "#c8d8e4", "#d8e8f0")[i], False, a)
    for k in range(3):
        r = 34 + k * 7
        for b in (0, math.pi):
            s.lin([(52 + math.cos(b + t * .12 - .6) * r, 44 + math.sin(b + t * .12 - .6) * r * .9) for t in range(11)], "#e8f4ff", 2 - (k == 2))
    s.pol([(34, 34), (70, 34), (76, 70), (66, 98), (60, 84), (52, 99), (44, 84), (38, 98), (28, 70)], "#a8b8cc", True, 190)
    s.el(32, 8, 72, 66, "#d0dcea", True, 230).el(38, 20, 48, 32, "#1c2434", False).el(56, 20, 66, 32, "#1c2434", False)
    s.el(40, 36, 64, 64, "#1c2434", False).el(44, 41, 60, 60, "#4a1a2a", False).lin([(38, 17), (47, 20)], "#8a9ab0", 2).lin([(57, 20), (66, 17)], "#8a9ab0", 2)
    s.lin([(30, 46), (20, 40), (27, 30)], "#c0ccdc", 6, True).lin([(74, 46), (84, 40), (77, 30)], "#c0ccdc", 6, True)
    s.luz("#ffffff", (43, 26), (61, 26), (12, 16), (92, 20), (8, 60), (96, 64))
    return s.fim()


def cabriola(q, v):
    s = _camada(104, 112)
    n, p = "#3a2e34", "#5a4a4e"
    d = _camada(104, 112).ret(2, 6, 30, 111, "#7a5636").ret(6, 12, 26, 52, "#8e6844").ret(6, 60, 26, 104, "#8e6844").el(21, 56, 27, 62, "#d8b45a").lin([(2, 6), (2, 111)], "#3a2414", 3)
    _sobe(s, d)
    c = _camada(104, 112)
    for x, k in ((52, 0), (74, 1)):                                       # pernas de bode
        c.lin([(x, 66), (x + 7 - k * 2, 80), (x - 1 + k * 2, 94), (x + 2, 104)], n, 8, True).pol([(x - 3, 102), (x + 8, 102), (x + 10, 111), (x - 5, 111)], "#1a1418")
    c.pol([(46, 40), (80, 40), (84, 72), (64, 78), (42, 72)], n)
    for i in range(9):
        c.pol([(44 + i * 4.4, 70), (49 + i * 4.4, 70), (46 + i * 4.4, 80 + i % 3 * 2)], p)
    c.lin([(48, 44), (36, 50), (30, 44 - q)], n, 7, True).el(25, 38 - q, 33, 47 - q, p)                  # bate à porta
    for a in range(3):
        c.lin([(28 + a * 2, 40 - q), (24 + a * 2, 33 - q)], "#1a1418", 2)
    c.lin([(78, 44), (90, 56), (88, 70)], n, 7, True)
    for a in (-3, 0, 3):
        c.lin([(88, 70), (88 + a, 79)], "#1a1418", 2)
    c.lin(_curva([(54, 12), (44, 2), (34, 8), (36, 18)], 8), "#c8b48a", 5, True).lin(_curva([(74, 12), (84, 2), (94, 8), (92, 18)], 8), "#c8b48a", 5, True)
    c.pol([(46, 14), (82, 14), (86, 32), (74, 46), (54, 46), (42, 32)], p).pol([(44, 20), (32, 22), (44, 27)], p).pol([(84, 20), (96, 22), (84, 27)], p)
    c.el(50, 17, 58, 25, "#ffe08a", False).el(70, 17, 78, 25, "#ffe08a", False).ret(51, 20, 57, 22, "#1a1018", False).ret(71, 20, 77, 22, "#1a1018", False)
    c.pol([(41, 28), (52, 34), (64, 36), (76, 34), (87, 28), (82, 40), (64, 45), (46, 40)], "#4a0c18", False)       # a boca dá a volta na cabeça
    for i in range(9):
        x = 44 + i * 4.8
        y = 29.5 + 6 * math.sin(i / 8 * math.pi)
        c.pol([(x, y), (x + 4, y), (x + 2, y + 5)], "#f0ead0", False)
    c.pol([(60, 45), (68, 45), (66, 58), (62, 54)], "#c8b8a8")
    _sobe(s, c)
    return s.img


def lencol(q, v):
    s = _camada(134, 90)
    for x in (4, 128):
        s.lin([(x, 4), (x, 88)], "#6a5236", 4, True)
    s.lin(_curva([(4, 10), (40, 15), (94, 15), (128, 10)], 10), "#c8c0b0", 1)
    for i, (x, c, w) in enumerate(((12, "#dfe6ea", 30), (48, "#f2efe6", 36), (92, "#d6dfe0", 30))):
        l = _camada(134, 90)
        d = q * (1 if i % 2 else -1)
        l.pol([(x, 14), (x + w, 14), (x + w + 2 + d, 60), (x + w - 5, 84 + i % 2 * 3), (x + w * .6, 74), (x + w * .3 + d, 86), (x - 2 + d, 72)], c)
        for k in (.25, .5, .75):
            l.lin(_curva([(x + w * k, 18), (x + w * k + 3, 44), (x + w * k - 2 + d, 74)], 6), tom(c, -.16))
        for k in (3, w - 4):
            l.ret(x + k, 10, x + k + 3, 18, "#b8864a")
        _sobe(s, l)
        if i == 1:                                                       # alguém está enrolado neste
            for a, b, r in ((66, 34, 9), (56, 52, 5), (77, 50, 5)):
                s.el(a - r, b - r, a + r, b + r, tom(c, -.1)).el(a - r + 1, b - r, a + r - 2, b + r - 3, c, False)
            s.el(61, 30, 65, 35, tom(c, -.35), False).el(68, 30, 72, 35, tom(c, -.35), False).el(63, 37, 70, 42, tom(c, -.4), False)
            for a in range(4):
                s.lin([(53 + a * 2, 54), (51 + a * 2.6, 60)], tom(c, -.25)).lin([(75 + a * 2, 52), (75 + a * 2.6, 58)], tom(c, -.25))
    return s.img


def sentinela(q, v):
    s = _camada(112, 132)
    m, e = "#7a848c", "#4e565e"
    f = _camada(112, 132).pol([(56, 34), (0, 104), (0, 131), (44, 131)], "#ffe9a0", False, 70)
    s.img.alpha_composite(f.img)
    l = _camada(112, 132)
    for a, b, x in ((44, 30, 16), (56, 60, 58), (68, 88, 98)):
        l.lin([(a, 56), (b, 86), (x, 126)], e, 7, True).el(b - 5, 81, b + 5, 91, m).el(x - 8, 121, x + 8, 131, m)
    l.ret(34, 40, 78, 64, m).lin([(34, 52), (78, 52)], e, 2).ret(38, 44, 50, 49, "#e8dcc0").px("#c0182a", (41, 46), (42, 46), (44, 46), (46, 46), (47, 46))
    for x in range(38, 78, 8):
        l.px("#c8d0d8", (x, 61))
    l.ret(42, 14, 70, 40, tom(m, .1)).el(44, 17, 68, 37, e).el(47, 20, 65, 34, "#fff2b0", False).luz("#ffffff", (52, 24), (53, 24), (54, 25), (53, 23))
    l.lin([(56, 14), (56, 2)], e, 2).luz("#ff4a3a", (55, 1), (56, 1), (56, 2), (57, 1) if q else (55, 2))
    l.pol([(78, 44), (90, 40), (100, 34), (100, 62), (90, 56), (78, 54)], "#a8583a").el(97, 34, 103, 62, "#5a2a1a", False)                                  # o alto-falante
    l.ret(14, 44, 36, 50, e).ret(10, 43, 16, 51, "#2e343a").px("#ffffff", (8, 47), (5, 46), (3, 48), (6, 49))
    _sobe(s, l)
    return s.img


def ratorei(q, v):
    s = _camada(118, 92)
    cx, cy = 59, 50
    for i in range(9):
        a = i * 2 * math.pi / 9 + .15
        x, y = cx + math.cos(a) * 42, cy + math.sin(a) * 30 + (q if i % 2 else 0)
        t = _camada(118, 92).lin(_curva([(cx, cy), (cx + math.cos(a + .5) * 18, cy + math.sin(a + .5) * 14), (x, y)], 6), "#d8a0a0", 3, True)
        _sobe(s, t)
        c = ("#5a5048", "#7a6e64", "#3e3a3a", "#8a7a6a")[i % 4]
        r = _camada(118, 92)
        ux, uy = math.cos(a), math.sin(a) * .8
        r.el(x - 10, y - 7, x + 10, y + 7, c).el(x + ux * 9 - 6, y + uy * 9 - 5, x + ux * 9 + 6, y + uy * 9 + 5, c)
        hx, hy = x + ux * 9, y + uy * 9
        r.el(hx - uy * 5 - 2, hy + ux * 5 - 4, hx - uy * 5 + 2, hy + ux * 5, "#d8a0a0").el(hx + uy * 5 - 2, hy - ux * 5 - 4, hx + uy * 5 + 2, hy - ux * 5, "#d8a0a0")
        r.luz("#ffd84a", (round(hx + ux * 2 - 2), round(hy - 1)), (round(hx + ux * 2 + 2), round(hy - 1))).px("#f0a0a8", (round(hx + ux * 6), round(hy + uy * 6)))
        _sobe(s, r)
    n = _camada(118, 92)
    for a in range(6):
        n.lin(_curva([(cx - 9, cy - 5 + a * 2), (cx, cy + 6 - a * 2), (cx + 9, cy - 5 + a * 2)], 6), ("#d8a0a0", "#c08888")[a % 2], 3, True)
    n.pol([(cx - 10, cy - 4), (cx - 11, cy - 17), (cx - 5, cy - 10), (cx, cy - 20), (cx + 5, cy - 10), (cx + 11, cy - 17), (cx + 10, cy - 4)], "#d8b45a").luz("#ffffff", (cx - 6, cy - 7), (cx, cy - 15)).px("#c0182a", (cx, cy - 7), (cx + 1, cy - 7)).px("#3a7ac0", (cx - 5, cy - 7), (cx + 6, cy - 7))
    _sobe(s, n)
    return s.img


def manequim(q, v):
    s = _camada(122, 100)
    s.ret(1, 2, 121, 99, "#2e3440", False, 235)
    for i, (x, dy, pose, r) in enumerate(((24, 6, 0, "#7a2a4a"), (96, 4, 1, "#3a5a6a"), (60, 0, 2, "#c8a050"))):
        l, c = _camada(122, 100), ("#d8c4b0", "#c8b8a8", "#e4d4c0")[i]
        y = 14 + dy
        l.lin([(x - 4, y + 48), (x - 6, y + 76)], c, 6, True).lin([(x + 4, y + 48), (x + (12 if pose == 2 else 6), y + 76 - (4 if pose == 2 else 0))], c, 6, True)
        l.pol([(x - 11, y + 16), (x + 11, y + 16), (x + 8, y + 34), (x + 15, y + 58), (x - 15, y + 58), (x - 8, y + 34)], r).lin([(x - 8, y + 34), (x + 8, y + 34)], tom(r, -.4))
        b = {0: ([(x - 10, y + 18), (x - 18, y + 32), (x - 12, y + 44)], [(x + 10, y + 18), (x + 18, y + 30), (x + 14, y + 42)]), 1: ([(x - 10, y + 18), (x - 20, y + 10), (x - 18, y - 4 + q)], [(x + 10, y + 18), (x + 17, y + 32), (x + 12, y + 44)]), 2: ([(x - 10, y + 18), (x - 20, y + 26), (x - 26, y + 16)], [(x + 10, y + 18), (x + 22, y + 24), (x + 28, y + 34)])}[pose]
        for t in b:
            l.lin(t, c, 5, True)
            l.el(t[1][0] - 3, t[1][1] - 3, t[1][0] + 3, t[1][1] + 3, tom(c, -.15))
        l.ret(x - 3, y + 9, x + 3, y + 17, c).el(x - 8, y - 9, x + 8, y + 11, c).lin([(x - 5, y), (x - 2, y)], tom(c, -.3)).lin([(x + 2, y), (x + 5, y)], tom(c, -.3)).lin([(x - 2, y + 6), (x + 2, y + 6)], "#a85a5a")
        if pose == 2:
            l.pol([(x - 10, y - 5), (x + 10, y - 5), (x + 6, y - 13), (x - 6, y - 13)], "#5a2a3a").lin([(x - 13, y - 5), (x + 13, y - 5)], "#5a2a3a", 2).ret(x - 5, y - 1, x - 2, y + 1, "#1a1418", False).ret(x + 2, y - 1, x + 5, y + 1, "#1a1418", False)      # só este já tem olhos
        _sobe(s, l)
    g = _camada(122, 100).lin([(1, 1), (121, 1), (121, 98), (1, 98), (1, 1)], "#8a6a3e", 4, True)
    s.img.alpha_composite(g.fim())
    s.lin([(14, 8), (4, 26)], "#c8d8e4").lin([(20, 8), (4, 38)], "#c8d8e4").lin([(116, 70), (106, 92)], "#c8d8e4")
    return s.img


# ------------------------------------------------------------ os dois povos mutantes
def geminado(q=0):
    """Dois rostos, quatro braços de tamanhos diferentes e uma discussão em andamento."""
    s = Sprite(56, 62)
    a, b, ra, rb = "#a8ac90", "#c09a80", "#5a4a6a", "#4a6a5a"
    s.ret(17, 47, 25, 58, "#3a3444").ret(31, 47, 39, 58, "#34443e").ret(15, 56, 26, 61, "#2a1c18").ret(31, 56, 42, 61, "#2a1c18")
    s.pol([(13, 28), (28, 26), (28, 49), (14, 49)], ra).pol([(28, 26), (43, 28), (42, 49), (28, 49)], rb).lin([(28, 27), (28, 48)], "#c0182a", 1).px("#c0182a", (26, 32), (30, 35), (26, 39), (30, 43))
    s.lin([(15, 31), (8, 38), (10, 46)], ra, 5, True).el(7, 44, 14, 50, a).lin([(17, 36), (24, 42)], ra, 4, True).el(22, 39, 28, 45, a)
    s.lin([(41, 31), (49, 34), (50, 25 - q)], rb, 6, True).el(46, 19 - q, 54, 26 - q, b).lin([(40, 38), (45, 46)], rb, 3, True).el(43, 44, 48, 49, b)
    s.lin([(50, 21 - q), (50, 15 - q)], b, 2)                                                        # um deles está explicando
    s.el(11, 8, 28, 27, a).el(28, 6, 45, 25, b).pol([(11, 17), (12, 8), (20, 5), (28, 9), (22, 12), (15, 12)], "#3a2c34").pol([(28, 9), (34, 3), (44, 6), (46, 16), (42, 11), (34, 10)], "#8a4a24")
    s.px("#1a1a1a", (16, 17), (17, 17), (22, 17), (23, 17), (33, 15), (34, 15), (39, 15), (40, 15)).lin([(16, 22), (22, 23)], "#5a2a2a").el(34, 18, 39, 23, "#4a1a1a", False).lin([(15, 14), (18, 15)], "#3a2c34").lin([(21, 15), (24, 14)], "#3a2c34").px("#f0ead0", (17, 23), (36, 19))
    return s.fim()


def rebrotado(q=0):
    s = Sprite(52, 64)
    p, m = "#a89a7e", "#5a7a42"
    s.ret(16, 48, 23, 60, "#4a4236").ret(29, 48, 36, 60, "#4a4236").ret(13, 58, 24, 63, "#3a2a1e").pol([(29, 57), (37, 57), (42, 63), (36, 61), (32, 63), (27, 62)], "#6a4a2e")
    s.pol([(14, 29), (38, 29), (36, 51), (16, 51)], "#7a6248").pol([(20, 30), (33, 29), (34, 44), (27, 49), (20, 42)], m)
    for x, y, r, c in ((23, 35, 4, "#d8b88a"), (30, 39, 5, "#c86a4a"), (24, 43, 3, "#e8d8b8")):
        s.el(x - r, y - r * .7, x + r, y + r * .5, c).lin([(x - r + 1, y + 1), (x + r - 1, y + 1)], tom(c, -.3))
    s.lin([(16, 32), (9, 41), (12, 49)], "#7a6248", 5, True).el(8, 46, 15, 53, p)
    s.lin(_curva([(37, 32), (45, 38), (43, 47 + q)], 6), "#6a4a2e", 5, True)                                    # este braço nasceu de novo, de galho
    for a, b in (((43, 47 + q), (39, 55 + q)), ((43, 47 + q), (44, 56 + q)), ((43, 47 + q), (49, 53 + q)), ((44, 38), (51, 33))):
        s.lin([a, b], "#6a4a2e", 2)
    s.pol([(49, 34), (51, 27), (46, 30)], "#7aa84a")
    s.el(16, 10, 36, 30, p).pol([(16, 19), (17, 10), (26, 6), (36, 11), (37, 20), (31, 13), (22, 14)], m).el(12, 15, 18, 20, "#c8a878").el(35, 17, 41, 22, "#c8a878")
    for x, y, k in ((19, 8, 6), (26, 6, 8), (33, 8, 5)):
        s.lin([(x, y), (x + (x - 26) * .3, y - k)], "#4a6a32", 2)
    _flor(s, 26, 2, "#f4e0a0"), _flor(s, 16, 3, "#f4a0b4")
    s.px("#1a1a1a", (22, 20), (23, 20)).el(28, 18, 33, 23, "#d8e8a0").px("#3a5a1a", (30, 20), (31, 20)).lin([(23, 26), (30, 26)], "#5a3a2a").px("#d8c8a8", (20, 24), (32, 25))
    return s.fim()


POVOS = {"geminado": geminado, "rebrotado": rebrotado}
DESENHO = {k: v for k, v in globals().items() if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_") and k not in POVOS}
