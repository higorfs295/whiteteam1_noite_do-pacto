"""
feras.py — sprites do bestiário. Uma função por espécie, olhando pra direita.

Assinatura: fn(q, v) -> imagem, com q = quadro (0 ou 1) e v = id da variante ou "".
As variantes mudam cor E silhueta, pra serem reconhecidas de longe no jogo.
"""
import math
from pixel import Sprite, tom


def rato(q, v):
    if v == "rato_rei":
        s = Sprite(38, 24)
        s.lin([(2, 20), (8, 8 + q), (16, 12), (24, 6), (36, 10 + q)], "#e05a7a", 2)
        for x, y in ((3, 12), (12, 8), (21, 11)):
            _rato(s, x, y + ((x + q) % 2), "#6a5a6a")
        s.pol([(17, 7), (17, 2), (20, 5), (22, 1), (24, 5), (27, 2), (27, 7)], "#f0b44c")
        return s.fim()
    s = Sprite(22, 14)
    s.lin([(1, 4 + q), (3, 8), (6, 9)], "#5ad0ff", 1)
    _rato(s, 4, 3, "#7a6a78", q)
    return s.fim()


def _rato(s, x, y, cor, q=0):
    s.el(x, y, x + 11, y + 8, cor).pol([(x + 9, y + 1), (x + 16, y + 5), (x + 10, y + 8)], cor)
    s.el(x + 8, y - 2, x + 11, y + 1, "#d08a9a").luz("#ff5a5a", (x + 12, y + 3)).px("#f0a0b0", (x + 16, y + 5))
    s.px(tom(cor, -.5), (x + 3 + q, y + 9), (x + 9 - q, y + 9))


def lodo(q, v):
    cor = {"lodo_rosa": "#ff4fa8", "lodo_tinta": "#2c2a48"}.get(v, "#3fd8a0")
    s = Sprite(26, 20)
    s.pol([(2, 18), (3, 10 + 2 * q), (7, 5 + 3 * q), (13, 3 + 3 * q), (19, 5 + 3 * q), (23, 10 + 2 * q), (24, 18)], cor)
    s.px(tom(cor, .7), (7, 8 + 2 * q), (8, 7 + 2 * q), (9, 7 + 2 * q))
    s.olho(13, 11 + q).olho(18, 11 + q)
    if v == "lodo_tinta":
        s.luz("#f0e8d0", (6, 13), (7, 13), (8, 13), (6, 15), (8, 15), (10, 15), (11, 16))
    elif v == "lodo_rosa":
        s.luz("#ffe08a", (5, 12), (9, 14), (20, 15), (12, 6 + 3 * q), (22, 13))
    else:
        s.px(tom(cor, -.45), (6, 14), (7, 14), (9, 16), (10, 16), (21, 15))
    return s.fim()


def goteira(q, v):
    s = Sprite(14, 18)
    s.pol([(7, 1), (11, 8), (12, 12 + q), (9, 16), (5, 16), (2, 12 + q), (3, 8)], "#4a9ad8")
    s.olho(6, 10).olho(9, 10).px("#0e2a48", (7, 14), (8, 14), (9, 13))
    return s.fim()


def pixel_(q, v):
    s = Sprite(16, 16)
    if v == "pixel_preso":
        s.ret(3, 3, 6, 12, "#ff4a4a").ret(7, 3, 9, 12, "#4aff7a").ret(10, 3, 12, 12, "#4a8aff").luz("#ffffff", (8, 7), (9, 7), (8, 8), (9, 8))
        return s.fim()
    s.ret(4, 4, 11, 11, "#1c1c28").luz("#ffffff", (9, 7), (10, 7)).luz("#ff4f8a", (9, 8))
    for x, y in ((1, 3), (13, 5), (2, 12), (13, 13)):
        s.ret(x, y + q, x + 1, y + 1 + q, "#3a3a50", False)
    return s.fim()


def sapo(q, v):
    s = Sprite(30, 24)
    s.el(3, 7 + q, 25, 22, "#5a9a3a").el(8, 13 + q, 25, 22, "#c8d088")
    s.el(17, 2 + q, 24, 9 + q, "#5a9a3a").olho(20, 4 + q)
    s.pol([(2, 22), (4, 15), (11, 22)], "#3f7a2a").ret(20, 20, 27, 22, "#3f7a2a")
    s.lin([(17, 13 + q), (26, 13 + q)], "#2a4a1a").ret(5, 3 + q, 13, 7 + q, "#8a2a3a").ret(8, 0 + q, 10, 3 + q, "#5a3a24")
    return s.fim()


def espinheiro(q, v):
    flor = v == "espinheiro_flor"
    s = Sprite(26, 30)
    for a, b in ((8, 5 + 2 * q), (13, 13 - q), (17, 20 - q)):
        s.lin([(a, 20), (b, 28)], "#5a3a24", 2)
    cor = "#7a4a8a" if flor else "#3f6a34"
    s.el(3, 5, 22, 23, cor).el(1, 10, 10, 19, tom(cor, -.1)).el(14, 3, 24, 13, tom(cor, .08))
    for x, y in ((1, 7), (6, 2), (12, 1), (19, 1), (24, 8), (24, 17), (2, 21)):
        s.lin([(12 + (x - 12) * .7, 12 + (y - 12) * .7), (x, y)], "#d8d0a0")
    s.luz("#ffd45a", (12, 12), (13, 12), (18, 12), (19, 12), (13, 13), (18, 13)).lin([(12, 17), (19, 17)], "#1a2414")
    if flor:
        for x, y in ((5, 9), (9, 4), (17, 5), (7, 17), (20, 18)):
            s.el(x - 2, y - 2, x + 2, y + 2, "#ff8ac0").luz("#ffe08a", (x, y))
    return s.fim()


def recibo(q, v):
    s = Sprite(20, 26)
    s.pol([(10, 1 + q * 2), (15, 9), (17, 16), (14, 22), (6, 22), (3, 16), (6, 10), (7, 5 + q)], "#3a7aff")
    s.pol([(10, 8), (13, 14), (12, 20), (8, 20), (7, 14)], "#a8e0ff", False)
    s.ret(7, 13, 14, 24, "#f4eee0").px("#6a6458", *[(x, y) for y in (15, 17, 21) for x in range(8, 13)])
    s.luz("#ff5a5a", (11, 19), (12, 19), (13, 19))
    return s.fim()


def viralata(q, v):
    tres = v == "viralata_tres"
    s = Sprite(40 if tres else 30, 30 if tres else 22)
    k = 6 if tres else 0
    c = "#6a4a5a" if tres else "#b8703a"
    s.lin([(4, 9 + k), (1, 4 + k + q)], c, 2)
    s.ret(4, 8 + k, 20 + k, 15 + k, c)
    for x, d in ((5, q), (9, -q), (16 + k, q), (19 + k, -q)):
        s.lin([(x, 15 + k), (x + d * 2, 20 + k)], tom(c, -.3), 2)
    cabs = [(18, 3), (27, 7), (22, 15)] if tres else [(18, 3)]
    for x, y in cabs:
        s.ret(x, y, x + 7, y + 7, c).ret(x + 6, y + 3, x + 10, y + 6, tom(c, .1)).pol([(x, y + 1), (x + 1, y - 3), (x + 3, y)], tom(c, -.2))
        s.luz("#ffe08a", (x + 5, y + 2), (x + 6, y + 2)).px("#1a1010", (x + 10, y + 3))
    s.px(tom(c, -.5), (7, 10 + k), (12, 13 + k), (16, 10 + k))
    return s.fim()


def cobrador(q, v):
    j = v == "cobrador_juros"
    s = Sprite(26 if j else 24, 38 if j else 34)
    k = 4 if j else 0
    c = "#5a1a2a" if j else "#2c3040"
    s.lin([(10, 22 + k), (9 - q, 32 + k)], tom(c, -.2), 3).lin([(14, 22 + k), (14 + q * 2, 32 + k)], c, 3)
    s.ret(7, 11, 16, 23 + k, c).pol([(11, 11), (15, 11), (13, 16)], "#f0f0f4", False).lin([(13, 12), (13, 18)], "#d2423e", 1)
    s.el(8, 1, 16, 10, "#e4e0dc")
    s.ret(6, 1, 18, 2, "#1a1c26").ret(8, 0, 16, 1, "#1a1c26")
    s.lin([(15, 14), (18, 20 + k)], tom(c, .1), 2).ret(15, 20 + k, 23, 26 + k, "#7a4a24").px("#f0c860", (19, 20 + k), (19, 22 + k))
    if j:
        s.luz("#ff5a5a", (12, 5), (13, 6), (14, 5), (12, 7), (14, 7)).ret(8, 5, 16, 7, "#e4e0dc", False)
        s.luz("#ff5a5a", (11, 4), (12, 5), (13, 6), (14, 7), (11, 7), (14, 4))
        for i in range(3):
            s.ret(2, 14 + i * 5 + q, 5, 16 + i * 5 + q, "#f4eee0", False)
    return s.fim()


def aranha(q, v):
    m = v == "aranha_viuva"
    s = Sprite(40 if m else 30, 28 if m else 20)
    k = 1.35 if m else 1
    c = "#241c2a" if m else "#6a5a7a"
    cx, cy = (17, 15) if m else (12, 11)
    for i, a in enumerate((-13, -8, 9, 14)):
        d = (q * 2 - 1) * (1 if i % 2 else -1)
        s.lin([(cx + 2, cy), (cx + a * .7 * k, cy - 8 * k + d), (cx + a * k + d, cy + 8 * k)], tom(c, .1), 1)
    s.el(cx - 10 * k, cy - 7 * k, cx + 4, cy + 4 * k, c).el(cx + 1, cy - 4, cx + 10, cy + 4, tom(c, -.1))
    s.luz("#ff5a5a" if m else "#8affc0", (cx + 6, cy - 1), (cx + 8, cy - 1), (cx + 7, cy + 1))
    if m:
        s.pol([(cx - 8, cy - 6), (cx - 2, cy - 6), (cx - 5, cy - 2)], "#e02a3a").pol([(cx - 5, cy - 2), (cx - 8, cy + 2), (cx - 2, cy + 2)], "#e02a3a")
    else:
        s.px("#e8e0d0", *[(cx - 7 + i, cy - 3 + j * 2) for j in range(3) for i in range(5 - j)])
    return s.fim()


def cabocobra(q, v):
    r = v == "cabocobra_coral"
    s = Sprite(32, 18)
    c = "#e8622a" if r else "#30303c"
    ond = 1 if q else -1
    pts = [(2, 14), (7, 12 - 3 * ond), (12, 13 + 2 * ond), (17, 12 - 2 * ond), (21, 9), (24, 6)]
    s.lin(pts, c, 4, True)
    if r:
        for x, y in pts[1:-1]:
            s.ret(x - 1, y - 2, x, y + 2, "#f4e8c0", False)
        s.luz("#fff4a0", (5, 8 + q), (14, 7 - q), (19, 14))
    s.ret(22, 2, 28, 8, "#e0b040" if not r else "#1a1a22").px("#c4ccd2", (29, 3), (30, 3), (29, 7), (30, 7))
    s.luz("#ff5a5a" if not r else "#fff4a0", (25, 4), (26, 4))
    return s.fim()


def gargula(q, v):
    s = Sprite(34, 28)
    w = -5 if q else 3
    s.pol([(14, 12), (3, 4 + w + 3), (1, 14 + w), (8, 13), (12, 19)], "#5a6470")
    s.pol([(19, 12), (30, 4 + w + 3), (32, 14 + w), (25, 13), (21, 19)], "#6a7480")
    s.el(10, 9, 23, 24, "#7a8692").ret(12, 23, 14, 26, "#5a6470").ret(19, 23, 21, 26, "#5a6470")
    s.el(12, 3, 23, 13, "#8a96a2").pol([(13, 5), (12, 0), (16, 4)], "#5a6470")
    s.lin([(20, 4), (22, 0)], "#c4ccd2").luz("#ff4a4a", (22, 0)).luz("#8ff0ff", (17, 7), (18, 7), (21, 7), (22, 7))
    s.lin([(16, 11), (22, 11)], "#2a323a")
    return s.fim()


def caranguejo(q, v):
    o = v == "caranguejo_ouro"
    s = Sprite(36, 26)
    c = "#c84a34" if not o else "#8a3a7a"
    for i in range(3):
        s.lin([(9 + i * 7, 19), (6 + i * 9 + (q if i % 2 else -q), 24)], tom(c, -.2), 2)
    s.el(5, 12, 29, 23, c)
    s.ret(7, 2, 24, 17, "#e0b040" if o else "#6a7884").el(11, 5, 20, 14, "#fff0b0" if o else "#93a0ad")
    s.lin([(15, 9), (18, 7 + q * 3)], "#2a323a", 1).px("#2a323a", (9, 4), (22, 4), (9, 15), (22, 15))
    s.el(26, 9 - q, 34, 17 - q, c).pol([(31, 10 - q), (35, 8 - q), (33, 13 - q)], "#1a1c24", False)
    s.olho(25, 15).olho(28, 16)
    return s.fim()


def medusa(q, v):
    u = v == "medusa_uv"
    s = Sprite(24, 30)
    c = "#a04af0" if u else "#3ab0d8"
    for i, x in enumerate((5, 9, 13, 17)):
        d = 1 if (i + q) % 2 else -1
        s.lin([(x, 13), (x + d, 18), (x - d, 23), (x + d, 27)], tom(c, .2), 1)
    s.pol([(2, 14), (3, 7), (8, 2 + q), (15, 2 + q), (20, 7), (21, 14)], c)
    s.ret(9, 6, 14, 11, "#fff4c0", False).luz("#ffffff", (11, 7), (12, 8), (11, 9), (12, 10))
    if u:
        s.luz("#ff8aff", (4, 11), (6, 6), (18, 7), (19, 12)).olho(15, 9)
    return s.fim()


def enguia(q, v):
    s = Sprite(40, 18)
    o = 1 if q else -1
    s.lin([(2, 9 + 4 * o), (9, 9 - 3 * o), (17, 9 + 3 * o), (25, 9 - o), (32, 8)], "#c8c020", 5, True)
    s.lin([(6, 6 - 3 * o), (16, 5 + 3 * o), (25, 5 - o)], "#5a7a1a", 1)
    s.el(29, 3, 38, 12, "#c8c020").olho(34, 5).lin([(33, 10), (38, 10)], "#3a3a0a")
    s.luz("#ffffff", (12, 3 + q), (13, 2 + q), (22, 14 - q), (23, 15 - q))
    return s.fim()


def afogado(q, v):
    cap = v == "afogado_capitao"
    s = Sprite(26, 34)
    s.lin([(10, 22), (8 - q, 32)], "#26404a", 3).lin([(14, 22), (15 + q * 2, 32)], "#2e4c58", 3)
    c = "#1a2c5a" if cap else "#4a6a70"
    s.ret(6, 12, 16, 23, c).el(6, 2, 16, 12, "#7ab0a0").luz("#d8ffe0", (13, 6), (14, 6), (13, 7), (14, 7))
    s.lin([(11, 10), (15, 10)], "#24443c").lin([(5, 4), (4, 9), (6, 13)], "#3a8a4a", 2).lin([(8, 2), (6, 7)], "#3a8a4a")
    s.lin([(14, 14), (20, 16 + q)], c, 3, True).px("#7ab0a0", (21, 16 + q), (22, 16 + q))
    if cap:
        s.ret(4, 1, 18, 3, "#101a38").ret(6, 0, 15, 1, "#101a38").px("#f0c040", (11, 1), (7, 14), (7, 17), (7, 20), (12, 14), (12, 17))
        s.lin([(21, 17 + q), (25, 9 + q)], "#c4ccd2", 1)
    else:
        s.ret(18, 18 + q, 24, 24 + q, "#e8e0c8").px("#5a5448", (20, 20 + q), (21, 20 + q), (22, 20 + q), (20, 22 + q), (21, 22 + q))
    return s.fim()


def mineiro(q, v):
    cap = v == "mineiro_capataz"
    s = Sprite(30, 36)
    c = "#8a2a20" if cap else "#5a5a4a"
    s.lin([(11, 24), (9 - q, 34)], tom(c, -.4), 4).lin([(15, 24), (16 + q, 34)], tom(c, -.3), 4)
    s.ret(7, 13, 18, 25, c).lin([(9, 13), (9, 25)], tom(c, -.4), 1).lin([(16, 13), (16, 25)], tom(c, -.4), 1)
    s.el(8, 3, 18, 13, "#101018").pol([(6, 7), (7, 2), (12, 0), (17, 1), (20, 7)], "#e0a030" if not cap else "#d8dee4")
    for x in ((16,) if not cap else (10, 14, 18)):
        s.luz("#fff4a0", (x, 4), (x + 1, 4), (x, 5), (x + 1, 5))
    s.luz("#8ad0ff" if not cap else "#ff5a5a", (13, 9), (16, 9))
    s.lin([(16, 16), (21, 19 - q * 3)], c, 3, True).lin([(21, 26 - q * 4), (25, 8 - q)], "#7a5430", 1).lin([(20, 9 - q), (28, 11 - q)], "#c4ccd2", 2)
    return s.fim()


def golem(q, v):
    m = v == "golem_ima"
    s = Sprite(44, 44)
    c = "#6a4a8a" if m else "#7a6a5a"
    s.ret(12, 32, 18, 42 - q, tom(c, -.3)).ret(24, 32, 30, 41 + q, tom(c, -.2))
    s.ret(8, 14, 33, 33, c).ret(12, 18, 22, 27, "#93a0ad").el(24, 18, 31, 25, "#e0a030")
    s.ret(14, 4, 27, 14, tom(c, .1)).luz("#ff8a2a" if not m else "#5ad8ff", (20, 8), (21, 8), (24, 8), (25, 8), (20, 9), (25, 9))
    s.lin([(17, 12), (25, 12)], "#1a1410").lin([(15, 4), (12, 0)], "#c4ccd2")
    s.lin([(9, 17), (4, 24), (5 + q, 32)], tom(c, -.15), 6, True).lin([(33, 17), (38, 24), (37 - q, 33)], tom(c, .05), 6, True)
    s.el(2 + q, 30, 9 + q, 37, "#5a4a40").el(33 - q, 31, 41 - q, 39, "#93a0ad")
    s.px("#3a2e26", (10, 16), (31, 16), (10, 31), (31, 31), (14, 20), (17, 20), (20, 20), (14, 24), (17, 24))
    if m:
        s.pol([(33, 30), (43, 30), (43, 36), (40, 36), (40, 33), (36, 33), (36, 36), (33, 36)], "#d2423e").ret(33, 36, 35, 39, "#e8e8f0", False).ret(41, 36, 43, 39, "#e8e8f0", False)
        s.luz("#8ff0ff", (1, 12 + q), (4, 8), (40, 10), (42, 15 - q))
    return s.fim()


def morcego(q, v):
    s = Sprite(28, 18)
    w = 7 if q else -3
    s.pol([(12, 7), (5, 3 + w), (1, 9 + w - 2), (5, 9 + w - 2), (8, 12)], "#4a3a5a").pol([(16, 7), (23, 3 + w), (27, 9 + w - 2), (23, 9 + w - 2), (20, 12)], "#5a4a6a")
    s.el(9, 4, 19, 14, "#6a5a7a").pol([(10, 6), (10, 1), (13, 5)], "#6a5a7a").pol([(15, 5), (18, 1), (18, 6)], "#6a5a7a")
    s.luz("#8affc0", (13, 8), (16, 8)).px("#ffffff", (13, 12), (16, 12))
    return s.fim()


def escorpiao(q, v):
    e = v == "escorpiao_estatico"
    s = Sprite(36, 26)
    c = "#4a6ae0" if e else "#e0dce8"
    for i in range(3):
        s.lin([(12 + i * 5, 18), (9 + i * 6 + (q if i % 2 else -q), 24)], tom(c, -.3), 1)
    s.lin([(10, 16), (4, 13), (3, 7), (8, 3), (14, 4 + q)], c, 3, True).pol([(13, 2 + q), (19, 6 + q), (13, 7 + q)], "#ff8a5a" if not e else "#fff4a0")
    s.el(8, 11, 27, 21, c).lin([(26, 15), (31, 12 - q)], c, 2).el(28, 8 - q, 35, 15 - q, c).luz("#ff4a7a", (23, 14), (25, 14))
    s.px(tom(c, -.3), (13, 13), (17, 12), (21, 13), (13, 17), (18, 18))
    if e:
        s.luz("#fff4a0", (6, 1), (10, 8), (20, 8), (30, 4), (31, 5), (16, 9))
    return s.fim()


def miragem(q, v):
    s = Sprite(26, 34)
    for i in range(8):
        d = int(round(math.sin(i * 1.1 + q * 2) * 2))
        s.ret(6 + d, 12 + i * 2, 18 + d - i % 2, 13 + i * 2, ("#f0c890", "#e8a878")[i % 2], False)
    s.el(7, 2, 18, 13, "#f8e0b8").luz("#3ab0d8", (12, 7), (13, 7), (16, 7)).lin([(12, 10), (16, 10)], "#a86a4a")
    s.pol([(5, 5), (12, 0), (20, 5)], "#d87a5a").luz("#ffffff", (3, 14 + q), (22, 20 - q), (2, 26))
    return s.fim()


def verme(q, v):
    """Folha: quadro 0 = cabeça, quadro 1 = segmento. O jogo monta o corpo."""
    f = v == "verme_frag"
    s = Sprite(24, 24)
    c = "#3ac08a" if not f else "#c04a9a"
    s.el(2, 2, 21, 21, c)
    if q == 0:
        s.el(9, 5, 22, 18, "#241420").px("#f4f0e4", (11, 7), (14, 6), (18, 7), (11, 16), (14, 17), (18, 16), (20, 11)).luz("#ffe08a", (7, 5), (8, 5))
    else:
        s.el(7, 7, 16, 16, tom(c, -.3)).px("#e8ffe8", (10, 9), (11, 9), (12, 9), (12, 10), (11, 11), (11, 12), (11, 13))
    if f:
        s.ret(1, 6, 5, 8, "#5ad8ff", False).ret(16, 14, 23, 16, "#ffe04a", False).ret(8, 19, 13, 20, "#ff4a7a", False)
    return s.fim()


def cogumelo(q, v):
    m = v == "cogumelo_mor"
    k = 2 if m else 1
    s = Sprite(24 * k, 26 * k)
    c = "#6a3a9a" if m else "#4a70d0"
    s.pol([(8 * k, 11 * k), (16 * k, 11 * k), (17 * k, 24 * k), (7 * k, 24 * k)], "#e0d8c4")
    s.pol([(1 * k, 12 * k), (3 * k, (6 + q) * k), (9 * k, (2 + q) * k), (15 * k, (2 + q) * k), (21 * k, (6 + q) * k), (22 * k, 12 * k)], c)
    for x, y in ((5, 8), (11, 5), (17, 8)):
        s.el(x * k, (y + q) * k, x * k + 2 * k, (y + q) * k + 1 * k, "#d8f4ff", False)
    for x in (10, 14):
        s.ret(x * k, 15 * k, x * k + k - 1, 16 * k, "#1a1a30", False)
        s.luz("#5ad8ff", *[(x * k + (k - 1) // 2, (17 + i + q) * k) for i in range(0, 5, 2)])
    s.lin([(11 * k, 21 * k), (12 * k, 20 * k), (14 * k, 21 * k)], "#1a1a30", k)
    return s.fim()


def cupim(q, v):
    s = Sprite(24, 20)
    for i, (x, y) in enumerate(((3, 5), (11, 2), (17, 6), (6, 12), (14, 12))):
        y += q if i % 2 else -q
        s.pol([(x + 1, y), (x - 1, y - 3), (x + 3, y - 2)], "#d8f0ff", False).el(x, y, x + 5, y + 3, "#d89a5a").px("#1a100a", (x + 4, y + 1))
    return s.fim()


def lobo(q, v):
    a = v == "lobo_alfa"
    s = Sprite(44 if a else 34, 32 if a else 24)
    c = "#4a5a8a" if a else "#a8c8e0"
    k = 1.32 if a else 1
    P = lambda *p: [(x * k, y * k) for x, y in p]
    s.pol(P((6, 10), (0, 5 + q * 2), (2, 11), (6, 14)), tom(c, .2))
    for x, d in ((7, q), (11, -q), (20, q), (23, -q)):
        s.lin(P((x, 14), (x + d * 3, 21)), tom(c, -.25), 3 if a else 2)
    s.pol(P((5, 8), (18, 6), (25, 8), (24, 16), (6, 15)), c)
    s.pol(P((20, 9), (20, 3), (22, 0), (24, 3), (28, 4), (32, 8), (28, 11), (24, 13)), tom(c, .1))
    x, y = int(26 * k), int(5 * k)
    s.luz("#5affff" if not a else "#ff5a5a", (x, y), (x + 1, y)).px("#1a2030", (int(32 * k) - 1, int(8 * k)))
    s.px("#ffffff", *[(int(px * k), int(py * k)) for px, py in ((9, 7), (13, 6), (17, 6), (28, 10), (30, 10))])
    if a:
        s.lin(P((8, 9), (18, 9)), "#5affff", 1).luz("#5affff", *[(int(z * k), 12) for z in (9, 12, 15, 18)])
    return s.fim()


def arquivista(q, v):
    s = Sprite(28, 36)
    s.pol([(7, 13), (18, 13), (21, 30 + q), (17, 33 - q), (13, 31 + q), (9, 34 - q), (4, 31)], "#3a5a8a")
    s.el(7, 3, 18, 14, "#c8e8f4").pol([(6, 7), (7, 1), (12, 0), (18, 2), (17, 5), (10, 5)], "#f4fcff")
    s.lin([(11, 8), (18, 8)], "#2a3a5a").luz("#ffffff", (13, 8), (14, 8), (17, 8)).px("#2a3a5a", (15, 12))
    s.ret(17, 17 + q, 26, 24 + q, "#a8e0f4").lin([(21, 17 + q), (21, 24 + q)], "#4a8ab0").lin([(14, 16), (18, 20 + q)], "#5a7aaa", 3, True)
    s.luz("#ffffff", (2, 8 + q), (23, 5), (25, 11 - q))
    return s.fim()


def salamandra(q, v):
    a = v == "salamandra_azul"
    s = Sprite(38, 20)
    c, f = ("#2a5af0", "#a8f0ff") if a else ("#e0502a", "#ffd45a")
    s.lin([(1, 13 - q * 3), (6, 11 + q), (12, 11)], c, 4, True)
    for x, d in ((11, q), (22, -q)):
        s.lin([(x, 14), (x - 2 + d * 2, 18)], tom(c, -.3), 2).lin([(x + 2, 14), (x + 4 - d * 2, 18)], tom(c, -.2), 2)
    s.el(9, 6, 27, 15, c).el(24, 4, 36, 13, c).luz("#ffffff", (31, 7), (32, 7)).px("#1a0a08", (32, 8), (31, 8)).lin([(30, 11), (35, 11)], tom(c, -.5))
    for i, x in enumerate((6, 11, 15, 19, 23)):
        h = 4 + (i + q) % 2 * 2 + (2 if a else 0)
        s.pol([(x, 8), (x + 1, 8 - h), (x + 3, 8)], f, False)
    s.luz(f, (14, 11), (18, 12), (22, 11))
    return s.fim()


def semrosto(q, v):
    s = Sprite(24, 36)
    s.lin([(10, 24), (8 - q, 34)], "#3a3a44", 3).lin([(13, 24), (14 + q * 2, 34)], "#44444e", 3)
    s.pol([(7, 12), (16, 12), (18, 28), (5, 28)], "#8a8a92").el(6, 1, 17, 13, "#ece8e4")
    s.px("#d0ccc8", (11, 6), (15, 6), (13, 9)).lin([(15, 15), (20, 21 - q * 2)], "#8a8a92", 3, True).px("#ece8e4", (21, 21 - q * 2), (22, 21 - q * 2))
    s.ret(19, 22 - q * 2, 23, 27 - q * 2, "#f0c8a0", False).px("#1a1a20", (20, 24 - q * 2), (22, 24 - q * 2), (21, 26 - q * 2))
    return s.fim()


def mariposa(q, v):
    r = v == "mariposa_rasgada"
    s = Sprite(38, 30)
    c = "#b28dff" if not r else "#7a2a4a"
    w = 5 if q else 0
    for sx in (1, -1):
        X = lambda x: 19 + sx * x
        s.pol([(X(1), 12), (X(8), 2 + w), (X(17), 3 + w * 2), (X(16), 13 + w), (X(3), 16)], c)
        s.pol([(X(2), 15), (X(13), 17 + w), (X(10), 26 - w), (X(4), 22)], tom(c, -.2))
        s.el(X(12) - 2, 7 + w, X(12) + 2, 11 + w, "#f0e0a0").px("#1a1030", (X(12), 9 + w))
        if r:
            for x, y in ((7, 8), (8, 8), (7, 9), (14, 5), (8, 20), (9, 20)):
                s.img.putpixel((X(x), y + w), (0, 0, 0, 0))
        s.lin([(X(1), 9), (X(4), 4)], "#d8d0c0")
    s.el(16, 8, 22, 23, "#e8e0d0").luz("#ff5a8a", (18, 11), (21, 11))
    return s.fim()


def quebrajura(q, v):
    r = v == "quebrajura_real"
    s = Sprite(40, 42)
    c = "#8a8a98" if not r else "#c89030"
    s.pol([(9, 14), (4, 34 + q), (12, 36 - q), (16, 34)], "#4a1a2a" if not r else "#e0502a")
    s.lin([(13, 27), (12 - q, 40)], tom(c, -.3), 5, True).lin([(20, 27), (21 + q, 40)], tom(c, -.15), 5, True)
    s.ret(10, 14, 23, 28, c).el(7, 12, 14, 19, tom(c, .1)).el(20, 12, 27, 19, tom(c, .1))
    s.ret(12, 2, 22, 13, tom(c, .05)).ret(16, 6, 22, 7, "#0a0a12", False).luz("#ff5a5a" if not r else "#ffd45a", (18, 6), (21, 6))
    s.pol([(13, 3), (10, -1), (17, 1)], "#7a1a2a" if not r else "#ff8a2a")
    s.luz("#ff5a7a" if not r else "#fff0a0", (15, 16), (16, 18), (15, 20), (17, 22), (16, 24), (18, 26))
    s.lin([(24, 18), (28, 24 - q * 4)], tom(c, -.1), 4, True).lin([(29, 26 - q * 4), (36, 4 + q)], "#e8eef4" if not r else "#ffb04a", 3, True).lin([(26, 21 - q * 4), (33, 25 - q * 4)], "#5a4a30", 2)
    return s.fim()


def bomba(q, v):
    s = Sprite(72, 60)
    c = "#3a7a7a"
    s.ret(6, 50, 65, 57, "#3a3e48").ret(10, 46, 20, 52, "#565c68").ret(50, 46, 60, 52, "#565c68")
    s.lin([(12, 18), (4, 12), (4, 2)], "#7a5430", 6, True).lin([(56, 16), (66, 12), (66, 2)], "#7a5430", 6, True)
    s.el(10, 12, 61, 52, c).ret(28, 4, 43, 14, "#4a8a8a").ret(24, 2, 47, 5, "#93a0ad")
    s.el(17 + q, 20, 31 + q, 34, "#101820").el(40 - q, 20, 54 - q, 34, "#101820")
    s.el(20 + q, 23, 28 + q, 31, "#5fd3a0").el(43 - q, 23, 51 - q, 31, "#5fd3a0")
    s.lin([(24 + q, 27), (27 + q, 24)], "#0a1810", 1).lin([(47 - q, 27), (44 - q, 24)], "#0a1810", 1)
    s.pol([(22, 38), (49, 38), (45, 47 + q * 2), (26, 47 + q * 2)], "#0a0e14").px("#e8e0d0", *[(x, 39) for x in range(24, 48, 3)], *[(x, 40) for x in range(24, 48, 3)])
    s.luz("#ff5a5a", (35, 9), (36, 9), (35, 10), (36, 10)).px("#1a3a3a", *[(12 + i * 5, 50 - abs(i - 4.5) * .1) for i in range(10)])
    for x, y in ((14, 26), (14, 38), (57, 26), (57, 38), (35, 16)):
        s.el(x - 1, y - 1, x + 1, y + 1, "#93a0ad")
    return s.fim()


def rainha(q, v):
    s = Sprite(76, 72)
    for i, (x, y) in enumerate(((4, 66), (14, 70), (60, 70), (72, 64), (2, 30), (74, 28))):
        d = q if i % 2 else -q
        s.lin([(38, 44), ((38 + x) / 2, (44 + y) / 2 - 8 + d * 2), (x + d, y)], "#3f5a2a", 5, True)
    for x, y in ((8, 28), (18, 28), (54, 28), (64, 27)):
        s.pol([(x, y), (x + 2, y - 6), (x + 4, y)], "#d8d0a0")
    s.pol([(28, 34), (48, 34), (56, 66), (20, 66)], "#6a1030").pol([(34, 34), (42, 34), (44, 66), (32, 66)], "#8c1a40")
    for a in range(0, 360, 45):
        x, y = 38 + 15 * math.cos(math.radians(a)), 20 + 13 * math.sin(math.radians(a))
        s.el(x - 8, y - 7, x + 8, y + 7, "#c02850" if (a // 45) % 2 else "#a01c44")
    s.el(28, 10, 48, 32, "#e8c8b0").pol([(28, 16), (32, 6), (35, 12), (38, 3), (41, 12), (44, 6), (48, 16)], "#f0b44c")
    s.luz("#ff3a6a", (33, 20), (34, 20), (33, 21), (42, 20), (43, 20), (43, 21)).lin([(34, 27), (38, 28 + q), (42, 27)], "#6a1030", 1)
    return s.fim()


def leviata(q, v):
    """Quadro 0 = cabeça, quadro 1 = elo da corrente."""
    s = Sprite(52, 44)
    if q == 1:
        s.el(8, 8, 43, 35, "#5a7084").el(16, 15, 35, 28, "#1a2632", False)
        a = s.fim()
        for x in range(18, 34):
            for y in range(17, 27):
                if a.getpixel((x, y))[:3] == (0x1a, 0x26, 0x32):
                    a.putpixel((x, y), (0, 0, 0, 0))
        return a
    s.pol([(2, 14), (16, 4), (34, 4), (50, 14), (48, 22), (30, 24), (50, 28), (44, 36), (22, 40), (4, 32)], "#4a6a80")
    s.pol([(8, 12), (2, 2), (18, 5)], "#c4ccd2").pol([(8, 32), (2, 42), (18, 38)], "#c4ccd2")
    s.px("#f4f0e4", *[(x, 24 + (x // 2) % 2) for x in range(30, 48, 2)], *[(x, 27) for x in range(31, 46, 3)])
    s.el(24, 9, 34, 18, "#101820").luz("#f0b44c", *[(x, y) for x in range(28, 32) for y in range(12, 16)])
    s.px("#c05a2a", (10, 20), (14, 28), (20, 12), (18, 33), (38, 9), (12, 24))
    return s.fim()


def tabeliao(q, v):
    s = Sprite(64, 76)
    s.pol([(18, 28), (46, 28), (56, 66 + q), (48, 72 - q), (40, 67 + q), (32, 74 - q), (24, 67 + q), (16, 72 - q), (8, 66)], "#1c1a2c")
    s.pol([(27, 28), (37, 28), (36, 66), (28, 66)], "#2e2a48").pol([(20, 28), (10, 22), (14, 36)], "#d5d9dd").pol([(44, 28), (54, 22), (50, 36)], "#d5d9dd")
    s.el(20, 6, 44, 32, "#0a0a14").pol([(18, 14), (20, 4), (32, 0), (44, 4), (46, 14), (42, 10), (32, 7), (22, 10)], "#d5d9dd")
    s.luz("#f0b44c", *[(x, y) for x in (26, 27, 37, 38) for y in (17, 18)])
    s.luz("#f0b44c", *[(28 + i, 25 + (i % 2)) for i in range(9)])
    s.lin([(16, 34), (6, 42 - q * 2), (4, 50)], "#24223a", 5, True).lin([(48, 34), (58, 40 + q * 2), (56, 48)], "#24223a", 5, True)
    s.lin([(56, 50 + q), (60, 32 + q)], "#f4f4f8", 2, True).ret(1, 50, 13, 62, "#f4eee0")
    s.px("#5a5448", *[(x, y) for y in (53, 56, 59) for x in range(3, 11)])
    s.el(28, 38, 36, 46, "#c02838").luz("#ffb0b0", (31, 41), (32, 42), (33, 41))
    for i in range(6):
        a = i * 60 + q * 20
        x, y = int(32 + 29 * math.cos(math.radians(a))), int(20 + 17 * math.sin(math.radians(a)))
        s.luz("#b28dff", (x, y), (x + 1, y), (x, y + 1))
    return s.fim()


DESENHO = {k: v for k, v in globals().items() if callable(v) and v.__module__ == __name__ and not k.startswith("_")}
DESENHO["pixel"] = DESENHO.pop("pixel_")
