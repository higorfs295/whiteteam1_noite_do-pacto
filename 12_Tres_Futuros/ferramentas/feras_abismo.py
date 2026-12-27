"""
feras_abismo.py — os papa-tripas e tudo o que saiu debaixo da Raiz em Inferno Abissal.

Mesmo contrato de feras_futuras.py: fn(q, v), com q = quadro (0 ou 1) e v = id da
variante, ou "". O horror fica na forma: nenhuma figura mostra ferida nem órgão.
"""
import math
from feras_futuras import _camada, _sobe, _curva
from feras_secretas import _poe, escorpiaomagma as _escorpiao, quatrofomes as _quatro, brasapenada as _brasa
from pixel import Sprite, tom


def escorpiaomagma(q, v):
    return _escorpiao(q, "")


def quatrofomes(q, v):
    return _quatro(q, "")


def brasapenada(q, v):
    return _brasa(q, "")


def _braco(w, h, pts, pele, r0=4.5, r1=2.8, palma=6, dedos=None, olho=False, ang=None):
    """Braço comprido demais: tubo com juntas, punho fino e mão de dedos longos. ang = pra onde a mão aponta."""
    s = _camada(w, h)
    c = _curva(pts, 18)
    n = len(c)
    for i, (x, y) in enumerate(c):
        k = i / n
        r = r0 + (r1 - r0) * k + 1.3 * max(0, 1 - abs(k - .5) * 14)       # o cotovelo é um nó
        s.el(x - r, y - r, x + r, y + r, pele, False)
    for i, (x, y) in enumerate(c):
        k = i / n
        r = r0 + (r1 - r0) * k
        s.el(x - r, y - r, x + r * .1, y + r * .1, tom(pele, .22), False)
        if i % 9 == 4:
            s.lin([(x - r * .5, y + r * .7), (x + r * .7, y + r * .1)], tom(pele, -.3))
    (x, y), (xa, ya) = c[-1], c[-6]
    a = ang if ang is not None else math.atan2(y - ya, x - xa)
    px, py = x + math.cos(a) * palma * .6, y + math.sin(a) * palma * .6
    for i, d in enumerate(dedos or (-.95, -.45, 0, .45, .95)):
        L = palma * (2.5 - abs(d) * .5)
        mx, my = px + math.cos(a + d) * L * .6, py + math.sin(a + d) * L * .6
        fx, fy = mx + math.cos(a + d * .45) * L * .55, my + math.sin(a + d * .45) * L * .55
        s.lin([(px, py), (mx, my)], pele, 3, True).lin([(mx, my), (fx, fy)], tom(pele, .1), 2).px("#2a1218", (round(fx), round(fy)))
        if olho:
            s.el(fx - 2, fy - 2, fx + 2, fy + 2, "#f8f0dc", False).px("#c01a2a", (round(fx), round(fy)), (round(fx) + 1, round(fy)))
    s.el(px - palma * .75, py - palma * .75, px + palma * .75, py + palma * .75, pele)
    return s


def papatripas(q, v):
    """Cinco braços, nenhuma perna. O do alto da cabeça tem um olho em cada dedo."""
    sarg, mar = v == "papatripas_sargento", v == "papatripas_marechal"
    w, h, d = 190, 190, 28                  # d = espaço em cima, pro braço da cabeça
    s = _camada(w, h + d)
    pele = "#8c5a66" if sarg else "#7c3440" if mar else "#b08a86"
    esc = tom(pele, -.22)
    # os de trás, que sustentam: joelho alto, mão espalmada no chão
    _sobe(s, _braco(w, h, [(84, 104), (56, 74), (22, 92), (14, 164)], esc, 5, 3.4, 7, ang=2.2), 0, d)
    _sobe(s, _braco(w, h, [(106, 104), (134, 70), (168, 90), (178, 164 - q)], esc, 5, 3.4, 7, ang=.9), 0, d)
    # o da cabeça, que enxerga
    _sobe(s, _braco(w, h + d, [(95, 74 + d), (90, 50 + d), (106, 30 + d), (96 + q * 2, 16 + d)], pele, 5, 3.2, 7, olho=True, ang=-1.3))
    # corpo: um saco liso, que acaba em nada
    c = _camada(w, h)
    c.pol([(78, 84), (112, 84), (120, 112), (112, 138), (100, 150), (92, 150), (78, 138), (70, 112)], pele).el(74, 118, 116, 146, tom(pele, -.08))
    for y in (96, 104, 112):
        c.lin([(80, y), (94, y + 4), (110, y)], tom(pele, -.3))
    c.el(72, 62, 118, 100, pele)
    # a boca ocupa a cara
    c.pol([(75, 80), (84, 76), (95, 78), (106, 76), (115, 80), (111, 94), (95, 99), (79, 94)], "#2a0a12", False)
    for x in range(78, 113, 5):
        c.pol([(x, 77), (x + 4, 77), (x + 2, 83)], "#f2e8d2", False).pol([(x, 96), (x + 4, 96), (x + 2, 90)], "#e0d2b8", False)
    c.px(tom(pele, -.5), (88, 70), (89, 70), (101, 70), (102, 70))                      # onde ficariam os olhos
    if sarg or mar:
        c.pol([(80, 98), (110, 98), (114, 124), (95, 134), (76, 124)], "#f4f0e8").lin([(84, 102), (95, 122), (106, 102)], "#c8c0b4").px("#a8323a", (90, 114), (91, 115), (102, 108))
    if mar:
        for i, k in enumerate(("#e8c050", "#c8d0d8", "#d8803a", "#e8c050", "#c8d0d8")):
            c.lin([(76 + i * 9, 126 + abs(i - 2) * -2), (76 + i * 9, 132)], "#8a2430", 2).el(73 + i * 9, 131, 79 + i * 9, 137, k)
        c.pol([(70, 68), (76, 56), (114, 56), (120, 68)], "#2a1420").lin([(70, 68), (120, 68)], "#e8c050", 2)
    _sobe(s, c, 0, d)
    # os da frente, que pegam
    _sobe(s, _braco(w, h, [(76, 110), (46, 118), (38, 146), (56, 172 - q)], pele, 5, 3.2, 7, ang=1.0), 0, d)
    _sobe(s, _braco(w, h, [(114, 110), (142, 112), (152, 134), (134, 160 + q)], pele, 5, 3.2, 7, ang=2.4), 0, d)
    if sarg or mar:
        g = _camada(w, h).lin([(130, 166), (136, 184)], "#d8dce0", 2)
        for k in (-3, 0, 3):
            g.lin([(136 + k * .4, 180), (138 + k, 188)], "#d8dce0", 1)
        _sobe(s, g, 0, d)
    return s.img


def jejuador(q=0):
    """Um papa-tripas em miniatura, com a boca amarrada. Povo jogável: por isso cabe na página dos outros."""
    s = _camada(60, 62)
    p, e = "#a8928c", "#8a7672"
    for pts, k, a in (([(27, 34), (16, 24), (7, 34), (5, 53)], e, 2.0), ([(33, 34), (44, 24), (53, 34), (55, 53)], e, 1.1), ([(30, 22), (29, 14), (33, 10)], p, -1.2)):
        _sobe(s, _braco(60, 62, pts, k, 2.4, 1.6, 2.6, ang=a, olho=a < 0))
    c = _camada(60, 62).pol([(23, 29), (37, 29), (40, 40), (35, 50), (25, 50), (20, 40)], "#5a6a62").lin([(30, 31), (30, 49)], "#3a463e").el(20, 17, 40, 33, p)
    c.pol([(20, 23), (40, 23), (40, 29), (20, 29)], "#e8dcc4").lin([(22, 26), (38, 26)], "#c0b094").pol([(39, 24), (47, 22), (45, 27), (48, 31), (39, 28)], "#e8dcc4")
    c.px("#8a5a3a", *[(43 + i % 2, 23 + i * 2) for i in range(4)]).px(tom(p, -.5), (26, 21), (27, 21), (33, 21), (34, 21))
    _sobe(s, c)
    for pts, a in (([(22, 36), (13, 39), (15, 48)], 1.2), ([(38, 36), (47, 39), (45, 47)], 1.9)):
        _sobe(s, _braco(60, 62, pts, p, 2.4, 1.6, 2.6, ang=a))
    return s.img


def pupila(q, v):
    s = Sprite(56, 96)
    for i in range(7):
        s.lin(_curva([(28 + i % 3 - 1, 0), (24 + (i * 5) % 9, 18), (32 - (i * 3) % 7, 34), (28 + (i - 3) * 3, 48)], 8), "#a83a44" if i % 2 else "#7a2430", 2)
    s.el(4, 42, 52, 90, "#f2ead8")
    for a in range(0, 360, 24):
        r = math.radians(a)
        s.lin([(28 + math.cos(r) * 22, 66 + math.sin(r) * 22), (28 + math.cos(r + .12) * 15, 66 + math.sin(r + .12) * 15)], "#d06a62")
    s.el(14, 52, 42, 80, "#c8601e").el(17, 55, 39, 77, "#f0a030", False)
    for a in range(0, 360, 20):
        r = math.radians(a)
        s.lin([(28 + math.cos(r) * 11, 66 + math.sin(r) * 11), (28 + math.cos(r) * 7, 66 + math.sin(r) * 7)], "#8a3210")
    s.pol([(28, 55), (31 + q, 66), (28, 77), (25 - q, 66)], "#12060a", False).luz("#ffffff", (21, 58), (22, 58), (21, 59), (22, 59), (34, 73))
    return s.fim()


def _rosto(s, x, y, pele, r=4, boca=True):
    s.el(x - r, y - r, x + r, y + r, pele).px("#1a0c10", (x - 2, y - 1), (x + 2, y - 1))
    if boca:
        s.px("#3a1418", (x - 1, y + 2), (x, y + 2), (x + 1, y + 2))
    return s


def cavalogente(q, v):
    """Montaria: gente trançada até dar quatro patas. Cada pata acaba em duas mãos dadas."""
    s = Sprite(104, 86)
    ps = ("#c09a84", "#a87a68", "#8a6a62", "#d0b09a")
    for x, d, k in ((26, -3, 2), (72, 4, 2), (34, 2, 0), (80, -2, 1)):
        s.lin([(x, 50), (x + d, 64), (x + d * .4, 78 - (q if d > 0 else 0))], ps[k], 7, True).el(x - 5 + d * .4, 75, x + 5 + d * .4, 83, tom(ps[k], .1))
        s.lin([(x - 3, 78), (x + 3, 82)], tom(ps[k], -.4)).lin([(x - 3, 82), (x + 3, 78)], tom(ps[k], -.4))
    s.el(18, 26, 88, 58, ps[1])
    for i in range(6):                                                   # braços que abraçam o corpo inteiro
        x = 24 + i * 11
        s.lin(_curva([(x, 30), (x + 7, 42), (x + 2, 55)], 8), ps[(i * 3) % 4], 6, True).el(x - 1, 51, x + 7, 58, ps[(i * 3) % 4])
    s.pol([(74, 34), (84, 12), (94, 8), (98, 18), (90, 42)], ps[0]).lin(_curva([(80, 30), (88, 24), (90, 12)], 8), ps[2], 4, True)
    _rosto(s, 92, 12, ps[3], 7)
    s.lin([(88, 17), (98, 19)], "#3a1a1a", 2).lin([(90, 18), (62, 30)], "#2a1a1a", 1)
    _rosto(s, 40, 40, ps[3]); _rosto(s, 62, 46, ps[0], 4, False); s.lin([(59, 45), (61, 45)], "#1a0c10").lin([(63, 45), (65, 45)], "#1a0c10")
    s.pol([(44, 24), (66, 24), (68, 34), (42, 34)], "#5a1a22").lin([(43, 24), (43, 18)], "#8a3a2a", 3).lin([(67, 25), (68, 19)], "#8a3a2a", 3).lin([(55, 34), (56, 52)], "#2a1a1a", 2)
    s.lin([(18, 38), (8, 44 + q), (6, 58)], "#3a2420", 4, True)
    return s.fim()


def dentinhos(q, v):
    s = Sprite(76, 52)
    s.el(4, 38, 72, 50, "#3a1a20", False, 120)
    pos = [((i * 37 + 11) % 62 + 6, 44 - ((i * 23) % 30) * (1 - abs(((i * 37 + 11) % 62) - 31) / 40)) for i in range(34)]
    for i, (x, y) in enumerate(sorted(pos, key=lambda p: p[1])):
        c = ("#f6efdc", "#e8dcc0", "#d8c49a", "#f0e2c8")[i % 4]
        x, y = round(x), round(y) + (q if i % 2 else 0)
        s.lin([(x - 1, y + 4), (x - 3, y + 8)], "#5a2a2a").lin([(x + 3, y + 4), (x + 5, y + 8)], "#5a2a2a")
        s.pol([(x - 2, y - 2), (x, y - 4), (x + 1, y - 2), (x + 3, y - 4), (x + 5, y - 2), (x + 4, y + 5), (x + 2, y + 2), (x, y + 5)], c)
        if i % 5 == 0:
            s.luz("#ff5a3a", (x, y), (x + 3, y))
    s.pol([(50, 8), (54, 3), (58, 7), (62, 3), (66, 8), (64, 20), (59, 14), (54, 20)], "#e8c050").luz("#ff5a3a", (56, 10), (61, 10))
    return s.fim()


def lesmafogo(q, v):
    s = Sprite(56, 38)
    s.pol([(0, 34), (52, 34), (54, 36), (0, 36)], "#ff9a2a", False).luz("#ffe08a", *[(i * 5 % 40, 35) for i in range(8)])
    s.pol(_curva([(4, 34), (12, 28), (24, 22 - q), (36, 22), (46, 14), (52, 16), (54, 24), (48, 34)], 8), "#ff8a2e").pol(_curva([(12, 32), (24, 26 - q), (38, 26), (46, 20), (48, 30)], 8), "#ffc862", False)
    s.lin([(48, 15), (46, 6 - q)], "#ff8a2e", 2, True).lin([(52, 16), (54, 8 + q)], "#ff8a2e", 2, True).luz("#ffffff", (46, 5 - q), (54, 7 + q), (28, 25), (29, 25), (40, 24))
    s.luz("#fff0b0", (18, 29), (24, 28), (34, 29), (44, 24))
    return s.fim()


def toco(q, v):
    s = Sprite(60, 54)
    m = "#6a4a34"
    for a, b, c in ((14, 4, 50), (24, 18, 53), (36, 42, 53), (46, 56, 50)):
        s.lin(_curva([(a, 38), ((a + b) / 2, 44), (b, c)], 6), m, 6, True)
    s.pol([(12, 14), (48, 14), (50, 42), (10, 42)], m)
    for x in (17, 25, 33, 42):
        s.lin([(x, 26), (x - 1 + x % 3, 40)], tom(m, -.35))
    s.el(9, 4, 51, 24, "#c88a78").el(14, 7, 46, 21, "#a04a4e", False).el(20, 9, 40, 19, "#6a1a26", False).el(26, 11, 34, 17, "#2a0810", False)
    for i in range(16):
        r = i * math.pi / 8
        x, y = 30 + math.cos(r) * 17, 14 + math.sin(r) * 7.4
        s.pol([(x - 1.5, y - 1), (x + 1.5, y - 1), (30 + math.cos(r) * 13, 14 + math.sin(r) * (5 + q))], "#f4e8cc", False)
    s.lin([(10, 30), (4, 24), (3, 18)], tom(m, .1), 3, True).px("#6aa04a", (2, 17), (4, 16), (3, 15), (5, 18))
    return s.fim()


def figueira(q, v):
    """Raiz à mostra, galho que desce em corda, fruto que abre o olho."""
    anda = v == "figueira_andeja"
    s = Sprite(132, 132)
    m = "#4a3836" if not anda else "#5a3a34"
    raizes = ((52, 14, 126), (58, 36, 128), (66, 58, 129), (72, 84, 128), (78, 104, 127), (80, 122, 124))
    for i, (a, b, y) in enumerate(raizes):
        alto = 104 - (14 if anda and i % 2 == q else 0)
        s.lin(_curva([(a, 92), ((a + b) / 2, alto), (b, y - (6 if anda and i % 2 == q else 0))], 8), m, 6, True)
    s.pol([(50, 100), (54, 70), (48, 48), (60, 52), (68, 40), (74, 54), (86, 46), (80, 72), (84, 100)], m)
    for x in (56, 63, 70, 77):
        s.lin([(x, 58), (x + 2, 78), (x - 1, 98)], tom(m, -.4))
    for x0, y0, x1, y1 in ((56, 52, 14, 34), (60, 50, 36, 16), (68, 44, 66, 10), (76, 52, 98, 14), (80, 54, 120, 32)):
        s.lin(_curva([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 8), (x1, y1)], 8), m, 5, True)
    for x, y, r in ((16, 30, 14), (38, 16, 15), (66, 11, 14), (96, 14, 15), (118, 30, 13), (54, 26, 12), (84, 24, 12)):
        s.el(x - r, y - r * .7, x + r, y + r * .7, "#2e4a34" if not anda else "#5a4a2a")
        s.px("#4a7050" if not anda else "#8a7040", *[(x - r + 4 + (k * 7) % int(r * 1.6), y - 4 + (k * 5) % 9) for k in range(7)])
    for i, (x, y) in enumerate(((12, 62), (30, 52), (44, 66), (92, 62), (106, 52), (122, 66))):
        y += q if i % 2 else 0
        s.lin([(x, 34), (x, y)], "#8a7a5a", 1)
        c = ("#8a3a5a", "#a04a4a", "#7a4a7a")[i % 3]
        s.el(x - 7, y, x + 7, y + 16, c).pol([(x - 3, y + 1), (x, y - 3), (x + 3, y + 1)], "#4a6a3a")
        if i % 2 == 0:
            s.el(x - 5, y + 5, x - 1, y + 9, "#fff4dc", False).el(x + 1, y + 5, x + 5, y + 9, "#fff4dc", False).px("#1a0c10", (x - 3, y + 7), (x + 3, y + 7), (x - 1, y + 12), (x, y + 12), (x + 1, y + 12))
        else:
            s.lin([(x - 5, y + 7), (x - 2, y + 7)], "#2a0c18").lin([(x + 2, y + 7), (x + 5, y + 7)], "#2a0c18").px("#2a0c18", (x, y + 12))
    s.luz("#ff7a3a", (64, 74), (65, 74), (72, 74), (73, 74), (66, 84), (68, 85), (70, 84))
    return s.fim()


def cardume(q, v):
    if v == "cardume_lanterneiro":
        s = Sprite(120, 92)
        p = "#3a3a52"
        s.pol([(22, 46), (4, 26), (8, 46), (2, 68)], tom(p, -.1)).pol([(48, 20), (62, 4), (76, 20)], tom(p, -.15)).pol([(40, 74), (56, 90), (66, 74)], tom(p, -.15))
        s.el(16, 16, 106, 80, p).pol([(58, 44), (108, 26), (114, 48), (106, 74), (60, 58)], "#1a0a14", False)
        for i in range(8):
            s.pol([(62 + i * 6, 43 - i * 2), (67 + i * 6, 41 - i * 2), (66 + i * 6, 54 - i * .8 + i % 2 * 4)], "#e8f0e0").pol([(62 + i * 6, 59 + i * 1.8), (67 + i * 6, 61 + i * 1.8), (66 + i * 6, 50 + i * 1.2)], "#d0dccc")
        s.el(62, 22, 76, 36, "#d8e8e0").el(67, 26, 73, 32, "#101018", False)
        s.lin(_curva([(60, 18), (76, 2), (102, 2), (112, 16 + q)], 10), p, 3, True).ret(104, 14 + q, 118, 30 + q, "#8a5a2a").ret(106, 16 + q, 116, 28 + q, "#ffd070", False).lin([(111, 16 + q), (111, 28 + q)], "#8a5a2a").lin([(106, 22 + q), (116, 22 + q)], "#8a5a2a")
        s.luz("#fff4c0", (108, 18 + q), (109, 19 + q), (113, 25 + q))
        for x in (26, 34, 42):
            s.lin([(x, 34), (x + 5, 48), (x, 62)], tom(p, -.35), 2)
        return s.fim()
    s = Sprite(100, 60)
    for i in range(13):
        x, y = 8 + (i * 31) % 74, 6 + (i * 17) % 44
        y += q * (1 if i % 2 else -1)
        c = ("#e8e4d4", "#cfd4cc", "#f2eedf")[i % 3]
        s.lin([(x, y + 4), (x + 12, y + 4)], c, 1)
        for k in (2, 5, 8):
            s.lin([(x + k, y + 1), (x + k + 1, y + 7)], c, 1)
        s.pol([(x + 11, y), (x + 18, y + 3), (x + 17, y + 6), (x + 11, y + 8)], c).pol([(x, y + 4), (x - 5, y), (x - 5, y + 8)], c).luz("#ff8a3a", (x + 14, y + 3))
    return s.fim()


def peixepaleto(q, v):
    s = Sprite(56, 84)
    p, r = "#6a8e92", "#4a3a42"
    s.lin([(24, 68), (23, 80)], "#2e2630", 5, True).lin([(34, 68), (35, 80 - q)], "#2e2630", 5, True).pol([(18, 79), (27, 79), (27, 83), (15, 83)], "#1a1418").pol([(32, 79 - q), (39, 79 - q), (43, 83 - q), (32, 83 - q)], "#1a1418")
    s.pol([(14, 40), (44, 40), (46, 70), (12, 70)], r).pol([(24, 40), (34, 40), (30, 60)], "#e8e0d0", False).pol([(28, 42), (31, 42), (32, 56), (29, 59), (27, 55)], "#c0402a", False).lin([(22, 40), (28, 60)], tom(r, -.4)).lin([(36, 40), (31, 60)], tom(r, -.4)).px("#e8c050", (30, 64), (30, 67))
    s.pol([(8, 24), (16, 8), (32, 4), (48, 16), (54, 26), (48, 36), (30, 44), (14, 40)], p).pol([(22, 8), (26, 0), (36, 5)], tom(p, -.2)).pol([(10, 26), (2, 16), (3, 36)], tom(p, -.15))
    s.pol([(44, 27), (55, 24), (55, 29), (45, 34)], "#d08a7a").lin([(44, 29), (54, 27)], "#4a1a1a", 1)
    s.el(32, 12, 43, 23, "#f4f0d8").el(36, 15, 41, 20, "#0e0e14", False).luz("#ffffff", (37, 16))
    s.lin(_curva([(22, 14), (18, 24), (22, 36)], 6), tom(p, -.4), 2).px(tom(p, .3), (26, 28), (30, 32), (26, 34), (34, 34), (30, 26))
    s.lin([(44, 44), (51, 54), (47, 60 + q)], r, 6, True).ret(38, 58 + q, 55, 71 + q, "#7a4a2a").lin([(43, 58 + q), (43, 55 + q), (50, 55 + q), (50, 58 + q)], "#7a4a2a", 2).px("#e8c050", (46, 64 + q), (47, 64 + q)).lin([(14, 44), (7, 56), (9, 64)], r, 6, True).el(5, 62, 13, 69, p)
    return s.fim()


def engolechoro(q, v):
    s = Sprite(112, 82)
    p = "#6a5a7a"
    s.el(2, 48, 34, 80, tom(p, -.12)).el(78, 48, 110, 80, tom(p, -.12)).el(8, 14, 104, 78, p)
    for x, y, r in ((18, 34, 4), (28, 22, 3), (86, 26, 4), (95, 40, 3), (14, 52, 3), (78, 18, 2)):
        s.el(x - r, y - r, x + r, y + r, tom(p, .16))
    s.el(20, 40 - q * 2, 92, 80, "#d8b0c0").el(28, 46 - q * 2, 84, 78, "#ecc8d0", False)
    s.lin(_curva([(14, 42), (36, 48), (56, 50), (78, 48), (99, 42)], 8), "#2a1830", 3).px("#2a1830", (13, 40), (100, 40))
    for x in (30, 70):
        s.el(x - 2, 6, x + 14, 24, p).el(x + 1, 9, x + 11, 21, "#f8f4e0", False).lin([(x, 15), (x + 12, 13)], tom(p, -.25), 4).el(x + 4, 15, x + 9, 20, "#1a1020", False).luz("#a8e0ff", (x + 6, 25), (x + 6, 26), (x + 6, 29))
    _rosto(s, 48, 63, "#e0a8b8", 5); _rosto(s, 64, 60, "#e8b4c0", 4)
    s.lin([(16, 74), (8, 80)], tom(p, -.3), 3).lin([(96, 74), (104, 80)], tom(p, -.3), 3)
    return s.fim()


def amaseca(q, v):
    """Pescoço de seis metros. A touca está sempre limpa."""
    s = Sprite(104, 136)
    v1, br = "#4a4a5e", "#f0ece0"
    s.pol([(18, 92), (44, 92), (58, 134), (4, 134)], v1).pol([(24, 96), (40, 96), (48, 134), (16, 134)], br).lin([(28, 100), (24, 132)], "#c8c2b4").lin([(36, 100), (40, 132)], "#c8c2b4")
    c = _curva([(31, 94), (34, 74), (54, 62), (58, 42), (72, 26)], 12)
    for i, (x, y) in enumerate(c):
        s.el(x - 4, y - 4, x + 4, y + 4, "#d8c0b4", False)
        s.el(x - 4, y - 4, x, y, "#f0dcd0", False)
        if i % 6 == 0:
            s.lin([(x - 3, y + 2), (x + 3, y)], "#a88a80")
    s.lin([(22, 98), (8, 108), (6, 122 + q)], v1, 6, True).lin([(42, 98), (62, 100), (74, 88 - q)], v1, 6, True)
    for d in range(5):
        s.lin([(74, 88 - q), (80 + d * 3, 74 + d * 5 - q)], "#e8d0c4", 2)
        s.lin([(6, 122 + q), (2 + d * 2, 132)], "#e8d0c4", 1)
    s.el(62, 10, 90, 36, "#e8d0c4").pol([(60, 20), (62, 8), (74, 2), (88, 6), (92, 18), (82, 14), (70, 14)], br).lin([(61, 19), (92, 18)], "#c8c2b4", 2).pol([(60, 18), (54, 26), (58, 30), (63, 22)], br)
    s.lin([(70, 22), (75, 23)], "#2a1a20", 2).lin([(81, 23), (86, 22)], "#2a1a20", 2).lin(_curva([(70, 28), (78, 32), (86, 27)], 6), "#8a2a3a", 2)
    s.px("#d88a8a", (68, 27), (69, 27), (87, 26), (88, 26))
    s.luz("#ffe8a0", (96, 34), (98, 30), (98, 31), (98, 32), (96, 33), (100, 44), (101, 40), (101, 41), (101, 42))
    return s.fim()


def procissao(q, v):
    s = Sprite(168, 64)
    ps, rs = ("#b8988a", "#9a7a70", "#d0b4a4", "#8a7468"), ("#5a4a52", "#6a5a4a", "#4a4a5a", "#7a5a52")
    for i in range(11):
        x = 8 + i * 14
        y = 20 + (i * 7) % 5
        s.lin([(x + 2, 44), (x - 1 + (i + q) % 2 * 4, 62)], tom(rs[i % 4], -.35), 4, True).lin([(x + 8, 44), (x + 11 - (i + q) % 2 * 4, 62)], tom(rs[i % 4], -.35), 4, True)
        s.pol([(x - 2, y + 10), (x + 13, y + 9), (x + 14, 48), (x - 3, 48)], rs[i % 4])
        s.lin([(x + 4, y + 14), (x + 15, y + 15)], ps[(i + 1) % 4], 3, True)
    s.lin(_curva([(8, 30), (50, 27), (100, 31), (160, 28)], 12), "#e8dcc8", 2)                                # a espinha é uma só
    for i in range(24):
        s.px("#8a7a68", (10 + i * 6, 29 + i % 3))
    for i in range(11):
        x, y = 8 + i * 14, 20 + (i * 7) % 5
        s.el(x, y - 7, x + 11, y + 6, ps[i % 4]).pol([(x, y - 1), (x + 1, y - 7), (x + 8, y - 9), (x + 11, y - 4), (x + 5, y - 5)], ("#2a2020", "#6a6460", "#4a3020")[i % 3])
        s.px("#1a0c10", (x + 6, y), (x + 9, y)).el(x + 6, y + 2, x + 9, y + 5 - (i + q) % 2, "#2a0a10", False)
    s.lin([(163, 34), (163, 2)], "#8a6a3a", 2).pol([(148, 3), (163, 3), (163, 16), (148, 13)], "#a82430").luz("#f0c040", (155, 7), (156, 8), (154, 9), (157, 6))
    return s.fim()


def avesso(q, v):
    """Virado do lado de fora pra dentro: forro, costura e botão. Nada de carne à mostra."""
    s = Sprite(60, 96)
    f, g = "#c89aa0", "#a87480"
    s.lin([(24, 60), (22, 78), (20, 92)], f, 8, True).lin([(36, 60), (38, 76), (40, 92 - q)], g, 8, True)
    s.pol([(16, 28), (44, 28), (46, 62), (14, 62)], f).pol([(30, 28), (44, 28), (46, 62), (30, 62)], g)
    s.lin([(17, 32), (8, 46), (14, 60 + q)], f, 7, True).lin([(43, 32), (52, 44), (44, 58 - q)], g, 7, True)
    s.el(17, 4, 43, 32, f).pol([(30, 4), (43, 14), (43, 24), (30, 32)], g, False)
    for i in range(14):
        s.lin([(27, 6 + i * 4), (33, 8 + i * 4)], "#f8ecd8")
    for i in range(5):
        s.lin([(19 + i % 2, 38 + i * 5), (27, 39 + i * 5)], "#8a5a68").lin([(34, 39 + i * 5), (42, 37 + i * 5)], "#7a4a5a")
    for a, b in (((18, 66), (26, 68)), ((18, 74), (26, 76)), ((34, 68), (42, 66)), ((35, 78), (43, 76)), ((8, 44), (14, 48)), ((46, 44), (53, 47))):
        s.lin([a, b], "#f8ecd8")
    s.el(20, 14, 26, 20, "#3a2030", False).el(34, 14, 40, 20, "#3a2030", False).luz("#a8d8ff", (23, 21), (23, 23), (37, 22), (37, 25)).luz("#ffffff", (22, 16), (36, 16)).lin([(24, 27), (30, 25), (36, 27)], "#3a2030", 2)
    s.pol([(40, 42), (50, 38), (50, 46), (40, 48)], "#e8e0d0").px("#a83a4a", (44, 42), (45, 43), (46, 42))
    return s.fim()


def corredor(q, v):
    s = Sprite(110, 92)
    for i, k in enumerate((0, 1, 2, 3, 4)):
        a, b = i * 10, i * 8
        cor = tom("#8a5a4a", -.12 * i)
        s.pol([(a, b), (110 - a, b), (110 - a, 92 - b), (a, 92 - b)], cor, i == 0)
        s.pol([(a, b), (a + 10, b + 8), (100 - a, b + 8), (110 - a, b)], tom("#c8a890", -.12 * i), False).pol([(a, 92 - b), (a + 10, 84 - b), (100 - a, 84 - b), (110 - a, 92 - b)], tom("#7a2a34", -.12 * i), False)
        s.lin([(a, b), (a + 10, b + 8)], "#3a1a20").lin([(110 - a, b), (100 - a, b + 8)], "#3a1a20").lin([(a, 92 - b), (a + 10, 84 - b)], "#3a1a20").lin([(110 - a, 92 - b), (100 - a, 84 - b)], "#3a1a20")
    s.pol([(50, 40), (60, 40), (60, 52), (50, 52)], "#3a2018").ret(51, 41, 59, 52, "#b07a3a").luz("#ffe08a", (57, 47), (52, 53), (54, 53), (56, 53), (58, 53))
    for x, y, d in ((5, 26, 1), (15, 34, 1), (99, 28, -1), (90, 36, -1)):
        s.pol([(x, y), (x + 7 * d, y + 4), (x + 7 * d, y + 18), (x, y + 20)], "#d8b050").pol([(x + d, y + 3), (x + 6 * d, y + 6), (x + 6 * d, y + 16), (x + d, y + 17)], "#e0c0b0", False).px("#1a0c10", (x + 3 * d, y + 9), (x + 5 * d, y + 9), (x + 4 * d, y + 13))
    for i in range(9):                                                   # a porta de entrada tem dentes
        s.pol([(6 + i * 11, 0), (14 + i * 11, 0), (10 + i * 11, 7 + (i + q) % 2 * 2)], "#f0e4cc").pol([(6 + i * 11, 91), (14 + i * 11, 91), (10 + i * 11, 84 - (i + q) % 2 * 2)], "#e0d0b4")
    return s.fim()


def lesma(q, v):
    m = v == "lesma_rainha"
    w, h = (170, 110) if m else (108, 74)
    s = Sprite(w, h)
    c = "#b8b098" if not m else "#d0c4b4"
    s.pol([(0, h - 4), (w - 6, h - 4), (w - 2, h - 1), (0, h - 1)], "#dfe8d8", False)
    if m:
        s.pol(_curva([(4, 104), (14, 74), (44, 52), (84, 46), (120, 60), (138, 44 - q), (158, 46), (166, 66), (158, 90), (150, 105)], 10), c)
        lap = [(22, 50, 14, 22), (40, 34, 16, 26), (60, 24, 18, 30), (84, 26, 16, 26), (104, 38, 14, 22), (32, 62, 14, 20), (52, 56, 16, 22), (76, 54, 16, 24), (98, 62, 14, 20)]
    else:
        s.pol(_curva([(4, 70), (14, 56), (36, 46), (62, 48), (76, 40 - q), (92, 38), (102, 50), (98, 70)], 10), c)
        lap = [(28, 12, 32, 44)]
    for x, y, a, b in lap:
        s.pol([(x, y + b), (x, y + a * .4), (x + a * .25, y + 1), (x + a * .75, y + 1), (x + a, y + a * .4), (x + a, y + b)], "#7a8088").lin([(x + a * .5, y + b * .2), (x + a * .5, y + b * .5)], "#4a5058", 2).lin([(x + a * .3, y + b * .32), (x + a * .7, y + b * .32)], "#4a5058", 2)
        s.lin([(x + 3, y + b * .65), (x + a - 4, y + b * .65)], "#5a6068").px("#5a8a4a", (x + 1, y + b - 2), (x + 2, y + b - 3), (x + a - 2, y + b - 2))
    ex, ey = (150, 46) if m else (88, 38)
    for d, t in ((-6, 0), (6, 3)):
        s.lin([(ex + d, ey + 3), (ex + d * 1.6, ey - 18 + t + q)], c, 4, True).el(ex + d * 1.6 - 4, ey - 24 + t + q, ex + d * 1.6 + 4, ey - 16 + t + q, "#f8f4e0").px("#1a1418", (ex + d * 1.6 + 1, ey - 20 + t + q), (ex + d * 1.6 + 2, ey - 20 + t + q))
    s.lin(_curva([(ex + 2, ey + 14), (ex + 8, ey + 17), (ex + 13, ey + 12)], 5), "#5a4a48", 2)
    for i in range(int(w / 9)):
        s.px(tom(c, -.25), (8 + i * 9, h - 9 - i % 3), (12 + i * 8, h - 15 - i % 4))
    return s.fim()


def quimera(q, v):
    cisma = v == "quimera_cisma"
    s = Sprite(134, 100)
    le, bo, se = "#b87a3a", "#8a8490", "#5a8a4a"
    s.lin(_curva([(24, 54), (6, 46), (8, 22), (24, 16 + q)], 10), se, 7, True).el(18, 8 + q, 36, 22 + q, se).luz("#ffe04a", (29, 12 + q), (30, 12 + q)).lin([(35, 17 + q), (42, 18 + q)], "#d02a3a", 1).px("#d02a3a", (43, 17 + q), (43, 19 + q))
    for x, k in ((34, bo), (48, bo), (82, le), (96, le)):
        s.lin([(x, 66), (x - 2, 82), (x, 94 - (q if x in (48, 82) else 0))], tom(k, -.12 if x in (34, 82) else 0), 8, True).ret(x - 5, 92, x + 5, 97, "#2a1a18" if k == bo else tom(le, .1))
    s.el(20, 40, 76, 76, bo).el(58, 36, 108, 76, le)
    if cisma:
        s.pol([(62, 34), (68, 46), (62, 56), (69, 66), (64, 78), (72, 78), (76, 66), (70, 56), (76, 44), (70, 34)], "#1a0a12", False)
    for i in range(9):
        s.lin([(60 + i % 2 * 3, 40 + i * 4), (70 - i % 2 * 3, 41 + i * 4)], "#c0182a", 2)
    s.el(46, 8, 66, 34, bo).lin(_curva([(50, 13), (42, 5), (34, 11)], 8), "#e8dcc0", 4, True).lin(_curva([(60, 11), (60, 5), (69, 5)], 8), "#e8dcc0", 4, True).pol([(46, 22), (38, 28), (46, 32)], tom(bo, .12)).px("#f0c040", (49, 18), (50, 18)).px("#1a1418", (49, 19)).pol([(46, 32), (50, 42), (54, 32)], "#d8d0d0")
    s.lin([(56, 30), (60, 44)], bo, 9, True)
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.pol([(96 + math.cos(r) * 26, 32 + math.sin(r) * 26), (96 + math.cos(r + .35) * 15, 32 + math.sin(r + .35) * 15), (96 + math.cos(r - .35) * 15, 32 + math.sin(r - .35) * 15)], "#7a3a1a")
    s.el(79, 15, 113, 49, "#8a4a20").el(84, 18, 112, 46, le).el(100, 32, 116, 44, tom(le, .3)).pol([(110, 32), (117, 32), (114, 36)], "#2a1418", False).lin([(104, 41), (114, 40)], "#2a1418", 2).px("#f8f0e0", (106, 42), (111, 42)).luz("#ffe04a", (95, 28), (96, 28), (105, 28), (106, 28))
    # o terço de escrivão: braço, pena e carimbo
    s.lin([(76, 56), (70, 74), (80, 82 - q)], "#3a3a4e", 6, True).el(77, 79 - q, 85, 87 - q, "#d0a890").lin([(83, 84 - q), (94, 70 - q)], "#f0ece0", 2).lin([(110, 48), (114, 60)], "#e8c050", 1).ret(109, 60, 120, 68, "#a83a2a").ret(112, 56, 117, 60, "#6a3a22")
    if cisma:
        s.luz("#a8d8ff", (47, 24), (47, 26), (99, 33), (99, 35))
    return s.fim()


def quimeramar(q, v):
    s = Sprite(134, 116)
    po, ca = "#7a4a6a", "#5a6a72"
    for i, (x, dx) in enumerate(((22, -16), (32, -6), (44, 2), (56, 10), (66, 20))):
        c = _curva([(x + 10, 70), (x + dx * .4, 90), (x + dx, 106), (x + dx + 9, 112 - (i + q) % 2 * 4)], 10)
        for k, (a, b) in enumerate(c):
            r = 6 - 4 * k / len(c)
            s.el(a - r, b - r, a + r, b + r, po, k % 2 == 0)
        s.px("#e8b8c8", *[(round(a) + 1, round(b)) for a, b in c[4::6]])
    s.el(16, 44, 84, 88, po)
    s.pol([(66, 60), (78, 40), (92, 22), (112, 20), (124, 34), (118, 42), (104, 42), (96, 70), (84, 82)], ca).pol([(92, 22), (94, 10), (102, 20)], ca)
    for i in range(6):
        s.pol([(74 + i * 4, 48 - i * 5), (64 + i * 4 - q, 42 - i * 5), (78 + i * 4, 40 - i * 5)], "#4a8a7a")
    s.luz("#a0ffd8", (106, 28), (107, 28)).lin([(114, 38), (122, 36)], "#1a2028", 2)
    for x in (94, 104):
        s.lin([(x - 6, 68), (x, 88), (x + 4, 106 - (q if x == 94 else 0))], ca, 7, True).ret(x, 104, x + 8, 110, "#2a2a30")
    s.lin([(50, 60), (40, 4)], "#6a4a2e", 6, True).lin([(26, 18), (58, 12)], "#6a4a2e", 4, True).pol([(28, 20), (56, 14), (60, 38), (44, 34), (34, 44)], "#d8ccb0").lin([(38, 20), (42, 34)], "#b8a888").px("#8a7a60", (50, 24), (48, 28), (36, 30))
    for i, (x, y) in enumerate(((34, 56), (52, 52), (68, 58))):
        _rosto(s, x, y, ("#c8b09a", "#b89a88", "#d8c0a8")[i], 6)
        s.pol([(x - 7, y - 3), (x + 7, y - 3), (x + 4, y - 9), (x - 4, y - 9)], "#e8ecf0").lin([(x - 5, y - 4), (x + 5, y - 4)], "#2a4a7a", 2)
    s.lin([(68, 64), (80, 58 - q)], "#c8b09a", 3, True)
    return s.fim()


def harpia(q, v):
    vi = v == "harpia_viuva"
    s = Sprite(110, 92)
    p = "#7a5a3a" if not vi else "#4a4650"
    for d, x in ((-1, 44), (1, 66)):
        for i in range(8):
            a = math.radians(-48 + i * 15 + q * 4)
            L = 50 - i * 3.4
            s.pol([(x, 41), (x + d * math.cos(a) * L * .6 - 3, 41 + math.sin(a) * L * .6 + 3), (x + d * math.cos(a) * L, 41 + math.sin(a) * L), (x + d * math.cos(a) * L * .6 + 3, 41 + math.sin(a) * L * .6 + 5)], tom(p, .14 - i * .05))
            if vi and i in (2, 5):
                s.pol([(x + d * math.cos(a) * L * .7, 41 + math.sin(a) * L * .7), (x + d * math.cos(a) * L, 41 + math.sin(a) * L), (x + d * math.cos(a + .1) * L, 43 + math.sin(a + .1) * L)], tom(p, -.5), False)
    s.pol([(40, 78), (55, 66), (70, 78), (64, 88), (55, 82), (46, 88)], tom(p, -.2)).el(39, 28, 71, 72, p)
    for i in range(12):
        s.px(tom(p, .35), (44 + (i * 7) % 22, 40 + (i * 5) % 26), (45 + (i * 7) % 22, 41 + (i * 5) % 26))
    for x, d in ((48, -1), (62, 1)):
        s.lin([(x, 68), (x + d, 78)], "#d8a040", 3, True)
        for k in (-5, 0, 5):
            s.lin([(x + d, 78), (x + d + k, 87 + q)], "#d8a040", 2).px("#1a1418", (x + d + k, 88 + q))
    s.el(42, 8, 68, 36, "#d8b8a0" if not vi else "#c0b4b0").pol([(40, 22), (42, 8), (55, 2), (68, 8), (71, 24), (64, 14), (46, 14)], "#c8c4c0" if not vi else "#1a1820")
    s.lin([(46, 19), (52, 21)], "#4a2a20", 2).lin([(58, 21), (64, 19)], "#4a2a20", 2).luz("#ffb020" if not vi else "#a8d0ff", (49, 23), (50, 23), (60, 23), (61, 23)).lin([(45, 27), (49, 28)], "#a88068").lin([(61, 28), (65, 27)], "#a88068").pol([(53, 22), (57, 22), (55, 27)], "#d8a040")
    s.el(48, 28, 62, 40, "#3a0c14", False).lin([(55, 29), (55 + q, 37)], "#b88a30", 2).el(51 + q, 35, 59 + q, 43, "#e0b040").luz("#fff0b0", (53 + q, 37))
    return s.fim()


def dragaocarvao(q, v):
    if v == "dragao_filhote":
        s = Sprite(74, 56)
        c = "#4a4248"
        s.lin(_curva([(16, 40), (4, 34), (4, 22), (12, 18 + q)], 8), c, 5, True).pol([(26, 24), (18, 8 - q), (36, 20)], "#7a3a34")
        for x in (24, 34, 44):
            s.lin([(x, 44), (x, 52)], c, 6, True)
        s.el(12, 20, 52, 48, c).el(20, 30, 46, 48, "#8a5a4a", False).el(40, 8, 68, 34, c).el(54, 18, 72, 32, tom(c, .12)).pol([(46, 10), (42, 2), (52, 8)], "#c8b8a0").pol([(56, 8), (58, 0), (62, 10)], "#c8b8a0")
        s.el(52, 13, 59, 21, "#ffe080").px("#1a1010", (56, 16), (56, 17), (57, 17)).lin([(60, 28), (69, 27)], "#1a1010").luz("#ff8a2a", (70, 21), (71, 23), (28, 38), (34, 40), (40, 37), (31, 34), (37, 34)).lin([(64, 30), (74, 34)], "#8a6a40", 2)
        return s.fim()
    s = _camada(200, 142)
    c = "#38343c"
    a = _camada(200, 142)
    for x, d, k in ((84, -1, 0), (104, 1, 1)):
        a.pol([(x, 66), (x - 38 + k * 10, 6 - q * 3), (x - 18 + k * 14, 10), (x - 4 + k * 16, 2 - q * 2), (x + 10 + k * 14, 16), (x + 30, 14), (x + 26, 62)], "#6a2a2a" if k else "#4a2024")
        for t in (-34, -14, 10):
            a.lin([(x + 4, 62), (x + t + k * 12, 10)], "#2a1418", 2)
    _sobe(s, a)
    b = _camada(200, 142)
    b.lin(_curva([(50, 94), (24, 98), (8, 80), (14, 58 + q)], 12), c, 12, True).pol([(8, 60 + q), (14, 42 + q), (24, 60 + q)], "#a04a2a")
    for x in (62, 84, 116, 134):
        b.lin([(x, 100), (x - 4, 118), (x + 2, 132)], tom(c, -.1 if x in (62, 116) else .05), 13, True).pol([(x - 8, 130), (x + 12, 130), (x + 16, 138), (x - 8, 138)], c)
        for k in (0, 6, 12):
            b.pol([(x - 2 + k, 135), (x + 2 + k, 135), (x + 2 + k, 140)], "#d8ccb8", False)
    b.el(40, 58, 146, 118, c)
    for i in range(26):                                                  # escama de carvão, e a brasa por baixo
        x, y = 50 + (i * 23) % 86, 66 + (i * 13) % 40
        b.pol([(x, y), (x + 8, y - 3), (x + 13, y + 3), (x + 6, y + 8)], tom(c, .08 if i % 2 else -.15)).luz("#ff6a1a", (x + 6, y + 9), (x + 7, y + 9)) if i % 3 == 0 else b.pol([(x, y), (x + 8, y - 3), (x + 13, y + 3), (x + 6, y + 8)], tom(c, .1))
    b.pol([(130, 74), (142, 46), (160, 34), (176, 40), (164, 62), (150, 98)], c)
    for i in range(7):
        b.pol([(64 + i * 14, 60 - abs(i - 3)), (70 + i * 14, 46 - abs(i - 3)), (76 + i * 14, 60 - abs(i - 3))], "#a04a2a")
    b.pol([(146, 40), (152, 22), (170, 16), (196, 28), (198, 36), (172, 42), (160, 50)], c).pol([(160, 46), (170, 42), (194, 44 + q * 2), (186, 54 + q * 2), (166, 56)], tom(c, -.12)).pol([(164, 43), (194, 37), (190, 45 + q * 2), (168, 48)], "#ff7a1a", False)
    for x in range(170, 196, 5):
        b.pol([(x, 38), (x + 4, 37), (x + 2, 43)], "#f0e4cc", False).pol([(x - 2, 49 + q), (x + 2, 48 + q), (x, 43 + q)], "#e0d0b4", False)
    b.pol([(154, 22), (140, 8), (160, 16)], "#d8ccb8").pol([(164, 18), (158, 2), (172, 14)], "#d8ccb8").luz("#ffd040", (172, 25), (173, 25), (174, 26)).luz("#ff9a3a", (194, 30), (180, 44), (184, 43), (176, 45))
    _sobe(s, b)
    return s.img


def serpe(q, v):
    """O corpo entra e sai do chão. A ponta nunca aparece."""
    s = _camada(196, 120)
    c = "#4a6a5a"
    for pts in ([(190, 118), (184, 70), (160, 58), (146, 118)], [(124, 118), (118, 52), (90, 36 - q), (74, 118)]):
        a = _camada(196, 120)
        cur = _curva(pts, 26)
        for i, (x, y) in enumerate(cur):
            r = 12.5
            a.el(x - r, y - r, x + r, y + r, c, i % 4 == 0)
            if i % 7 == 3:
                a.pol([(x - 4, y - 9), (x + 1, y - 21), (x + 5, y - 9)], "#a8543a")
        _sobe(s, a)
    a = _camada(196, 120)
    cur = _curva([(52, 118), (54, 74), (40, 50), (44, 34)], 22)
    for i, (x, y) in enumerate(cur):
        a.el(x - 12, y - 12, x + 12, y + 12, c, i % 4 == 0)
        if i % 5 == 0:
            a.lin([(x - 10, y + 4), (x + 4, y + 7)], "#c8c08a", 3)
    a.pol([(28, 20), (40, 8), (58, 10), (66, 26), (60, 42), (30, 46), (6, 44), (2, 36), (14, 30)], c).pol([(8, 40), (34, 38), (34, 46), (14, 52 + q)], "#2a0e14", False)
    for x in (9, 16, 23, 30):
        a.pol([(x, 38), (x + 4, 38), (x + 2, 45)], "#f4ecd4", False)
    a.pol([(12, 48 + q), (36, 44), (40, 54), (18, 58 + q)], tom(c, -.1)).lin(_curva([(6, 34), (-2 + 4, 20), (12, 8)], 8), "#d8c88a", 2).lin(_curva([(12, 32), (18, 16), (10, 2)], 8), "#d8c88a", 2)
    a.pol([(54, 14), (72, 2), (62, 20)], "#d8ccb0").pol([(46, 10), (56, -4 + 4), (54, 14)], "#d8ccb0").el(30, 18, 40, 28, "#ffe070").px("#101010", *[(34, y) for y in range(19, 28)]).luz("#ffffff", (32, 20))
    _sobe(s, a)
    for x in (52, 74, 124, 146, 188):
        s.pol([(x - 18, 119), (x - 10, 112), (x + 10, 112), (x + 18, 119)], "#6a5a50")
    return s.img


def baleiacaldeira(q, v):
    s = _camada(210, 124)
    c = "#4a5664"
    s.pol([(30, 84), (8, 62), (2, 42 + q), (18, 48), (26, 34 + q), (34, 54), (48, 74)], tom(c, -.08)).pol(_curva([(28, 80), (60, 56), (110, 46), (164, 50), (200, 70), (206, 88), (190, 108), (140, 118), (80, 114), (44, 98)], 10), c)
    s.pol(_curva([(80, 112), (130, 98), (200, 90), (188, 108), (140, 118)], 10), "#a8a08c", False)
    for i in range(8):
        s.lin(_curva([(104 + i * 11, 118 - i), (120 + i * 10, 104 - i), (150 + i * 7, 96 - i * .6)], 6), "#6a6458")
    s.lin(_curva([(150, 92), (176, 90), (204, 84)], 8), "#1a1418", 3).el(150, 74, 162, 84, "#f0e8d0").el(155, 77, 160, 82, "#101418", False).luz("#a8e0ff", (154, 86), (154, 89))
    s.pol([(108, 108), (92, 122), (122, 122), (130, 110)], tom(c, -.15))
    s.pol([(62, 56), (160, 50), (154, 40), (68, 44)], "#6a4a2e").lin([(66, 44), (156, 40)], "#8a6a40", 3)
    for x in range(72, 156, 8):
        s.lin([(x, 43), (x, 35)], "#8a6a40", 1)
    s.lin([(70, 35), (154, 32)], "#8a6a40", 1)
    for x, a in ((84, 6), (108, 2), (132, 8)):
        s.pol([(x, 42), (x + 2, a + 8), (x + 14, a + 8), (x + 16, 42)], "#5a2a2a").ret(x, a + 4, x + 16, a + 9, "#c8903a").luz("#ff8a2a", (x + 5, a + 4), (x + 8, a + 3), (x + 11, a + 4))
        for k in range(3):
            s.el(x - 6 - k * 7, a - 6 + k * 3 - q, x + 8 - k * 5, a + 4 + k * 2 - q, "#6a5a5e", False, 170)
    for i in range(12):
        s.px("#c8903a", (60 + i * 8, 62 - abs(i - 6) // 3), (61 + i * 8, 62 - abs(i - 6) // 3))
    s.el(104, 62, 128, 86, "#8a5a2a").el(108, 66, 124, 82, "#ff8a2a", False).lin([(116, 66), (116, 82)], "#5a2a1a", 2).lin([(108, 74), (124, 74)], "#5a2a1a", 2).lin([(158, 44), (166, 16)], "#8a6a40", 2).pol([(166, 16), (186, 20 + q), (164, 28)], "#a82430").luz("#f0c040", (170, 20), (171, 21))
    return s.fim()


DESENHO = {k: v for k, v in globals().items() if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_") and k != "jejuador"}
