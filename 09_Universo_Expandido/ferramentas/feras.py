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


# ---- as outras terras -------------------------------------------------------
def hiena(q, v):
    m = v == "hiena_matriarca"
    s = Sprite(48 if m else 34, 34 if m else 24)
    k, c = (1.35, "#8a4a6a") if m else (1, "#b8a070")
    P = lambda *p: [(x * k, y * k) for x, y in p]
    for x, d in ((7, q), (11, -q), (20, q), (24, -q)):
        s.lin(P((x, 14), (x + d * 2, 21)), tom(c, -.3), 3 if m else 2)
    s.pol(P((4, 12), (10, 8), (22, 4), (26, 9), (24, 16), (6, 16)), c)
    s.pol(P((9, 8), (12, 3), (15, 6), (18, 1), (22, 5)), "#4a3a2a")
    s.pol(P((21, 5), (25, 2), (32, 7), (31, 11 + q), (25, 12)), tom(c, .1)).el(*P((21, 1))[0], *P((25, 5))[0], c)
    s.px("#4a3a2a", *[(int(x * k), int(y * k)) for x, y in ((9, 12), (13, 10), (16, 13), (19, 9), (11, 14))])
    s.px("#ffffff", *[(int(x * k), int(10 * k)) for x in (27, 28, 29, 30)]).luz("#ffe060", (int(27 * k), int(6 * k)))
    if m:
        s.pol([(34, 3), (38, 0), (46, 5), (40, 8)], c).luz("#ffe060", (40, 3)).px("#ffffff", (43, 5), (44, 5))
        s.pol([(26, 10), (22, 3), (32, 3), (33, 9)], c).luz("#ffe060", (26, 5)).px("#ffffff", (24, 7), (26, 7))
    return s.fim()


def pelevazia(q, v):
    d = v == "pele_dupla"
    s = Sprite(38 if d else 30, 40 if d else 36)
    c, o = ("#7a5230", 5) if d else ("#6a6a7a", 0)
    s.pol([(8, 12), (22 + o, 12), (25 + o, 26), (22 + o, 35 + q), (18, 28), (14, 35 - q), (10, 28), (6, 34 + q)], c)
    s.pol([(9, 14), (4, 24 + q), (7, 27), (12, 18)], tom(c, -.15)).pol([(21 + o, 14), (28 + o, 22 - q), (26 + o, 26), (18 + o, 18)], tom(c, -.15))
    s.el(8, 3, 22 + o, 15, c).pol([(9, 6), (8, 0), (13, 4)], c).pol([(18 + o, 4), (21 + o, 0), (22 + o, 7)], c)
    s.el(12, 6, 20 + o, 13, "#08080e", False)
    s.lin([(15, 16), (15, 27)], "#1a1418").px("#d8c8a0", *[(x, y) for y in range(17, 27, 3) for x in (14, 16)])
    if d:
        s.pol([(20, 13), (27, 13), (30, 26), (24, 34)], "#e0a040").px("#3a2410", (24, 17), (26, 21), (23, 24), (27, 26), (25, 30))
        s.px("#f4f0e4", *[(20 + (y - 13) // 5, y) for y in range(13, 34, 2)])
    return s.fim()


def boitata(q, v):
    a = v == "boitata_azul"
    f1, f2, f3 = ("#2a6aff", "#6ac0ff", "#e0f8ff") if a else ("#e0401a", "#ff9a2a", "#ffe87a")
    s = Sprite(52, 34)
    pts = [(4, 28 - q), (12, 22 + q), (20, 28 - q), (28, 20 + q), (36, 22), (40, 12)]
    s.lin(pts, f1, 9, True).lin(pts, f2, 5).lin(pts, f3, 1)
    for i, (x, y) in enumerate(((6, 21), (14, 15), (22, 20), (30, 12), (35, 8))):
        s.pol([(x - 3, y + 4), (x + (q if i % 2 else -q), y - 4), (x + 3, y + 4)], f2)
    s.pol([(33, 12), (38, 3), (48, 6), (51, 11), (44, 16), (36, 17)], f1).pol([(37, 10), (40, 6), (47, 8), (43, 12)], f2, False)
    s.px("#101010", (44, 8), (45, 8)).luz("#ffffff", (43, 7), (44, 7))
    for x, y in ((9, 25), (16, 25), (24, 24), (31, 21), (37, 18)):
        s.luz("#ffffff", (x, y), (x + 1, y)).px("#101010", (x + 1, y + 1))
    return s.fim()


def mapinguari(q, v):
    s = Sprite(46, 52)
    c = "#5a3a26"
    s.pol([(12, 40), (20, 40), (19, 51), (9, 51)], tom(c, -.2)).pol([(26, 40), (34, 40), (37, 51), (27, 51)], tom(c, -.2))
    s.el(8, 12, 38, 46, c).pol([(10, 18), (2, 36 + q), (6, 44 + q), (14, 28)], c).pol([(36, 18), (44, 34 - q), (41, 43 - q), (32, 28)], c)
    s.px("#e8dcc0", (3, 43 + q), (5, 45 + q), (42, 43 - q), (44, 41 - q))
    s.el(15, 2, 33, 18, c).el(21, 6, 31, 14, "#f4f0e0").el(25, 8, 29, 13, "#c02a1a").px("#100808", (27, 10), (27, 11))
    s.el(14, 24, 34, 37 + q, "#2a0a10", False).px("#f4f0e0", *[(x, 25 + abs(x - 24) // 4) for x in range(17, 33, 2)], *[(x, 35 - abs(x - 24) // 5 + q) for x in range(18, 32, 3)])
    s.px("#d05060", (22, 31), (23, 32), (24, 32), (25, 31))
    s.px("#5a8a3a", (12, 20), (13, 21), (35, 22), (18, 4), (10, 30), (36, 32), (30, 41), (16, 42)).px(tom(c, .35), (11, 26), (20, 20), (33, 18), (28, 21))
    return s.fim()


def abutre(q, v):
    s = Sprite(34, 28)
    s.pol([(12, 13), (4, 2 + q * 8), (0, 10 + q * 6), (8, 18)], "#2e2a36").pol([(16, 12), (12, 0 + q * 10), (6, 8 + q * 6), (12, 18)], "#3e3a48")
    s.el(8, 10, 23, 22, "#3e3a48").lin([(21, 13), (25, 9)], "#e0a0a0", 3, True).el(16, 9, 23, 14, "#e8e0d8")
    s.el(23, 4, 30, 11, "#e0a0a0").pol([(29, 7), (33, 9), (31, 13), (28, 10)], "#d8b050").px("#101010", (27, 7))
    s.lin([(25, 7), (29, 7)], "#c0d8e8").px("#8ff0ff", (28, 6), (28, 8), (26, 6))
    s.lin([(13, 21), (13, 26)], "#d8b050").lin([(18, 21), (18, 26)], "#d8b050").px("#d8b050", (14, 26), (19, 26))
    return s.fim()


def primeira(q, v):
    s = Sprite(76, 62)
    c = "#d8dce8"
    s.pol([(12, 26), (0, 12 + q * 3), (4, 28), (10, 36)], tom(c, -.1))
    for x, d in ((16, q), (24, -q), (46, q), (54, -q)):
        s.lin([(x, 36), (x + d * 4 - 2, 48), (x + d * 4, 59)], tom(c, -.25), 6, True)
    s.pol([(10, 24), (30, 18), (54, 14), (60, 28), (56, 42), (14, 42)], c)
    s.pol([(40, 18), (44, 6), (50, 10), (54, 2), (59, 10), (60, 30), (46, 34)], tom(c, .2))
    s.pol([(50, 14), (56, 8), (66, 12), (75, 20), (74, 25), (64, 28), (52, 28)], c).pol([(52, 11), (52, 0), (59, 9)], c)
    s.pol([(60, 25), (74, 25 + q), (66, 32)], "#3a1420").px("#ffffff", *[(x, 25 + q) for x in range(63, 74, 2)])
    s.luz("#ff4a5a", (62, 16), (63, 16), (64, 17), (62, 17)).px("#1a1420", (74, 20), (75, 20), (74, 21))
    for i in range(13):                                    # uma marca por matilha; a décima terceira está apagada
        s.luz("#8ab8ff", (16 + i * 3, 26 + (i % 3) * 3)) if i < 12 else s.px("#3a4050", (16 + i * 3, 26))
    return s.fim()


def drone(q, v):
    i = v == "drone_isca"
    s = Sprite(28 if i else 22, 26 if i else 18)
    s.lin([(3, 4), (18, 4)], "#5c6875").ret(6, 4, 15, 9, "#d8a030" if i else "#c8ccd4")
    for x in (3, 18):
        s.lin([(x - 3 + q, 2), (x + 3 - q, 2)], "#e8f0f4")
    s.el(12, 5, 15, 8, "#101820").luz("#5ae0ff" if i else "#ff5a4a", (14, 6)).lin([(8, 10), (8, 11)], "#5c6875")
    s.ret(6, 11, 14, 16, "#b07a40").lin([(10, 11), (10, 16)], "#e8d8a0") if not i else None
    if i:
        s.pol([(10, 10), (4, 25), (26, 25), (14, 10)], "#8ae8ff", False, 90)
        s.luz("#c8f8ff", *[(15 + d, y) for y in range(15, 24) for d in ((0,) if y in (15, 20) else (-1, 1))], (15, 14), (12, 18 - q), (18, 18 - q))
    return s.fim()


def revogado(q, v):
    g = v == "revogado_guerra"
    s = Sprite(44 if g else 30, 46 if g else 36)
    k, c = (1.28, "#5a6a4a") if g else (1, "#9aa6b0")
    P = lambda *p: [(x * k, y * k) for x, y in p]
    s.lin(P((12, 22), (9 + q * 2, 29), (10, 34)), c, int(4 * k), True).lin(P((17, 22), (20 - q * 2, 29), (20, 34)), tom(c, -.15), int(4 * k), True)
    for y in range(9, 22, 3):
        s.ret(13 * k, y * k, 17 * k, (y + 1) * k, tom(c, .1))
    s.lin(P((15, 10), (7, 11), (3, 17), (5, 21)), tom(c, -.2), int(3 * k), True)
    s.lin(P((15, 10), (22, 12), (26, 18 - q), (28, 14 - q)), c, int(4 * k), True).lin(P((15, 20), (11, 21), (19, 21)), "#44505d", 3)
    s.lin(P((15, 8), (14, 4), (17, 2)), "#ff7a3a").lin(P((15, 8), (18, 5)), "#5ad0ff").luz("#ff4a4a", tuple(int(a) for a in P((17, 2))[0]))
    s.ret(17 * k, 13 * k, 21 * k, 17 * k, "#f4eee0").px("#d2423e", (int(18 * k), int(15 * k)), (int(19 * k), int(15 * k)), (int(20 * k), int(15 * k)))
    if g:
        s.ret(4, 2, 30, 9, "#3a4438").ret(29, 1, 33, 10, "#2a3028").el(6, 3, 12, 8, "#28323c").luz("#ff4a4a", (9, 5), (10, 5))
    return s.fim()


def fiscal(q, v):
    s = Sprite(32, 38)
    s.pol([(10, 26), (14, 26), (14 - q, 36), (10 - q, 36)], "#1c2028").pol([(16, 26), (20, 26), (20 + q, 36), (16 + q, 36)], "#262c36")
    s.pol([(9, 12), (21, 12), (22, 28), (8, 28)], "#3a4454").pol([(13, 12), (18, 12), (16, 19)], "#f4f4f8").lin([(15, 13), (15, 20)], "#30a070", 2)
    s.ret(8, 1, 21, 11, "#c8d0d8").ret(11, 3, 21, 8, "#101820", False).luz("#ff3a4a", *[(x, 4 + (q * 2)) for x in range(12, 21)])
    s.ret(21, 17, 28, 26, "#8a5a30").ret(22, 18, 27, 25, "#f8f4e8", False).px("#5a6470", *[(x, y) for y in (19, 21, 23) for x in range(23, 27)])
    s.lin([(12, 15), (17, 21), (21, 21)], "#3a4454", 3, True)
    return s.fim()


def sapobateria(q, v):
    a = v == "sapo_acumulador"
    k = 1.7 if a else 1
    s = Sprite(int(30 * k), int(24 * k))
    P = lambda *p: tuple(int(z * k) for z in p)
    c = "#3a8a8a" if a else "#8aa83a"
    s.el(*P(3, 8 + q, 25, 22), c).el(*P(9, 14 + q, 25, 22), "#e0e0a0").el(*P(17, 3 + q, 24, 10 + q), c).olho(*P(20, 5 + q))
    s.pol([P(2, 22), P(4, 15), P(11, 22)], tom(c, -.25)).lin([P(17, 14 + q), P(26, 14 + q)], "#1a3010")
    s.ret(*P(5, 4 + q, 13, 9 + q), "#2a2a34").ret(*P(6, 2 + q, 7, 4 + q), "#d8a030").ret(*P(11, 2 + q, 12, 4 + q), "#c8ccd4").luz("#6affa0", *[P(x, 6 + q) for x in (6, 8, 10)])
    if a:
        for x in (4, 14):
            s.lin([(x, 14), (x + 2, 2 + q * 2)], "#c87a3a", 3, True).el(x - 1, 0, x + 6, 6, "#e8e8f0")
        s.luz("#b8f8ff", (9, 2), (11, 4), (12, 1 + q), (14, 3))
    return s.fim()


def fabrica(q, v):
    s = Sprite(88, 72)
    for x, h in ((10, 4), (24, 12), (38, 8)):
        s.ret(x, h, x + 7, 34, "#8a4a3a").ret(x - 1, h, x + 8, h + 3, "#c8c0b0").el(x - 2 - q, h - 8 + q, x + 7, h - 1, "#6a6470", False, 160)
    s.pol([(4, 30), (16, 22), (16, 30), (32, 22), (32, 30), (48, 22), (48, 30), (74, 30), (74, 60), (4, 60)], "#6a5a5a")
    s.ret(52, 34, 72, 40, "#2a2430")
    for x in range(8, 48, 8):
        s.ret(x, 34, x + 4, 39, "#ffb03a", False).luz("#fff0a0", (x + 1, 35 + q))
    s.luz("#ff3a2a", *[(x, y) for x in (56, 57, 58, 66, 67, 68) for y in (36, 37)])
    s.pol([(40, 44), (82, 44 - q * 2), (86, 50), (82, 62), (40, 60)], "#3a3440").px("#e8e4d8", *[(x, 47 + (x // 3) % 2) for x in range(44, 84, 3)], *[(x, 58 - (x // 3) % 2) for x in range(44, 82, 3)])
    s.luz("#ff7a2a", *[(x, y) for x in range(50, 78, 2) for y in (52, 53)])
    s.ret(2, 60, 80, 66, "#2a2a30")
    for x in range(4, 80, 9):
        s.el(x + q, 61, x + 6 + q, 69, "#5c6875")
    s.lin([(74, 34), (84, 26 - q * 2), (80, 18)], "#d8a030", 4, True)
    return s.fim()


def gaivota(q, v):
    s = Sprite(26, 20)
    s.pol([(10, 9), (3, 1 + q * 9), (0, 5 + q * 7), (8, 13)], "#aab4c0").el(6, 8, 18, 15, "#f0f4f8").pol([(7, 11), (0, 13), (7, 14)], "#5c6875")
    s.el(15, 4, 21, 11, "#f0f4f8").px("#101010", (19, 7)).lin([(21, 7), (25, 6 - q)], "#c87a3a").lin([(21, 9), (25, 10 + q)], "#c87a3a")
    s.lin([(11, 15), (11, 18)], "#e0a030").lin([(14, 15), (14, 18)], "#e0a030").luz("#fff0a0", (24, 8))
    return s.fim()


def mimico(q, v):
    if v == "mimico_loja":
        s = Sprite(64, 56)
        s.ret(4, 18, 58, 52, "#8a5a34").pol([(1, 18), (8, 4), (54, 4), (61, 18)], "#d8483e")
        for x in (12, 28, 44):
            s.pol([(x, 4), (x + 7, 4), (x + 8, 18), (x - 1, 18)], "#f4eee0")
        s.ret(10, 24, 52, 44 + q, "#1c0c14", False).px("#f4eee0", *[(x, 24 + (x // 2) % 2) for x in range(11, 52, 2)], *[(x, 25) for x in range(12, 52, 4)], *[(x, 43 + q - (x // 2) % 2) for x in range(11, 52, 2)])
        s.pol([(26, 44), (36, 44), (38, 32 + q), (32, 27 + q), (26, 32 + q)], "#e0607a").olho(29, 32 + q).olho(33, 32 + q)
        s.luz("#ffe060", (15, 30), (16, 30), (47, 30), (46, 30), (15, 31), (47, 31)).ret(6, 46, 20, 51, "#f8f0d0").px("#c02838", *[(x, 48) for x in range(8, 19)])
        return s.fim()
    s = Sprite(32, 32)
    s.ret(4, 14, 27, 28, "#8a5a34").pol([(4, 13 - q), (7, 5 - q), (24, 4), (27, 11)], "#a8703e").ret(4, 12, 27, 16 - q, "#1c0c14", False)
    s.px("#f4eee0", *[(x, 13 + (x // 2) % 2) for x in range(5, 27, 2)], *[(x, 16) for x in range(6, 27, 3)])
    s.pol([(18, 16), (24, 16), (30, 24 + q), (27, 26 + q)], "#e0607a").luz("#ffe060", (11, 9), (12, 9), (18, 8), (19, 8))
    s.ret(13, 19, 17, 24, "#e0b040").px("#1c0c14", (15, 21), (15, 22)).ret(5, 20, 10, 25, "#f8f0d0").px("#c02838", (6, 22), (7, 22), (8, 22), (9, 22))
    s.lin([(7, 28), (6 - q, 31)], "#5a3a20", 2).lin([(24, 28), (25 + q, 31)], "#5a3a20", 2)
    return s.fim()


def escaravelho(q, v):
    s = Sprite(26, 22)
    for i, (x, y) in enumerate(((2, 3), (13, 1), (8, 9), (17, 11), (1, 14))):
        y += (i + q) % 2
        s.el(x, y, x + 7, y + 5, "#e0a830" if i % 2 else "#2a9a8a").px("#fff4c0", (x + 2, y + 1)).px("#1a1008", (x + 7, y + 2), (x + 3, y + 3))
        s.lin([(x + 2, y), (x - 1, y - 2 - q)], "#e8f4f8")
    return s.fim()


def mumia(q, v):
    d = v == "mumia_deserdada"
    c = "#b88a7a" if d else "#e8dcb8"
    s = Sprite(32, 38)
    s.pol([(10, 25), (15, 25), (14 - q, 36), (10 - q, 36)], tom(c, -.15)).pol([(16, 25), (21, 25), (21 + q, 36), (17 + q, 36)], tom(c, -.1))
    s.pol([(9, 13), (21, 13), (22, 27), (9, 27)], c).el(9, 1, 21, 13, c)
    s.lin([(19, 16), (27, 15 + q)], c, 4, True).lin([(27, 16 + q), (28, 25 - q), (30, 30)], c, 2).lin([(9, 16), (5, 24 + q)], c, 3, True).lin([(5, 25), (3, 33)], c, 2)
    for y in (4, 8, 16, 20, 24, 29, 33):
        s.px("#7a6a50", *[(x, y + (x // 4) % 2) for x in range(10, 21, 2) if s.img.getpixel((x, y))[3]])
    s.ret(14, 5, 20, 8, "#1c1410", False).luz("#ff4a3a" if d else "#5affc0", (16, 6), (19, 6))
    s.lin([(10, 13), (20, 26)], "#c02838", 2) if d else s.pol([(11, 1), (15, -2), (19, 1)], "#e0b040")
    return s.fim()


def esfinge(q, v):
    s = Sprite(52, 42)
    c = "#d8a860"
    s.lin([(6, 30), (1, 22 + q), (4, 16)], c, 2).pol([(4, 40), (6, 26), (18, 20), (36, 20), (38, 40)], c)
    s.ret(30, 34, 48, 40, tom(c, .05)).ret(8, 35, 20, 40, tom(c, -.1)).px("#7a5a30", (44, 37), (46, 37), (44, 39), (46, 39))
    s.pol([(12, 22), (4, 4 + q * 3), (16, 8), (24, 20)], "#4a90a0").pol([(14, 20), (10, 8 + q * 2), (20, 12)], "#e0c050", False)
    s.pol([(26, 24), (28, 4), (34, 1), (42, 2), (45, 8), (44, 24)], "#2a5a8a")
    for y in (6, 10, 14, 18, 22):
        s.px("#e8c860", *[(x, y) for x in (28, 29, 30, 31, 44)])
    s.el(32, 4, 44, 17, "#c88a58").olho(40, 9, "#101010").lin([(39, 14), (42, 14)], "#8a3a3a").ret(34, 25, 41, 29, "#f4eee0").px("#30506a", *[(x, 27) for x in range(35, 41)])
    s.lin([(33, 5), (42, 4)], "#e8c860", 2)
    return s.fim()


def rei(q, v):
    s = Sprite(70, 76)
    s.ret(8, 10, 40, 62, "#a87a2a").ret(12, 14, 36, 58, "#6a2438").pol([(8, 10), (16, 0), (24, 8), (32, 0), (40, 10)], "#e0b040")
    s.pol([(16, 34), (44, 34), (50, 66 + q), (12, 66 + q)], "#e8dcb8").el(18, 14, 42, 38, "#e8dcb8").ret(24, 21, 42, 29, "#120c14", False)
    s.pol([(17, 24), (17, 12), (23, 18), (30, 8), (37, 18), (43, 12), (43, 24)], "#f0c040").luz("#ff5a7a", (30, 15), (30, 16), (22, 20), (38, 20))
    s.luz("#6affd0", *[(x, y) for x in (29, 30, 37, 38) for y in (24, 25)])
    for y in range(32, 66, 4):
        s.px("#8a7a58", *[(x, y + (x // 5) % 2) for x in range(18, 46, 2) if s.img.getpixel((x, y))[3]])
    s.lin([(42, 40), (56, 36 - q * 2)], "#e8dcb8", 5, True).lin([(56, 12), (56, 70)], "#8a5a2a", 3, True).el(51, 6, 61, 16, "#f0c040").luz("#6affd0", (56, 10), (55, 11), (57, 11), (56, 12))
    s.pol([(16, 60), (2, 66), (0, 74), (66, 74), (68, 70), (46, 62)], "#f4eee0").px("#7a6a50", *[(x, 69 + (x // 6) % 2 * 2) for x in range(6, 62, 2)])
    s.el(30, 66, 38, 74, "#c02838")
    return s.fim()


def lacraia(q, v):
    e = v == "lacraia_expressa"
    n = 9 if e else 6
    s = Sprite(12 + n * 7, 24)
    c = "#3a5a8a" if e else "#a8402a"
    for i in range(n):
        x, y = 3 + i * 7, 8 + (1 if (i + q) % 2 else 0)
        s.lin([(x + 2, y + 8), (x + 1 - q, 22)], "#8a6440", 2).lin([(x + 5, y + 8), (x + 6 + q, 22)], "#6a4a30", 2)
        s.ret(x, y, x + 6, y + 9, c).luz("#ffe08a", (x + 3, y + 3), (x + 4, y + 3))
    x = 3 + n * 7
    s.pol([(x - 1, 6), (x + 4, 6), (x + 7, 12), (x + 7, 18), (x - 1, 18)], tom(c, .12)).luz("#fff8c0", (x + 5, 11), (x + 5, 12), (x + 6, 12))
    s.lin([(x + 2, 6), (x + 6, 1 + q)], "#1a1420").lin([(x + 6, 17), (x + 8, 21 - q)], "#e8e0d0", 2)
    return s.fim()


def estalactideo(q, v):
    s = Sprite(30, 38)
    c = "#8a8494"
    s.ret(3, 0, 27, 3, "#5a5464").pol([(4, 3), (26, 3), (22, 14), (17, 24), (13, 24), (8, 14)], c)
    for i, x in enumerate((8, 12, 18, 22)):
        k = (q if i % 2 else -q) * 2
        s.lin([(x, 14), (x + (x - 15) // 2 + k, 26), (x + (x - 15) // 2 - k, 35)], tom(c, -.1), 3, True)
    s.luz("#ffb03a", (12, 13), (13, 13), (17, 13), (18, 13)).px("#5a5464", (9, 6), (14, 8), (20, 6), (15, 19)).px("#d8c8e8", (7, 30), (23, 30), (12, 32), (18, 32))
    return s.fim()


def coro(q, v):
    s = Sprite(34, 48)
    c = "#ece0e4"
    s.pol([(8, 47), (6, 24), (10, 6), (17, 1), (24, 6), (28, 24), (26, 47)], c)
    for i, (x, y) in enumerate(((13, 4), (7, 12), (18, 13), (11, 21), (20, 23), (8, 31), (17, 33))):
        a = (i + q) % 2
        s.el(x, y, x + 8, y + 9, tom(c, -.05 if i % 2 else .1)).lin([(x + 2, y + 3), (x + 3, y + 3)], "#8a7a98").lin([(x + 5, y + 3), (x + 6, y + 3)], "#8a7a98")
        s.ret(x + 3, y + 5, x + 5, y + 6 + a, "#2a0c1c", False)
    s.luz("#c8a0ff", (30, 8 + q * 2), (31, 7 + q * 2), (31, 6 + q * 2), (3, 18 - q * 2), (3, 17 - q * 2), (4, 16 - q * 2))
    return s.fim()


def semrainha(q, v):
    z = v == "semrainha_cerco"
    k, c = (1.45, "#5a4a2a") if z else (1, "#4a3a5a")
    s = Sprite(int(36 * k), int(28 * k))
    P = lambda *p: [(x * k, y * k) for x, y in p]
    for i, x in enumerate((10, 16, 22)):
        d = q if i % 2 else -q
        s.lin(P((x, 18), (x - 3 + d, 22), (x - 4 + d * 2, 27)), tom(c, -.3), 2 if not z else 3)
    s.el(1 * k, 7 * k, 14 * k, 21 * k, c).el(12 * k, 10 * k, 23 * k, 21 * k, tom(c, .08)).pol(P((21, 9), (28, 7), (32, 12), (30, 19), (22, 19)), c)
    s.lin(P((28, 8), (31, 2), (35, 2 + q)), tom(c, .2)).pol(P((29, 15), (35, 13 - q), (34, 17)), "#c8a878").pol(P((29, 18), (35, 21 + q), (30, 21)), "#c8a878")
    s.px("#08060c", *[(int(x * k), int(y * k)) for x, y in ((5, 12), (6, 13), (9, 15), (17, 14), (18, 14), (26, 12), (27, 12), (27, 13))]).luz("#a0ffb0", (int(26 * k), int(12 * k)))
    if z:
        s.pol([(30, 6), (46, 8), (50, 22), (44, 34), (32, 32)], "#7a6436").px("#2a2010", (36, 14), (42, 18), (38, 26)).luz("#ff8a3a", (45, 15), (45, 16))
    return s.fim()


def quecava(q, v):
    s = Sprite(92, 80)
    c = "#4a3a34"
    s.pol([(6, 79), (10, 44), (26, 20), (50, 12), (72, 22), (84, 46), (88, 79)], c)
    for x, y in ((18, 40), (30, 26), (64, 26), (76, 44), (14, 60), (80, 62)):
        s.pol([(x - 4, y + 4), (x, y - 6), (x + 5, y + 3)], "#7a6a5c")
    s.el(28, 24, 70, 66, "#180c0c", False)
    for r, cor in ((20, "#d8c8a8"), (14, "#b8a888"), (8, "#8a7a60")):
        for i in range(12):
            a = math.radians(i * 30 + q * 15 + r)
            x, y = 49 + math.cos(a) * r, 45 + math.sin(a) * r
            s.pol([(x - 2, y - 2), (x + 2, y - 1), (49 + math.cos(a) * (r - 7), 45 + math.sin(a) * (r - 7)), (x, y + 2)], cor)
    s.luz("#ff7a2a", *[(x, y) for x in (47, 48, 49, 50) for y in (43, 44, 45, 46)])
    for x, d in ((8, -1), (84, 1)):
        s.pol([(x, 50 + q * 3), (x - 8 * d, 60), (x - 2 * d, 78), (x + 6 * d, 74)], tom(c, .12))
        s.px("#e8dcc0", *[(x + 6 * d - i * 3 * d, 77) for i in range(4)], *[(x + 6 * d - i * 3 * d, 78) for i in range(4)])
    s.luz("#ffd45a", (34, 20), (35, 20), (40, 17), (58, 16), (63, 19), (64, 19))
    return s.fim()


def raia(q, v):
    t = v == "raia_trovao"
    k = 1.5 if t else 1
    s = Sprite(int(44 * k), int(26 * k))
    P = lambda *p: [(x * k, y * k) for x, y in p]
    c = "#3a2c6a" if t else "#4a6a9a"
    s.lin(P((14, 14), (6, 16 + q), (0, 12 + q * 3)), "#ffe060", 2)
    s.pol(P((12, 13), (22, 1 + q * 7), (34, 9), (42, 13), (34, 17), (20, 24 - q * 5)), c).pol(P((24, 11), (38, 12), (40, 14), (26, 16)), tom(c, .45), False)
    s.luz("#ffffff", *[(int(x * k), int(y * k)) for x, y in ((37, 11), (38, 11))]).luz("#ffe060", *[(int(x * k), int(y * k)) for x, y in ((20, 9), (22, 12), (19, 15), (23, 17), (28, 9))])
    if t:
        s.lin([(18, 20), (12, 26), (16, 27), (9, 36)], "#fff8a0", 2).luz("#ffffff", (9, 36), (12, 26))
    return s.fim()


def carpideira(q, v):
    s = Sprite(34, 34)
    for x, y, r in ((2, 8, 12), (9, 2, 15), (18, 6, 13)):
        s.el(x, y + q, x + r, y + r - 1 + q, "#9aa8c0")
    s.lin([(12, 10 + q), (15, 11 + q)], "#2a3048").lin([(20, 11 + q), (23, 10 + q)], "#2a3048").el(16, 14 + q, 20, 17 + q, "#2a3048", False)
    s.pol([(8, 6 + q), (17, 0 + q), (26, 5 + q), (20, 6 + q), (13, 6 + q)], "#4a5470")
    for i, x in enumerate((5, 9, 13, 18, 22, 27)):
        y = 21 + (i * 5 + q * 4) % 10
        s.luz("#6ac8ff", (x, y), (x, y + 1))
    return s.fim()


def grifo(q, v):
    f = v == "grifo_ferro"
    k = 1.25 if f else 1
    s = Sprite(int(50 * k), int(40 * k))
    P = lambda *p: [(x * k, y * k) for x, y in p]
    a, b, d = ("#6a7480", "#5a6470", "#8a949e") if f else ("#e0a040", "#f0e8d8", "#a87a4a")
    s.lin(P((6, 24), (1, 18 + q), (3, 13)), a, 2)
    for x, m in ((9, q), (15, -q)):
        s.lin(P((x, 28), (x + m * 2, 38)), tom(a, -.2), int(4 * k), True)
    for x, m in ((30, q), (35, -q)):
        s.lin(P((x, 28), (x + m * 2, 38)), "#d8a030" if not f else b, int(3 * k), True)
    s.pol(P((5, 20), (20, 18), (38, 16), (38, 28), (8, 31)), a)
    if not f:
        s.px("#3a2410", *[(int(x * k), int(y * k)) for x, y in ((9, 23), (13, 26), (16, 21), (11, 28), (19, 25))])
    s.pol(P((24, 20), (10, 2 + q * 7), (22, 5 + q * 5), (28, 1 + q * 8), (35, 18)), d).pol(P((25, 18), (18, 8 + q * 5), (32, 16)), tom(d, .2), False)
    s.pol(P((30, 20), (32, 8), (38, 4), (45, 7), (44, 15), (38, 24)), b).pol(P((43, 8), (49, 11), (47, 16), (43, 13)), "#e8b030" if not f else "#c4ccd2")
    s.pol(P((34, 6), (33, 1), (38, 4)), b).luz("#ff5a4a" if f else "#ffb030", (int(41 * k), int(9 * k)))
    if f:
        s.px("#c05a2a", (12, 28), (24, 30), (38, 24), (46, 14), (30, 12), (18, 34))
    return s.fim()


def marujo(q, v):
    m = v == "marujo_mestre"
    s = Sprite(34 if m else 28, 42 if m else 34)
    c, o = ("#c8a058", 7) if m else ("#d8b878", 0)
    l = 4 if m else 3
    s.lin([(12, 22 + o), (10 - q, 32 + o)], c, l, True).lin([(16, 22 + o), (18 + q, 32 + o)], c, l, True)
    s.pol([(8, 11 + o), (20, 11 + o), (18, 24 + o), (10, 24 + o)], c).lin([(9, 13 + o), (4, 20 + o + q)], c, l, True).lin([(19, 13 + o), (25, 17 + o - q), (24, 22 + o)], c, l, True)
    s.el(9, 2 + o, 19, 12 + o, c)
    for y in range(4 + o, 32 + o, 3):
        s.px("#8a6430", *[(x, y + (x % 3)) for x in range(8, 21) if 0 <= y + x % 3 < s.h and s.img.getpixel((x, y + x % 3))[3]])
    s.el(12, 15 + o, 16, 19 + o, "#a83a3a").px("#101820", (15, 6 + o), (17, 6 + o), (15, 7 + o), (17, 7 + o))
    if m:
        s.pol([(6, 9), (8, 3), (22, 3), (24, 9)], "#1c2c4a").ret(5, 8, 25, 10, "#e0b040").el(13, 4, 17, 8, "#e0b040").luz("#fff8c0", (26, 20), (27, 20))
    else:
        s.ret(8, 1, 19, 3, "#f0f0f4").ret(10, 0, 17, 1, "#3a5a9a")
    return s.fim()


def sereia(q, v):
    s = Sprite(36, 44)
    s.pol([(12, 24), (22, 24), (24, 34), (18, 38 + q), (26, 42), (12, 43), (6, 38), (14, 36)], "#2a7a8a").px("#8af0e0", (16, 28), (19, 31), (15, 33), (20, 35))
    s.pol([(12, 15), (21, 15), (22, 26), (12, 26)], "#5a6470").ret(13, 18, 20, 22, "#1c2a36").luz("#ffb03a", *[(x, 20 + (x + q) % 3 - 1) for x in range(14, 20)])
    s.el(10, 3, 22, 15, "#a8b8c8").luz("#ffffff", (17, 8), (18, 8)).ret(16, 11, 20, 13, "#101820", False).px("#8af0e0", (17, 12), (19, 12))
    for i, x in enumerate((8, 6, 9, 11)):
        s.lin([(13, 3), (x - 2, 10 + i), (x - (q if i % 2 else -q) * 2, 22 + i * 2)], ("#d2423e", "#2c74c9", "#e0a030", "#30a070")[i], 1)
    s.lin([(17, 3), (21, -1)], "#c4ccd2").lin([(21, 17), (29, 13 - q)], "#5a6470", 2)
    for r in (3, 5):
        s.luz("#8af0ff", (29 + r, 12 - r - q), (30 + r, 13 - q), (29 + r, 14 + r - q))
    return s.fim()


def ilha(q, v):
    s = Sprite(110, 66)
    s.pol([(4, 48 + q), (14, 32), (40, 22), (74, 22), (94, 34), (108, 46 + q), (98, 56), (60, 64), (18, 58)], "#4a7a7a")
    s.pol([(12, 34), (40, 20), (72, 20), (90, 32), (60, 30), (36, 32)], "#5a9a4a").pol([(10, 36), (36, 33), (62, 32), (92, 34), (60, 36), (30, 38)], "#e8d8a0")
    for x, y in ((24, 26), (34, 22), (52, 20), (64, 20), (74, 25)):
        s.lin([(x, y), (x + 1, y - 9)], "#7a5a34", 2).pol([(x - 6, y - 7), (x + 1, y - 14 + q), (x + 8, y - 7), (x + 1, y - 9)], "#2f7a3e")
    s.ret(42, 14, 49, 21, "#c88a4a").pol([(40, 14), (45, 8), (51, 14)], "#a83a3a").luz("#ffe08a", (45, 17), (46, 17))
    s.el(84, 40, 94, 48, "#f0f0c8").el(88, 41, 92, 47, "#101820").luz("#ffffff", (90, 42))
    s.lin([(80, 38), (95, 37)], "#2a4a4a", 2).pol([(86, 52), (108, 49 + q), (98, 57), (84, 58)], "#1c2c34").px("#f4f0e0", *[(x, 51 + (x // 2) % 2) for x in range(88, 106, 3)])
    s.px("#c8d8c8", (20, 46), (34, 50), (52, 48), (66, 52), (74, 44), (28, 54), (46, 57)).pol([(30, 58), (22, 65), (44, 62)], "#3a6464")
    return s.fim()


DESENHO = {k: v for k, v in globals().items() if callable(v) and v.__module__ == __name__ and not k.startswith("_")}
DESENHO["pixel"] = DESENHO.pop("pixel_")
