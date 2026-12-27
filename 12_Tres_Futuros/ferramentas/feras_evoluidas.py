"""
feras_evoluidas.py — quem mudou de raça, quem sobrou sozinho e os dois vilões secretos.

  Roxo        os que beberam na coroação (spriggan, bugbear, ogro, troll de pedra, noitibó),
              os cinco mareanos, o último pálido, o casal gremlin e Kooka
  Cemitério   Lupércio Duas-Mortes, Uivado, Geminado (agora criatura) e a segunda via
  Inferno     Danados e os tigres de lava

FIGURAS: id -> fn(), figura inteira. Os povos com o corpo comum da pasta 09 estão em gente_futura.py.
"""
import math
from PIL import Image
from feras_futuras import _camada, _sobe, _curva, _flor, conviva
from feras_cemiterio import PELE, GARRA, _cara
from pixel import tom
import gente
from gente import corpo


def _membro(s, pts, cor, r0, r1):
    """Braço ou perna que afina: círculos ao longo da curva, com a luz da biblioteca no contorno."""
    c = _curva(pts, 10)
    a, b = [], []
    for i, (x, y) in enumerate(c):
        (ax, ay), (bx, by) = c[max(0, i - 1)], c[min(len(c) - 1, i + 1)]
        m = math.hypot(bx - ax, by - ay) or 1
        r = r0 + (r1 - r0) * i / len(c)
        a.append((x - (by - ay) / m * r, y + (bx - ax) / m * r)), b.append((x + (by - ay) / m * r, y - (bx - ax) / m * r))
    s.pol(a + b[::-1], cor)
    x, y = c[-1]
    return s.el(x - r1, y - r1, x + r1, y + r1, cor)


def _garras(s, x, y, lado, n=4, r=7, comp=13, cor="#1c1620", pele=None, abre=.42):
    """Mão aberta, apontada pra baixo, com unhas."""
    if pele:
        s.el(x - r, y - r, x + r, y + r, pele)
    for i in range(n):
        a = math.pi / 2 + lado * .12 + (i - (n - 1) / 2) * abre
        dx, dy = math.cos(a), math.sin(a)
        bx, by = x + dx * r * .7, y + dy * r * .7
        if pele:
            s.lin([(bx, by), (x + dx * (r + comp * .45), y + dy * (r + comp * .45))], pele, 3, True)
        s.pol([(x + dx * (r + comp * .3) - dy * 2, y + dy * (r + comp * .3) + dx * 2), (x + dx * (r + comp * .3) + dy * 2, y + dy * (r + comp * .3) - dx * 2), (x + dx * (r + comp), y + dy * (r + comp))], cor)


def _pelo(s, x0, y0, x1, y1, cor, n=40, comp=4, semente=3):
    """Tufos curtos, só onde já existe corpo."""
    for i in range(n):
        a = (i * 7919 + semente * 104729) % 9973 / 9973
        b = (i * 6151 + semente * 7307) % 8191 / 8191
        x, y = round(x0 + (x1 - x0) * a), round(y0 + (y1 - y0) * b)
        if 0 <= x < s.w and 0 <= y < s.h and s.img.getpixel((x, y))[3]:
            for k in range(comp):
                if 0 <= y + k < s.h and s.img.getpixel((min(s.w - 1, x + k // 2), y + k))[3]:
                    s.px(tom(cor, .24 if i % 2 else -.38), (min(s.w - 1, x + k // 2), y + k))


def _ogham(s, x, y, tracos, cor, passo=5):
    """Uma haste com entalhes: 1 à direita, 2 à esquerda, 3 atravessado."""
    s.lin([(x, y), (x, y + passo * len(tracos))], tom(cor, -.5), 3)
    pts = [(x, y + k) for k in range(passo * len(tracos) + 1)]
    for i, t in enumerate(tracos):
        yy = y + 2 + i * passo
        for k in range(1, 5):
            pts += ([(x + k, yy)] if t in (1, 3) else []) + ([(x - k, yy)] if t in (2, 3) else [])
    s.luz(cor, *pts)


# ---------------------------------------------------------------- Roxo: quem bebeu
def _spriggan(casca, clara, aura, folha, folha2, retorcido=0):
    """Três metros de árvore sagrada: galhada, coroa, runas fundas e luz nas fendas."""
    W, H = 176, 196
    base = _camada(W, H)
    # galhada de cervo, com folhas que não caem
    g = _camada(W, H)
    pontas = []
    for d in (-1, 1):
        tronco = _curva([(88 + d * 9, 48), (88 + d * 22, 36), (88 + d * 42, 28 + retorcido), (88 + d * 56, 22)], 10)
        _membro(g, [(88 + d * 9, 48), (88 + d * 22, 36), (88 + d * 42, 28 + retorcido), (88 + d * 56, 22)], clara, 5, 1.6)
        for i, (dx, dy) in ((9, (2, -21)), (17, (6, -18)), (24, (6, -15)), (31, (14, -8))):
            x, y = tronco[min(i, len(tronco) - 1)]
            _membro(g, [(x, y), (x + d * dx * .5, y + dy * .6), (x + d * dx, y + dy)], clara, 2.6, 1)
            pontas.append((x + d * dx, y + dy))
        pontas.append((88 + d * 56, 22))
    _sobe(base, g)
    f = _camada(W, H)
    for i, (x, y) in enumerate(pontas):
        for k in range(4):
            a = i * 1.3 + k * 1.57
            fx, fy = x + math.cos(a) * 5, y + math.sin(a) * 4
            f.pol([(fx - 3, fy), (fx, fy - 4), (fx + 4, fy - 1), (fx, fy + 3)], folha if (i + k) % 3 else folha2)
        f.luz(tom(aura, .3), (round(x), round(y)))
    _sobe(base, f)
    # capa de musgo e raiz
    c = _camada(W, H).pol([(58, 74), (118, 74), (142, 150), (132, 142), (128, 170), (116, 154), (106, 178), (70, 178), (60, 154), (48, 170), (44, 142), (34, 150)], tom(folha, -.45))
    for x in range(44, 136, 9):
        c.lin(_curva([(x, 96 + (x % 4) * 6), (x + (x - 88) * .1, 128), (x + (x - 88) * .2, 160)], 5), tom(folha, -.15), 2)
    _sobe(base, c)
    # pernas de raiz
    for d in (-1, 1):
        p = _camada(W, H)
        _membro(p, [(88 + d * 11, 122), (88 + d * 19, 146), (88 + d * 16, 170), (88 + d * 20, 184)], tom(casca, -.08), 11, 8)
        for k, (dx, dy) in enumerate(((-13, 8), (-4, 10), (6, 10), (17, 7))):
            _membro(p, [(88 + d * 20, 180), (88 + d * (20 + dx * .6), 186), (88 + d * (20 + dx), 183 + dy)], tom(casca, -.08), 5, 1.6)
        p.lin(_curva([(88 + d * 14, 132), (88 + d * 21, 150), (88 + d * 17, 172)], 6), tom(casca, -.45), 2)
        p.luz(aura, *[(round(x), round(y)) for x, y in _curva([(88 + d * 11, 134), (88 + d * 16, 148), (88 + d * 12, 168)], 7)[::1]])
        _sobe(base, p)
    # tronco
    t = _camada(W, H)
    t.pol(_curva([(54, 70), (68, 60), (88, 64), (108, 60), (122, 70), (114, 96), (108, 114), (112, 132), (88, 138), (64, 132), (68, 114), (62, 96), (54, 70)], 5), casca)
    for x in (66, 74, 101, 110):
        t.lin(_curva([(x, 68), (x + (88 - x) * .25, 94), (x + (88 - x) * .1, 130)], 6), tom(casca, -.42), 2).lin(_curva([(x + 3, 70), (x + 3 + (88 - x) * .25, 94), (x + 3 + (88 - x) * .1, 128)], 6), tom(casca, .22), 1)
    fenda = _curva([(88, 70), (84, 82), (91, 94), (86, 108), (89, 132)], 8)        # a fenda por onde sai a luz
    t.lin(fenda, tom(aura, -.45), 7).lin(fenda, aura, 4).luz("#ffffff", *[(round(x), round(y)) for x, y in fenda])
    for y0, dx in ((80, -13), (92, 14), (104, -12), (118, 11)):
        r = _curva([(88, y0), (88 + dx * .6, y0 - 4), (88 + dx, y0 - 1)], 4)
        t.lin(r, tom(aura, -.35), 3).luz(aura, *[(round(x), round(y)) for x, y in r])
    _ogham(t, 71, 74, (1, 3, 2, 1, 1), aura), _ogham(t, 106, 74, (3, 1, 2, 3, 2), aura)
    _sobe(base, t)
    # braços
    for d in (-1, 1):
        b = _camada(W, H)
        _membro(b, [(88 + d * 32, 74), (88 + d * 47, 92), (88 + d * 49, 114), (88 + d * 57, 132)], casca, 9.5, 6)
        _garras(b, 88 + d * 57, 134, d, 5, 6, 17, tom(casca, -.35), casca, .36)
        b.lin(_curva([(88 + d * 34, 80), (88 + d * 46, 96), (88 + d * 48, 116)], 6), tom(casca, -.45), 2)
        _ogham(b, 88 + d * 47, 96, (3, 1, 2, 3), aura, 4)
        _sobe(base, b)
        o = _camada(W, H)                                                           # ombreira de casca, com musgo e galho
        o.pol(_curva([(88 + d * 22, 72), (88 + d * 26, 58), (88 + d * 40, 54), (88 + d * 50, 64), (88 + d * 47, 78), (88 + d * 34, 82), (88 + d * 22, 72)], 5), tom(casca, .08)).pol([(88 + d * 26, 60), (88 + d * 38, 53), (88 + d * 49, 62), (88 + d * 40, 64), (88 + d * 32, 66)], folha)
        _membro(o, [(88 + d * 46, 62), (88 + d * 54, 50), (88 + d * 60, 46)], clara, 3, 1)
        o.pol([(88 + d * 58, 48), (88 + d * 64, 42), (88 + d * 62, 50)], folha2)
        _sobe(base, o)
    # cabeça: máscara de casca, barba de raiz, coroa trançada
    h = _camada(W, H)
    for i, x in enumerate((76, 82, 88, 94, 100)):
        _membro(h, [(x, 58), (x + (x - 88) * .15, 70), (x + (x - 88) * .3 + (-1) ** i * 2, 80 + (2 - abs(i - 2)) * 6)], tom(clara, -.12 if i % 2 else .05), 3.4, 1)
    h.pol([(74, 38), (88, 32), (102, 38), (104, 50), (98, 62), (88, 68), (78, 62), (72, 50)], tom(casca, .14)).lin([(88, 40), (88, 56)], tom(casca, -.35), 2).lin([(79, 42), (83, 60)], tom(casca, -.3)).lin([(97, 42), (93, 60)], tom(casca, -.3))
    for d in (-1, 1):
        h.pol([(88 + d * 4, 50), (88 + d * 12, 45), (88 + d * 13, 49), (88 + d * 6, 53)], "#140c10", False).luz(aura, *[(88 + d * k, 49 if k > 8 else 50) for k in range(6, 12)]).luz("#ffffff", (88 + d * 8, 50), (88 + d * 9, 49))
        h.lin([(88 + d * 3, 47), (88 + d * 14, 41)], tom(casca, -.4), 2)
    h.lin([(82, 60), (88, 62), (94, 60)], "#140c10", 2)
    for i, x in enumerate((74, 80, 88, 96, 102)):
        _membro(h, [(x, 38), (x + (x - 88) * .15, 30), (x + (x - 88) * .32, 22 - (2 - abs(i - 2)) * 3)], clara, 2.8, .9)
    h.lin(_curva([(72, 40), (80, 36), (88, 38), (96, 36), (104, 40)], 5), tom(clara, .2), 3, True)
    h.luz(aura, (88, 34), (87, 35), (89, 35), (88, 36)).luz("#ffffff", (88, 35))
    _sobe(base, h)
    # pétalas de luz
    l = _camada(W, H)
    for i in range(22):
        a, r = i * 2.4, 58 + (i * 17) % 27
        x, y = round(88 + math.cos(a) * r), round(88 + math.sin(a) * r * .98)
        if 2 < x < W - 3 and 2 < y < H - 3 and not base.img.getpixel((x, y))[3]:
            l.luz(aura, (x, y), (x + 1, y)).luz("#ffffff", (x, y - 1)) if i % 2 else l.luz(tom(aura, .3), (x, y))
    base.img = Image.alpha_composite(base.img, l.img)
    return base.img


def spriggan(q=0):
    return _spriggan("#5a2c28", "#8a5240", "#ffd45a", "#3a6a42", "#8ad06a", -4)


def spriggan_carvalho(q=0):
    return _spriggan("#b8a88c", "#e4d8bc", "#a8e4ff", "#5a8a4a", "#f0d878", 3)


def bugbear(q=0):
    base = _camada(118, 132)
    p, m = "#a8582a", "#7a3a1c"
    s = _camada(118, 132)
    for d in (-1, 1):
        _membro(s, [(59 + d * 12, 82), (59 + d * 18, 100), (59 + d * 15, 118)], tom(p, -.15), 11, 8)
        s.el(59 + d * 17 - 11, 114, 59 + d * 17 + 11, 127, tom(p, -.2))
        for k in (-7, 0, 7):
            s.pol([(59 + d * 17 + k - 2, 122), (59 + d * 17 + k + 2, 122), (59 + d * 17 + k, 130)], "#f0e4c8")
    s.pol([(38, 78), (80, 78), (86, 104), (72, 98), (59, 108), (46, 98), (32, 104)], "#3a4668").lin([(38, 80), (80, 80)], "#e0a030", 4).ret(54, 77, 64, 85, "#c4ccd2")
    _pelo(s, 28, 84, 90, 122, p, 70, 4)
    _sobe(base, s)
    for d in (-1, 1):
        b = _camada(118, 132)
        _membro(b, [(59 + d * 27, 48), (59 + d * 42, 64), (59 + d * 41, 84)], p, 11, 8.5)
        _garras(b, 59 + d * 41, 88, d, 4, 8, 13, "#f0e4c8", m)
        _pelo(b, 4, 40, 114, 92, p, 90, 4, 5)
        _sobe(base, b)
    t = _camada(118, 132).pol(_curva([(30, 50), (42, 38), (59, 42), (76, 38), (88, 50), (84, 72), (78, 84), (59, 86), (40, 84), (34, 72), (30, 50)], 5), p).pol([(46, 48), (72, 48), (68, 80), (50, 80)], tom(p, .2))
    _pelo(t, 28, 38, 90, 86, p, 120, 5, 9)
    t.lin([(34, 44), (80, 80)], "#4a3020", 5, True).ret(55, 60, 63, 68, "#c4ccd2")
    _sobe(base, t)
    h = _camada(118, 132)
    for d in (-1, 1):                                                               # orelha de morcego
        h.pol([(59 + d * 12, 26), (59 + d * 38, 2), (59 + d * 36, 18), (59 + d * 30, 20), (59 + d * 28, 30), (59 + d * 14, 38)], p).pol([(59 + d * 16, 27), (59 + d * 33, 9), (59 + d * 24, 28), (59 + d * 16, 34)], "#c88068", False)
    h.el(40, 14, 78, 50, p).pol([(42, 24), (46, 8), (54, 14), (59, 4), (64, 14), (72, 8), (76, 24), (59, 20)], m).pol([(44, 34), (74, 34), (72, 50), (59, 56), (46, 50)], tom(p, .22))
    h.el(54, 32, 64, 39, "#2a1418").lin([(49, 45), (69, 45)], "#2a0c10", 3).pol([(49, 45), (53, 45), (51, 38)], "#f8f0dc").pol([(65, 45), (69, 45), (67, 38)], "#f8f0dc").px("#f8f0dc", (56, 46), (59, 46), (62, 46))
    for d in (-1, 1):
        h.el(59 + d * 10 - 4, 23, 59 + d * 10 + 4, 30, "#1a0c10", False).luz("#ffd84a", *[(59 + d * 10 + a, 26 + b) for a in (-1, 0, 1) for b in (0, 1)]).lin([(59 + d * 4, 23), (59 + d * 16, 18)], m, 3)
    _pelo(h, 40, 12, 78, 34, p, 40, 3, 2)
    _sobe(base, h)
    return base.img


def ogro(q=0):
    base = _camada(148, 144)
    p = "#8a5a8e"
    s = _camada(148, 144)
    for d in (-1, 1):
        _membro(s, [(74 + d * 20, 100), (74 + d * 25, 116), (74 + d * 23, 130)], tom(p, -.18), 14, 11)
        s.el(74 + d * 25 - 15, 125, 74 + d * 25 + 15, 140, tom(p, -.22))
        for k in (-9, -2, 5):
            s.el(74 + d * 25 + k - 1, 133, 74 + d * 25 + k + 4, 139, "#e8d8c0", False)
    s.pol([(38, 92), (110, 92), (116, 122), (74, 130), (32, 122)], "#4a3828")
    _sobe(base, s)
    b = _camada(148, 144)
    _membro(b, [(34, 58), (17, 76), (20, 98)], p, 14, 11), b.el(8, 92, 34, 114, p)
    for k in (12, 18, 24, 30):
        b.lin([(k, 104), (k, 113)], tom(p, -.4), 2)
    b.lin([(20, 90), (22, 142)], "#7a5030", 5, True).el(11, 130, 33, 143, "#a87848").el(15, 133, 29, 141, "#7a5030", False)          # a colher
    _sobe(base, b)
    b = _camada(148, 144)
    b.pol([(100, 26), (142, 26), (138, 50), (104, 50)], "#3a4048").el(98, 20, 144, 34, "#5a646e").el(103, 23, 139, 31, "#d88a3a").luz("#ffe0a0", (112, 26), (122, 27), (131, 26)).lin([(116, 18), (114, 12), (118, 6)], "#e8e4f0", 2).lin([(126, 17), (129, 10), (126, 3)], "#e8e4f0", 2)
    _membro(b, [(112, 58), (134, 70), (131, 52)], p, 14, 10), b.el(119, 42, 142, 60, p)
    for k in (124, 130, 136):
        b.lin([(k, 44), (k, 54)], tom(p, -.4), 2)
    _sobe(base, b)
    t = _camada(148, 144).pol(_curva([(28, 58), (44, 44), (74, 48), (104, 44), (120, 58), (120, 92), (104, 112), (74, 118), (44, 112), (28, 92), (28, 58)], 5), p)
    t.el(36, 66, 112, 118, tom(p, .16)).pol([(52, 52), (96, 52), (104, 108), (74, 116), (44, 108)], "#f0e8dc").lin([(52, 52), (46, 44)], "#d8ccb8", 4).lin([(96, 52), (102, 44)], "#d8ccb8", 4).ret(58, 90, 90, 104, "#e0d4c0").lin([(58, 90), (90, 90)], "#c86a7a", 2)
    for x, y, c in ((62, 66, "#c84a3a"), (84, 74, "#d89a3a"), (70, 80, "#c84a3a"), (91, 62, "#6a8a3a")):
        t.el(x - 3, y - 2, x + 3, y + 3, c, False)
    _sobe(base, t)
    h = _camada(148, 144)
    for d in (-1, 1):
        h.pol([(74 + d * 20, 24), (74 + d * 36, 16), (74 + d * 32, 30), (74 + d * 20, 36)], p).pol([(74 + d * 11, 10), (74 + d * 19, -2 + 4), (74 + d * 19, 15)], "#e8dcc0")
    h.el(51, 6, 97, 50, p).pol([(50, 34), (98, 34), (94, 50), (74, 58), (54, 50)], tom(p, .14)).pol([(60, 8), (68, 0), (74, 7), (80, 0), (88, 8), (74, 13)], "#3a2440")
    h.pol([(57, 40), (91, 40), (86, 49), (62, 49)], "#3a0c18", False)
    for d in (-1, 1):
        h.pol([(74 + d * 9, 47), (74 + d * 16, 47), (74 + d * 17, 29)], "#f8f0dc").el(74 + d * 10 - 4, 21, 74 + d * 10 + 4, 28, "#f8f4e8", False).ret(74 + d * 10 - 1, 23, 74 + d * 10 + 1, 26, "#2a1020", False).lin([(74 + d * 4, 21), (74 + d * 16, 18)], tom(p, -.45), 3)
    h.el(67, 27, 81, 37, tom(p, -.12)).px("#3a1a34", (71, 34), (77, 34))
    _sobe(base, h)
    return base.img


def trollpedra(q=0):
    base = _camada(140, 142)
    r, q1, mg = "#7a8088", "#c8b8e8", "#5a8a42"

    def bloco(s, pts, k=0):
        s.pol(pts, tom(r, k))
        cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
        s.lin([pts[0], (cx, cy), pts[len(pts) // 2]], tom(r, k - .3)).lin([(cx, cy), pts[1]], tom(r, k + .3))
    s = _camada(140, 142)
    for d in (-1, 1):
        bloco(s, [(70 + d * 8, 94), (70 + d * 30, 92), (70 + d * 34, 112), (70 + d * 12, 116)], -.1), bloco(s, [(70 + d * 9, 114), (70 + d * 34, 110), (70 + d * 42, 137), (70 + d * 6, 137)], -.02)
    _sobe(base, s)
    for d in (-1, 1):
        s = _camada(140, 142)
        bloco(s, [(70 + d * 32, 44), (70 + d * 52, 46), (70 + d * 58, 70), (70 + d * 40, 76)]), bloco(s, [(70 + d * 40, 72), (70 + d * 60, 68), (70 + d * 66, 100), (70 + d * 42, 102)], .05)
        bloco(s, [(70 + d * 40, 100), (70 + d * 66, 98), (70 + d * 67, 118), (70 + d * 54, 124), (70 + d * 38, 116)], -.08)
        for k in (46, 54, 61):
            s.lin([(70 + d * k, 110), (70 + d * k, 121)], tom(r, -.5), 2)
        _sobe(base, s)
    s = _camada(140, 142)
    bloco(s, [(28, 46), (48, 34), (92, 34), (112, 46), (104, 82), (92, 100), (48, 100), (36, 82)], .02)
    s.pol([(48, 60), (68, 52), (72, 76), (54, 82)], tom(r, .1)).pol([(74, 54), (94, 60), (88, 84), (74, 78)], tom(r, -.1))
    s.pol([(26, 46), (46, 32), (58, 36), (50, 46), (54, 56), (42, 50), (34, 58)], mg).pol([(114, 46), (98, 33), (86, 35), (94, 45), (104, 47), (106, 56)], mg)
    for x, y in ((38, 40), (100, 39), (32, 47)):
        _flor(s, x, y, "#f4e0f8")
    f = _curva([(70, 56), (66, 66), (74, 74), (68, 86), (71, 98)], 6)
    s.lin(f, tom(q1, -.5), 4).luz(q1, *[(round(a), round(b)) for a, b in f])
    _sobe(base, s)
    for x, y, a, k in ((30, 40, -.5, 24), (40, 34, -.25, 30), (104, 34, .28, 28), (113, 42, .55, 22), (96, 32, .1, 20)):   # quartzo nas costas
        c = _camada(140, 142)
        dx, dy = math.sin(a), -math.cos(a)
        c.pol([(x - 5, y), (x + 5, y), (x + dx * k * .8 + 5, y + dy * k * .8), (x + dx * k, y + dy * k), (x + dx * k * .8 - 4, y + dy * k * .8)], q1).luz("#ffffff", (round(x + dx * k * .7), round(y + dy * k * .7)))
        _sobe(base, c)
    h = _camada(140, 142)
    for d in (-1, 1):
        h.pol([(70 + d * 18, 26), (70 + d * 36, 12), (70 + d * 38, 24), (70 + d * 20, 38)], tom(r, .04)).lin([(70 + d * 21, 29), (70 + d * 34, 18)], tom(r, -.4))
    bloco(h, [(50, 20), (60, 12), (80, 12), (90, 20), (92, 40), (82, 50), (58, 50), (48, 40)], .1)
    h.pol([(50, 21), (60, 11), (80, 11), (90, 21), (80, 18), (72, 23), (62, 17)], mg).ret(52, 26, 88, 29, tom(r, -.35)).pol([(64, 28), (76, 28), (78, 40), (62, 40)], tom(r, .2)).lin([(56, 44), (84, 44)], "#2a2e34", 2).ret(60, 40, 63, 44, "#e8e0f0", False).ret(77, 40, 80, 44, "#e8e0f0", False)
    for d in (-1, 1):
        h.luz(q1, *[(70 + d * 12 + a, 32 + b) for a in (-2, -1, 0, 1) for b in (0, 1)]).luz("#ffffff", (70 + d * 12, 32))
    _sobe(base, h)
    return base.img


def noitibo(q=0):
    """Metade de cada lado: fica em pé, usa casaco e tem mão, como gente; tem disco, bico, pena e pé de ave."""
    W, H = 150, 150
    base = _camada(W, H)
    p, casaco, claro, luz, osso = "#8c94c0", "#34345c", "#d8dcf4", "#f4f0d0", "#c8b48a"
    for d in (-1, 1):                                                                   # asas, saindo das costas
        a = _camada(W, H)
        for fila, (n, comp, k) in enumerate(((8, 68, -.3), (7, 52, -.1), (6, 34, .14))):
            for i in range(n):
                g = math.radians(-46 + i * (124 / n) + fila * 6)
                l = comp * (1 - .025 * i)
                x, y = 75 + d * 11, 60
                nx, ny = -math.sin(g) * 5.5, math.cos(g) * 5.5
                a.pol([(x, y), (x + d * (math.cos(g) * l * .7 + nx), y + math.sin(g) * l * .7 + ny), (x + d * math.cos(g) * l, y + math.sin(g) * l), (x + d * (math.cos(g) * l * .7 - nx), y + math.sin(g) * l * .7 - ny)], tom(p, k))
                if fila < 2 and i % 2:
                    a.luz(luz, (round(x + d * math.cos(g) * l * .86), round(y + math.sin(g) * l * .86)))
        _sobe(base, a)
    s = _camada(W, H).pol([(60, 104), (90, 104), (97, 134), (86, 126), (75, 141), (64, 126), (53, 134)], tom(p, -.35))         # cauda
    for d in (-1, 1):                                                                   # coxa de pena, canela e garra de ave
        s.pol(_curva([(75 + d * 3, 104), (75 + d * 17, 104), (75 + d * 15, 120), (75 + d * 9, 127), (75 + d * 5, 119), (75 + d * 3, 104)], 4), tom(p, .08))
        x = 75 + d * 10
        s.lin([(x, 124), (x + d, 140)], osso, 4, True)
        for k in (-8, 0, 8):
            s.lin([(x + d, 139), (x + d + k, 146)], osso, 3, True).px("#241a2c", (x + d + k, 147), (x + d + k, 148))
    _sobe(base, s)
    for d in (-1, 1):                                                                   # braço de gente coberto de pena, mão de quatro dedos
        s = _camada(W, H)
        _membro(s, [(75 + d * 16, 62), (75 + d * 25, 78), (75 + d * 22, 94)], p, 6.5, 4.5)
        for k in range(5):
            x, y = 75 + d * (18 + min(k, 3) * 2), 62 + k * 6
            s.pol([(x, y), (x + d * 8, y + 3), (x + d * 6, y + 13), (x + d, y + 8)], tom(p, .22 if k % 2 else -.12))
        s.el(75 + d * 22 - 4, 93, 75 + d * 22 + 4, 101, osso)
        for k in (-4, -1, 2, 5):
            s.lin([(75 + d * 22 + k * .7, 98), (75 + d * 22 + k, 107)], osso, 2).px("#241a2c", (round(75 + d * 22 + k), 108), (round(75 + d * 22 + k), 109))
        _sobe(base, s)
    s = _camada(W, H).pol(_curva([(57, 60), (75, 52), (93, 60), (91, 82), (96, 114), (85, 108), (80, 112), (75, 96), (70, 112), (65, 108), (54, 114), (59, 82), (57, 60)], 5), casaco)        # casaco aberto
    s.pol(_curva([(65, 58), (85, 58), (84, 80), (75, 104), (66, 80), (65, 58)], 4), claro)
    for y in range(64, 98, 6):
        for x in range(68 + (y // 6 % 2) * 3, 83, 6):
            if s.img.getpixel((x, y))[:3] != (52, 52, 92):
                s.lin([(x - 2, y), (x, y + 2), (x + 2, y)], tom(p, -.05))
    s.lin([(59, 84), (91, 84)], "#c8ccd8", 3).el(71, 80, 79, 88, "#f0ecd8").luz("#ffffff", (74, 83), (75, 82))
    for d in (-1, 1):
        for y in (68, 76, 94, 102):
            s.luz(luz, (75 + d * 13, y))
        for k in range(4):                                                              # gola de pluma
            s.pol([(75 + d * k * 5, 56 + k), (75 + d * (k * 5 + 6), 55 + k), (75 + d * (k * 5 + 4), 68 - k)], tom(claro, -.1 * (k % 2)))
    _sobe(base, s)
    h = _camada(W, H)
    for d in (-1, 1):
        h.pol([(75 + d * 10, 14), (75 + d * 25, 1), (75 + d * 21, 24)], p)
    h.pol(_curva([(54, 30), (59, 14), (75, 7), (91, 14), (96, 30), (92, 46), (84, 54), (75, 58), (66, 54), (58, 46), (54, 30)], 5), p)
    for d in (-1, 1):                                                                   # pluma da bochecha, caída como cabelo
        for k in range(3):
            h.pol([(75 + d * (20 - k * 3), 36 + k * 6), (75 + d * (28 - k * 4), 50 + k * 5), (75 + d * (15 - k * 3), 46 + k * 5)], tom(p, .16 - .12 * k))
    h.el(58, 14, 92, 46, "#9aa0c8").el(61, 17, 89, 43, "#f0f0fa").el(67, 22, 83, 38, "#d0d8f4", False)                  # o disco
    for i in range(12):
        a = i * math.pi / 6
        h.luz(luz, (round(75 + math.cos(a) * 14.5), round(30 + math.sin(a) * 13.5)))
    h.luz("#ffffff", *[(75 + a, 30 + b) for a in (-1, 0, 1) for b in (-1, 0, 1)]).lin([(65, 21), (71, 19)], "#ffffff", 2).pol([(70, 43), (80, 43), (77, 50), (75, 54), (73, 50)], osso).lin([(71, 46), (79, 46)], tom(osso, -.35))
    _sobe(base, h)
    return base.img


# ---------------------------------------------------------------- Roxo: quem sobrou
def _mareano(pele, barb, luz, roupa, extra):
    s = _camada(92, 108)
    for d in (-1, 1):
        s.lin([(46 + d * 7, 70), (46 + d * 9, 97)], tom(roupa, -.35), 9, True).pol([(46 + d * 5, 95), (46 + d * 13, 95), (46 + d * 20, 104), (46 + d * 3, 104)], barb)
    s.pol(_curva([(29, 48), (46, 42), (63, 48), (60, 68), (62, 78), (30, 78), (32, 68), (29, 48)], 5), roupa)
    for d in (-1, 1):
        _membro(s, [(46 + d * 15, 50), (46 + d * 23, 62), (46 + d * 22, 74)], pele, 5, 4), s.pol([(46 + d * 24, 56), (46 + d * 33, 64), (46 + d * 25, 70)], barb)
        s.pol([(46 + d * 13, 24), (46 + d * 30, 10), (46 + d * 27, 24), (46 + d * 32, 34), (46 + d * 14, 38)], barb).lin([(46 + d * 15, 27), (46 + d * 28, 14)], tom(barb, .35)).lin([(46 + d * 15, 31), (46 + d * 28, 32)], tom(barb, .35))
    s.pol([(38, 16), (46, 2), (54, 16)], barb).el(30, 10, 62, 44, pele).el(36, 28, 56, 44, tom(pele, .18))
    for d in (-1, 1):
        s.el(46 + d * 8 - 4, 22, 46 + d * 8 + 4, 31, "#0a1830", False).luz("#ffffff", (46 + d * 8 - 1, 24)).luz(luz, (46 + d * 8 + 1, 28), (46 + d * 14, 34), (46 + d * 12, 38), (46 + d * 13, 18))
    s.lin([(42, 38), (50, 38)], tom(pele, -.5))
    extra(s)
    return s.fim()


def austral(q=0):
    def e(s):
        s.pol([(28, 44), (64, 44), (62, 52), (46, 56), (30, 52)], "#f0ece0").px("#c8c0b0", *[(30 + i * 3, 48 + i % 3) for i in range(11)]).lin([(74, 28), (70, 104)], "#9a7048", 3, True)
        s.pol([(66, 90), (76, 91), (80, 106), (60, 105)], "#d8b060")
        for x in (64, 68, 72, 76):
            s.lin([(x + 1, 93), (x, 105)], "#9a7030")
        s.pol([(12, 66), (28, 62), (30, 76), (14, 80)], "#f4c8d0").lin([(13, 71), (29, 67)], "#ffffff", 2)      # as toalhas da mãe
    return _mareano("#7ab0c8", "#e0eef4", "#b8f4ff", "#3a5a78", e)


def glacial(q=0):
    def e(s):
        for x, y, k in ((30, 46, 14), (38, 43, 9), (62, 46, 15), (54, 43, 9), (28, 58, 8), (64, 60, 9)):
            s.pol([(x - 4, y + 5), (x + 4, y + 5), (x + (x - 46) * .25, y - k)], "#d8f4ff").luz("#ffffff", (x, y))
        for x in (34, 40, 46, 52, 58):
            s.pol([(x - 2, 78), (x + 2, 78), (x, 88 + x % 5)], "#d8f4ff")
        s.luz("#6af0ff", *[(46 + a, 58 + b) for a in (-1, 0, 1) for b in range(-3, 4)], (43, 58), (44, 58), (48, 58), (49, 58)).pol([(38, 12), (42, 3), (46, 10), (50, 3), (54, 12)], "#d8f4ff")
        s.pol([(66, 70), (76, 70), (72, 78), (72, 84), (75, 86), (67, 86), (70, 84), (70, 78)], "#e8f4fa").luz("#ffffff", (68, 72))
    return _mareano("#3a5a9a", "#8ab0e8", "#6af0ff", "#1c2c5a", e)


def atlante(q=0):
    def e(s):
        s.lin([(30, 18), (62, 32)], "#1a1420", 2).el(49, 21, 59, 32, "#1a1420").pol([(24, 14), (30, 4), (46, 0), (62, 4), (68, 14), (56, 12), (46, 15), (36, 12)], "#2a3458").lin([(26, 13), (36, 10), (46, 13), (56, 10), (66, 13)], "#e0b050", 2).luz("#fff0c0", (46, 6), (45, 7), (47, 7), (46, 8))
        for y in (54, 61, 68):
            s.el(44, y, 48, y + 4, "#e0b050")
        s.ret(26, 46, 36, 50, "#e0b050").ret(56, 46, 66, 50, "#e0b050").pol([(20, 74), (32, 70), (36, 84), (24, 88)], "#f0e4c4").lin([(24, 77), (31, 75)], "#8a6a4a").lin([(25, 81), (32, 79)], "#8a6a4a").el(28, 81, 33, 86, "#b03040", False)
    return _mareano("#3a8a90", "#2a5a7a", "#8ff0ff", "#2a3458", e)


def indico(q=0):
    def e(s):
        s.pol([(28, 44), (64, 44), (72, 92), (60, 86), (46, 94), (32, 86), (20, 92)], "#c87a3a").pol([(40, 46), (52, 46), (54, 80), (38, 80)], "#e8d8b0").lin([(28, 45), (46, 52), (64, 45)], "#8a4a20", 3).lin([(16, 22), (18, 104)], "#7a5a38", 3, True).luz("#8ff0ff", (16, 20), (15, 21), (17, 21))
    g = _camada(92, 108)                                                              # o mar de casa, nas costas
    g.pol(_curva([(52, 30), (72, 24), (88, 36), (89, 64), (80, 82), (60, 82), (52, 60), (52, 30)], 5), "#a8d8e8").pol(_curva([(54, 42), (70, 38), (87, 44), (88, 64), (79, 80), (61, 80), (54, 60), (54, 42)], 5), "#2a7ab0", False).ret(66, 14, 78, 27, "#a8d8e8").ret(67, 9, 77, 16, "#9a7048")
    g.pol([(72, 58), (80, 54), (84, 58), (80, 62)], "#f0a03a", False).pol([(72, 58), (68, 54), (68, 62)], "#f0a03a", False).luz("#ffffff", (62, 40), (63, 48), (83, 50), (76, 46)).el(70, 72, 76, 77, "#f4d8c8", False)
    base = _camada(92, 108)
    _sobe(base, g)
    base.img = Image.alpha_composite(base.img, _mareano("#5a78b8", "#b06ab0", "#ffd890", "#c87a3a", e))
    return base.img


def tritao(q=0):
    """Cinco metros, barba de coral, tridente, trono de coluna caída e a corte de caranguejos."""
    W, H = 190, 190
    base = _camada(W, H)
    p, esc, ouro, coral = "#2f7a9a", "#1f5a5e", "#e0b050", "#e0604a"
    t = _camada(W, H)
    for x in (40, 128):
        t.ret(x, 60, x + 22, 158, "#c8c0a8").ret(x - 4, 52, x + 26, 62, "#d8d0b8")
        for k in (5, 11, 17):
            t.lin([(x + k, 64), (x + k, 156)], "#9a927c")
    t.pol([(32, 150), (158, 150), (168, 184), (22, 184)], "#a8a08a").lin([(28, 166), (162, 166)], "#7a745f", 2).pol([(40, 52), (48, 40), (58, 46), (62, 52)], "#c8c0a8")
    for x, y in ((44, 76), (134, 92), (140, 132), (48, 128), (36, 172), (150, 176)):
        t.pol([(x, y), (x + 6, y - 8), (x + 9, y), (x + 14, y - 4), (x + 11, y + 6)], "#3a7a5a")
    _sobe(base, t)
    c = _camada(W, H)
    _membro(c, [(92, 104), (100, 134), (130, 146), (150, 164), (138, 178), (112, 176)], esc, 24, 8)
    for i, (x, y) in enumerate(_curva([(92, 112), (100, 136), (128, 148), (146, 164)], 7)):
        c.lin([(x - 9, y - 2), (x, y + 4), (x + 9, y - 2)], tom(esc, .35 if i % 2 else -.35), 2)
    c.pol([(116, 172), (96, 158), (84, 164), (94, 174), (80, 186), (100, 187), (116, 182)], "#4ab0a0").lin([(114, 175), (92, 164)], tom(esc, -.2)).lin([(114, 178), (88, 183)], tom(esc, -.2))
    _sobe(base, c)
    b = _camada(W, H)                                                                 # o braço do tridente
    _membro(b, [(122, 66), (146, 78), (156, 62)], p, 12, 9)
    _sobe(base, b)
    d = _camada(W, H).lin([(158, 30), (158, 182)], ouro, 5, True).pol([(154, 32), (162, 32), (158, 2)], ouro).lin([(140, 34), (176, 34)], ouro, 5, True)
    for x, k in ((140, -1), (176, 1)):
        d.lin([(x, 34), (x, 14)], ouro, 5, True).pol([(x - 5, 16), (x + 5, 16), (x, 2)], ouro)
    d.el(152, 36, 164, 48, "#4ad8e0").luz("#ffffff", (156, 40), (157, 39))
    _sobe(base, d)
    m = _camada(W, H).el(148, 52, 168, 70, p)
    for x in (152, 157, 162):
        m.lin([(x, 55), (x, 67)], tom(p, -.4), 2)
    _membro(m, [(62, 66), (42, 84), (40, 108)], p, 12, 9), m.el(30, 102, 52, 120, p)
    _sobe(base, m)
    s = _camada(W, H).pol(_curva([(54, 62), (72, 52), (92, 56), (112, 52), (130, 62), (122, 88), (114, 112), (92, 120), (70, 112), (62, 88), (54, 62)], 5), p).pol([(72, 66), (90, 68), (88, 84), (74, 80)], tom(p, .1)).pol([(94, 68), (112, 66), (110, 80), (96, 84)], tom(p, .1))
    for y in (90, 97, 104):
        s.lin([(80, y), (89, y + 1)], tom(p, -.4)).lin([(95, y + 1), (104, y)], tom(p, -.4))
    s.lin([(66, 108), (92, 116), (118, 108)], ouro, 5, True).el(86, 109, 98, 121, "#4ad8e0").luz("#ffffff", (90, 113))
    for d2 in (-1, 1):
        s.pol(_curva([(92 + d2 * 26, 62), (92 + d2 * 32, 50), (92 + d2 * 46, 54), (92 + d2 * 44, 72), (92 + d2 * 26, 62)], 5), "#f0d8c8").lin([(92 + d2 * 30, 62), (92 + d2 * 42, 56)], "#b08a78").lin([(92 + d2 * 31, 64), (92 + d2 * 43, 64)], "#b08a78")
        s.luz("#8ff0ff", *[(92 + d2 * (20 + k), 78 + k * 4) for k in range(-3, 4)])
    _sobe(base, s)
    h = _camada(W, H)
    for d2 in (-1, 1):
        h.pol([(92 + d2 * 16, 30), (92 + d2 * 38, 16), (92 + d2 * 33, 30), (92 + d2 * 40, 42), (92 + d2 * 17, 44)], "#1f5a7a").lin([(92 + d2 * 18, 33), (92 + d2 * 35, 20)], "#6ab8d0").lin([(92 + d2 * 18, 38), (92 + d2 * 36, 39)], "#6ab8d0")
    h.el(72, 16, 112, 56, p)
    for i, x in enumerate((74, 80, 86, 92, 98, 104, 110)):                             # barba de coral, em galhos
        y1 = 66 + (3 - abs(i - 3)) * 9
        _membro(h, [(x, 46), (x + (x - 92) * .1 + (-1) ** i * 2, 58), (x + (x - 92) * .25, y1)], tom(coral, .08 * (i % 3) - .1), 4, 1.6)
        h.lin([(x, 58), (x + 5 * (-1) ** i, 53)], coral, 2).lin([(x + (x - 92) * .15, y1 - 8), (x + (x - 92) * .15 - 5 * (-1) ** i, y1 - 13)], coral, 2)
    h.pol([(76, 44), (108, 44), (102, 52), (92, 48), (82, 52)], coral)
    for d2 in (-1, 1):
        h.pol([(92 + d2 * 4, 36), (92 + d2 * 14, 31), (92 + d2 * 14, 38), (92 + d2 * 6, 40)], "#081420", False).luz("#8ff0ff", *[(92 + d2 * k, 35) for k in range(8, 13)], *[(92 + d2 * k, 36) for k in range(7, 12)]).lin([(92 + d2 * 3, 33), (92 + d2 * 16, 27)], "#1f5a7a", 3)
    h.pol([(70, 26), (66, 6), (76, 16), (80, 3), (88, 13), (92, 2), (96, 13), (104, 3), (108, 16), (118, 6), (114, 26), (92, 21)], ouro).luz("#fff4c0", (80, 6), (92, 5), (104, 6)).el(88, 13, 96, 21, "#4ad8e0").luz("#ffffff", (91, 16))
    for x, y in ((74, 20), (109, 20)):
        h.pol([(x, y), (x + 2, y - 7), (x + 4, y)], coral)
    _sobe(base, h)
    k = _camada(W, H)
    for x, y, c2 in ((44, 178, "#d85a3a"), (70, 184, "#c84a4a"), (24, 183, "#e08a4a"), (176, 183, "#d85a3a")):
        k.el(x - 8, y - 5, x + 8, y + 3, c2).lin([(x - 7, y - 3), (x - 12, y - 9)], c2, 2).lin([(x + 7, y - 3), (x + 12, y - 9)], c2, 2).el(x - 15, y - 13, x - 9, y - 8, c2).el(x + 9, y - 13, x + 15, y - 8, c2).px("#101010", (x - 2, y - 6), (x + 2, y - 6))
    _sobe(base, k)
    return base.img


def musgo(q=0):
    """Senhor Musgo, o Diáfano: transparente como água funda, com uma luz violeta no lugar do sangue."""
    W, H = 104, 150
    v = _camada(W, H)
    c = "#a8b4d8"
    for d in (-1, 1):
        v.lin([(52 + d * 6, 96), (52 + d * 8, 142)], c, 9, True).el(52 + d * 10 - 8, 138, 52 + d * 10 + 8, 146, c)
        _membro(v, [(52 + d * 17, 52), (52 + d * 27, 74), (52 + d * 25, 98)], c, 5, 3.4)
        for k in range(5):
            a = math.pi / 2 + (k - 2) * .24
            v.lin([(52 + d * 25, 98), (52 + d * 25 + math.cos(a) * 20, 98 + math.sin(a) * 20)], c, 2)
    v.pol(_curva([(34, 52), (52, 46), (70, 52), (66, 78), (64, 100), (40, 100), (38, 78), (34, 52)], 5), c)
    for d in (-1, 1):
        v.pol([(52 + d * 13, 22), (52 + d * 34, 8), (52 + d * 26, 28), (52 + d * 14, 36)], c)
    v.el(35, 10, 69, 46, c)
    v.fim((90, 84, 140))
    v.img.putalpha(v.img.getchannel("A").point(lambda a: 150 if a else 0))
    s = _camada(W, H)
    luz = "#b86af0"
    veias = [[(52, 40), (52, 58), (50, 78), (52, 98)], [(52, 60), (36, 56), (27, 74), (28, 98)], [(52, 60), (68, 56), (77, 74), (76, 98)], [(51, 96), (46, 118), (44, 140)], [(52, 96), (58, 118), (60, 140)], [(52, 40), (44, 30), (45, 18)], [(52, 40), (60, 30), (59, 18)], [(45, 24), (34, 22), (24, 14)], [(59, 24), (70, 22), (80, 14)]]
    for r in veias:
        s.lin(_curva(r, 6), "#6a3ab0", 2)
        s.luz(luz, *[(round(x), round(y)) for x, y in _curva(r, 6)[::2]])
    s.el(45, 62, 58, 76, "#8a4ad0").luz("#f0d8ff", (50, 67), (51, 67), (52, 68), (51, 69), (50, 68))
    s.pol([(38, 50), (66, 50), (72, 60), (64, 58), (52, 64), (40, 58), (32, 60)], "#4a5a42").px("#8ab06a", *[(36 + i * 4, 53 + i % 3) for i in range(8)]).pol([(40, 96), (64, 96), (68, 122), (58, 116), (52, 126), (46, 116), (36, 122)], "#4a4a6a")
    s.lin([(41, 29), (48, 30)], "#e8e0ff", 2).lin([(56, 30), (63, 29)], "#e8e0ff", 2).lin([(47, 39), (57, 39)], "#6a5a90")
    return Image.alpha_composite(v.img, s.img)


def gremlins(q=0):
    """Arruela e Parafuseta: um metro e meio, somando os dois."""
    base = _camada(108, 74)
    a = corpo(dict(cabeca="goblin", pele="#7ab0a0", roupa="#c8a040", calca="#6a5a30", baixo=8, topete="#e8e8e0", oculos_solda=True), 0)
    b = corpo(dict(cabeca="goblin", pele="#8ab88a", roupa="#a84a6a", calca="#4a3a5a", baixo=8, topete="#f4f0f4", gola="#f0e8d8"), 0).transpose(Image.FLIP_LEFT_RIGHT)
    for im, x in ((a, 2), (b, 58)):
        g = im.resize((48, 68), Image.NEAREST)
        base.img.paste(g, (x, 4), g)
    s = _camada(108, 74).lin([(38, 60), (60, 60)], "#c84a3a", 5, True).lin([(60, 60), (72, 60)], "#c4ccd2", 3, True)            # a chave de fenda de 398
    _sobe(base, s)
    return base.img


def prego(q=0):
    return corpo(dict(cabeca="ferrenho", pele="#c07a4a", cabelo="#c07a4a", roupa="#6a4a5a", calca="#4a3a44", baixo=9, cinto="#e0a030", extra=_martelinho), 0)


def _martelinho(s, y, c, q):
    s.pol([(7, c + 7), (18, c + 7), (17, c + 11), (9, c + 11)], "#c07a4a").lin([(8, c + 3), (5, c + 9), (4, y + 5)], "#7a3a1a", 3, True).lin([(13, c + 9), (16, c + 9)], "#6a2a1a").lin([(17, y + 6), (20, y - 1)], "#8a5a30").ret(17, y - 4, 22, y - 1, "#9aa6b0")


# ---------------------------------------------------------------- Kooka
def _estrela(s, x, y, r, cor):
    s.pol([(x + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .45), y + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .45)) for i in range(10)], cor, False)


RETALHO = ("#8a3a5a", "#4a5a9a", "#c89a4a", "#5a8a6a", "#a85a3a", "#6a4a8a", "#d8c8a8")


def _colcha(s, x0, y0, x1, y1, passo=13, semente=0):
    """Pinta retalho só onde já existe corpo."""
    n = _camada(s.w, s.h)
    for j, y in enumerate(range(y0, y1, passo)):
        for i, x in enumerate(range(x0, x1, passo)):
            cor = RETALHO[(i * 3 + j * 5 + semente) % 7]
            n.ret(x, y, x + passo - 1, y + passo - 1, cor)
            if (i + j) % 3 == 0:
                _estrela(n, x + passo // 2, y + passo // 2, 4, tom(cor, .45))
            elif (i + j) % 3 == 1:
                n.lin([(x + 2, y + passo // 2), (x + passo - 3, y + passo // 2)], tom(cor, .35)).lin([(x + passo // 2, y + 2), (x + passo // 2, y + passo - 3)], tom(cor, .35))
            n.px("#f4ecd8", *[(x + k, y) for k in range(0, passo, 3)], *[(x, y + k) for k in range(0, passo, 3)])
    a = s.img.getchannel("A")
    vazio = Image.new("RGBA", s.img.size)
    s.img = Image.alpha_composite(s.img, Image.composite(n.img, vazio, a))


def _escama(s, x0, y0, x1, y1, cor, passo=8):
    """Meias-luas em fileira, só onde já existe corpo."""
    for j, y in enumerate(range(y0, y1, passo - 2)):
        for x in range(x0 + (j % 2) * passo // 2, x1, passo):
            if 2 < x < s.w - 5 and 2 < y < s.h - 3 and all(s.img.getpixel((x + k, y))[3] for k in (-2, 0, 4)):
                s.lin([(x - 2, y), (x, y + 2), (x + 2, y + 2), (x + 4, y)], tom(cor, -.36)).px(tom(cor, .3), (x, y), (x + 1, y))


def _asa_mariposa(s, d, x, y, cor, z=1.0):
    """Um par de asas de um lado só: a de cima com o olho, a de baixo com a cauda. O pó cai da borda."""
    d *= z
    cima = _curva([(x, y), (x + d * 34, y - 46 * z), (x + d * 86, y - 66 * z), (x + d * 122, y - 56 * z), (x + d * 118, y - 20 * z), (x + d * 100, y + 16 * z), (x + d * 62, y + 34 * z), (x + d * 20, y + 26 * z), (x, y)], 7)
    baixo = _curva([(x, y + 14 * z), (x + d * 44, y + 26 * z), (x + d * 86, y + 34 * z), (x + d * 92, y + 70 * z), (x + d * 74, y + 96 * z), (x + d * 70, y + 128 * z), (x + d * 58, y + 100 * z), (x + d * 32, y + 92 * z), (x + d * 10, y + 58 * z), (x, y + 14 * z)], 7)
    s.pol(baixo, tom(cor, -.22)).pol(cima, cor)
    for pts, k in (([(x + d * 12, y - 6 * z), (x + d * 48, y - 36 * z), (x + d * 112, y - 48 * z)], .3), ([(x + d * 14, y + 8 * z), (x + d * 60, y + 22 * z), (x + d * 106, y - 4 * z)], -.35), ([(x + d * 14, y + 40 * z), (x + d * 46, y + 72 * z), (x + d * 72, y + 92 * z)], .16)):
        s.lin(_curva(pts, 8), tom(cor, k), 3)
    for k in range(9):                                                                  # franja clara da borda
        px, py = cima[len(cima) * (3 + k) // 16]
        s.el(px - 3, py - 3 * z, px + 3, py + 3 * z, "#d8b878")
    for cx, cy, r in ((x + d * 80, y - 22 * z, 17 * z), (x + d * 56, y + 60 * z, 12 * z)):              # os olhos da asa: abertos, com pupila de jacaré
        s.el(cx - r - 3, cy - r - 2, cx + r + 3, cy + r + 2, "#1c1220").el(cx - r, cy - r + 1, cx + r, cy + r - 1, "#d89a3a", False).el(cx - r + 4, cy - r + 5, cx + r - 4, cy + r - 5, "#ffe04a", False).pol([(cx, cy - r + 4), (cx + 3, cy), (cx, cy + r - 4), (cx - 3, cy)], "#120a14", False).luz("#ffffff", (cx - 5, cy - 5 * z), (cx - 4, cy - 5 * z), (cx - 5, cy - 4 * z))
    return s


def _cabeca_kooka():
    """A cabeça sozinha, centrada em x=150: cara de homem feito, grisalho, presa de papão, escama na mandíbula e meia máscara."""
    W, H, X = 300, 110, 150
    pele, pelo, v, fer = "#a88ab0", "#5a4a78", "#6a3a8e", "#9a5230"
    h = _camada(W, H)
    h.pol(_curva([(120, 44), (118, 24), (132, 8), (152, 2), (172, 9), (183, 26), (181, 50), (176, 62), (170, 50), (130, 50), (124, 60), (120, 44)], 5), "#3a2c56")       # cabelo de trás
    for d in (-1, 1):
        h.pol([(X + d * 24, 30), (X + d * 40, 32), (X + d * 45, 50), (X + d * 38, 62), (X + d * 28, 48)], pelo).pol([(X + d * 29, 37), (X + d * 38, 39), (X + d * 40, 50), (X + d * 36, 55)], tom(pelo, .3), False)
    h.pol(_curva([(126, 32), (138, 20), (162, 20), (174, 32), (174, 50), (169, 65), (161, 78), (150, 83), (139, 78), (131, 65), (126, 50), (126, 32)], 5), pele).lin([(147, 78), (153, 78)], tom(pele, -.25))
    e = _camada(W, H)                                                                   # escama da têmpora ao queixo
    e.pol([(126, 38), (133, 42), (132, 52), (136, 64), (143, 81), (138, 77), (130, 64), (126, 50)], v)
    e.pol([(174, 48), (169, 56), (164, 66), (157, 81), (162, 77), (171, 62)], v)
    _escama(e, 124, 38, 178, 82, v, 5)
    h.img.alpha_composite(e.img)
    for d in (-1, 1):                                                                   # crista curta na mandíbula, e as sobrancelhas
        for k in range(3):
            h.pol([(X + d * (25 - k * 5), 53 + k * 6), (X + d * (32 - k * 5), 56 + k * 6), (X + d * (22 - k * 5), 58 + k * 6)], tom(v, -.25))
    h.pol([(128, 31), (131, 28), (148, 38), (148, 42), (134, 37)], "#2a1e40", False)
    h.el(132, 40, 146, 49, "#ffe04a").pol([(139, 40), (141, 44), (139, 49), (137, 44)], "#14100a", False).luz("#ffffff", (136, 42), (135, 42)).lin([(131, 41), (147, 41)], "#241a2c", 2)
    h.lin([(133, 51), (145, 51)], "#6a4a78", 2).lin([(147, 40), (149, 45)], "#7a5a88")
    h.pol([(148, 54), (153, 54), (150, 57)], tom(pele, -.3))
    h.pol(_curva([(133, 59), (142, 62), (150, 63), (159, 62), (169, 56), (163, 67), (150, 70), (139, 67), (133, 59)], 4), "#5a0c1c", False)                      # o sorriso, comprido demais
    for i in range(8):
        x = 137 + i * 4
        y = 62 - (i > 5) * (i - 5) * 1.6
        h.pol([(x - 2, y), (x + 2, y), (x, y + 4)], "#fff8e8", False)
        if 0 < i < 7:
            h.pol([(x, 69), (x + 3, 69), (x + 2, 65)], "#fff8e8", False)
    for x in (137, 164):                                                                # as duas presas de baixo, de família
        h.pol([(x - 3, 65), (x + 3, 65), (x + (x > 150) * 2 - 1, 52)], "#241a2c", False).pol([(x - 2, 65), (x + 2, 65), (x + (x > 150) * 2 - 1, 54)], "#fff8e8", False)
    # meia máscara de ferrugem, no lado que não é dele
    h.pol([(153, 27), (164, 24), (177, 32), (178, 50), (169, 56), (158, 53), (152, 44), (156, 36)], fer).lin([(153, 27), (156, 36), (152, 44), (158, 53)], "#ff4a5a").pol([(158, 41), (171, 37), (172, 46), (162, 49)], "#120608", False).luz("#ff4a5a", *[(k, 43) for k in range(162, 170)], *[(k, 42) for k in range(164, 169)]).luz("#ffffff", (166, 43))
    for x, y in ((160, 30), (173, 36), (172, 51)):
        h.px("#e8b890", (x, y), (x + 1, y))
    # franja bagunçada
    for pts in ([(150, 4), (128, 14), (122, 36), (132, 28)], [(154, 3), (138, 16), (134, 35), (145, 25)], [(156, 3), (152, 16), (150, 31), (158, 20)], [(158, 4), (168, 14), (173, 29), (177, 18)], [(150, 3), (142, -1), (136, 6), (146, 12)], [(160, 3), (170, 0), (174, 9), (164, 12)]):
        h.pol(pts, "#4a3a6a")
    for pts in ([(127, 26), (131, 14), (139, 8), (133, 24)], [(176, 24), (172, 13), (165, 8), (171, 23)], [(147, 6), (143, 18), (145, 27), (150, 14)]):      # mechas grisalhas
        h.pol(pts, "#b8b0c4", False)
    h.lin([(134, 55), (143, 56)], "#6a4a78").lin([(152, 57), (156, 61)], "#6a4a78", 2).lin([(145, 57), (141, 61)], "#6a4a78", 2)                             # olheira e vinco da boca
    h.lin([(142, 30), (152, 31)], "#7a5a88").lin([(143, 34), (150, 35)], "#7a5a88")
    return h


def kooka(q=0):
    """Um bruxo grande, de meia-idade, de costas largas e colete justo. Do papão ficaram o pelo, a orelha caída, as presas e os pés; do pesadelo vieram escama, cauda e asas."""
    W, H, X = 392, 344, 196
    base = _camada(W, H)
    pele, pelo, osso, v, preto, fer, pr = "#a88ab0", "#5a4a78", "#e8dcc0", "#6a3a8e", "#241a30", "#9a5230", "#c8ccd8"
    for d in (-1, 1):
        s = _camada(W, H)
        _asa_mariposa(s, d, X + d * 16, 140, "#684a72", 1.38)
        _sobe(base, s)
    # cauda de jacaré, com a serra em cima
    s = _camada(W, H)
    pts = [(212, 236), (262, 306), (326, 318), (370, 288), (368, 244), (348, 230)]
    c = _curva(pts, 12)
    for i in range(6, len(c) - 3, 4):
        (x, y), (ax, ay) = c[i], c[i + 1]
        m = math.hypot(ax - x, ay - y) or 1
        ux, uy = (ax - x) / m, (ay - y) / m
        r = 25 - 21 * i / len(c)
        s.pol([(x - ux * 7 + uy * r * .6, y - uy * 7 - ux * r * .6), (x + uy * (r + 13), y - ux * (r + 13)), (x + ux * 7 + uy * r * .6, y + uy * 7 - ux * r * .6)], tom(v, -.35))
    _membro(s, pts, v, 24, 3)
    _escama(s, 200, 220, 384, 340, v, 9)
    _sobe(base, s)
    # o casaco aberto: por fora preto, por dentro a noite com estrela de papel e gente dormindo
    s = _camada(W, H).pol(_curva([(150, 126), (128, 178), (104, 240), (82, 310), (104, 302), (126, 318), (152, 306), (196, 314), (240, 306), (266, 318), (288, 302), (310, 310), (288, 240), (264, 178), (242, 126), (196, 112), (150, 126)], 5), "#141a44")
    for x, y, r in ((130, 218, 6), (262, 214, 6), (146, 194, 4), (246, 190, 4), (116, 252, 5), (276, 250, 5), (142, 250, 3), (252, 246, 3), (128, 276, 3), (266, 276, 3)):
        s.lin([(x, y - 18), (x, y)], "#6a70a0")
        _estrela(s, x, y, r, "#ffe48a" if r > 3 else "#fff8e0")
    for i, (x, y, c2) in enumerate(((108, 292, "#e8b48c"), (128, 298, "#8a5a3c"), (262, 298, "#a8c8a0"), (284, 292, "#d8a8c0"))):
        s.pol([(x - 7, y + 10), (x - 6, y + 3), (x + 9, y + 3), (x + 10, y + 10)], RETALHO[i], False).el(x - 4, y - 3, x + 5, y + 6, c2, False).lin([(x - 2, y + 2), (x + 1, y + 2)], "#2a1a2a").pol([(x - 4, y - 1), (x, y - 6), (x + 5, y - 1)], ("#3a2a1a", "#e8c050", "#1a1420", "#a84a2a")[i], False)
    _sobe(base, s)
    for d in (-1, 1):                                                                   # as abas, viradas pra fora
        s = _camada(W, H).pol(_curva([(X + d * 44, 122), (X + d * 70, 150), (X + d * 86, 200), (X + d * 104, 260), (X + d * 128, 320), (X + d * 106, 314), (X + d * 88, 260), (X + d * 70, 200), (X + d * 54, 156), (X + d * 44, 122)], 6), preto)
        s.el(X + d * 65 - 4, 172, X + d * 65 + 4, 180, "#e0b050")                        # puxador de armário no lugar do botão
        _sobe(base, s)
    # pernas: calça que não aguentou, pelo e pé de bicho
    for d in (-1, 1):
        s = _camada(W, H)
        _membro(s, [(X + d * 16, 218), (X + d * 28, 260), (X + d * 27, 312)], pelo, 16, 11)
        _pelo(s, X + d * 26 - 20, 214, X + d * 26 + 20, 322, pelo, 150, 7, 5 + d)
        s.pol([(X - d * 2, 214), (X + d * 34, 216), (X + d * 46, 274), (X + d * 39, 266), (X + d * 33, 284), (X + d * 26, 268), (X + d * 18, 281), (X + d * 10, 262)], "#1a1424")
        x = X + d * 32
        s.pol(_curva([(x - 21, 330), (x - 19, 314), (x, 306), (x + 19, 314), (x + 21, 330), (x, 334), (x - 21, 330)], 4), tom(pelo, .05))
        for u in (-15, -5, 5, 15):
            s.pol([(x + u - 4, 326), (x + u + 4, 326), (x + u * 1.2, 341)], osso)
        _sobe(base, s)
    # tronco: colete abotoado, camisa e gravata
    s = _camada(W, H).pol(_curva([(148, 136), (168, 120), (196, 116), (224, 120), (244, 136), (240, 166), (231, 196), (230, 232), (196, 240), (162, 232), (161, 196), (152, 166), (148, 136)], 5), "#46265a")
    s.pol([(172, 118), (220, 118), (197, 176)], "#d8ccd0").pol([(191, 122), (202, 122), (204, 152), (197, 172), (189, 152)], fer).pol([(190, 116), (203, 116), (201, 126), (192, 126)], tom(fer, -.2)).lin([(196, 176), (196, 238)], "#2e1640", 2)
    s.pol([(172, 118), (164, 128), (184, 152), (197, 178), (190, 150)], "#5a3470").pol([(220, 118), (228, 128), (209, 152), (197, 178), (203, 150)], "#5a3470")
    for y in (188, 204, 220):
        s.el(198, y - 3, 205, y + 4, "#e0b050")
    s.lin(_curva([(200, 206), (216, 216), (229, 206)], 5), "#e0b050", 2)
    _sobe(base, s)
    # braço direito, de papão: manga estourada, garra aberta, e a luz que ele acabou de tirar de um quarto
    s = _camada(W, H)
    _membro(s, [(148, 144), (98, 186), (64, 152)], pelo, 16, 12)
    _pelo(s, 40, 128, 160, 206, pelo, 190, 7, 7)
    _membro(s, [(150, 140), (122, 166)], preto, 18, 17)
    for u in range(5):
        s.pol([(108 + u * 6, 164 + u * 4), (115 + u * 6, 167 + u * 4), (103 + u * 6, 180 + u * 4)], preto)
    s.el(46, 130, 80, 162, pelo)
    for a in (-2.85, -2.35, -1.85, -1.35, -.5):
        x, y = 63 + math.cos(a) * 14, 145 + math.sin(a) * 13
        s.lin([(x, y), (x + math.cos(a) * 13, y + math.sin(a) * 13)], tom(pelo, .08), 9, True)
        x, y = x + math.cos(a) * 11, y + math.sin(a) * 11
        s.pol([(x - math.sin(a) * 4, y + math.cos(a) * 4), (x + math.sin(a) * 4, y - math.cos(a) * 4), (x + math.cos(a + .25) * 21, y + math.sin(a + .25) * 21)], osso)
    _sobe(base, s)
    s = _camada(W, H)
    mx, my = 52, 84
    for d in (-1, 1):
        s.pol([(mx, my), (mx + d * 20, my - 15), (mx + d * 23, my), (mx + d * 9, my + 9)], "#ffe48a").pol([(mx + d, my + 6), (mx + d * 13, my + 19), (mx + d * 2, my + 19)], "#e8a83a").lin([(mx + d, my - 4), (mx + d * 7, my - 13)], "#5a3a1a").luz("#ffffff", (mx + d * 14, my - 5), (mx + d * 15, my - 4))
    s.lin([(mx, my - 5), (mx, my + 15)], "#5a3a1a", 3)
    _sobe(base, s)
    # braço esquerdo: do cotovelo pra baixo é do outro
    s = _camada(W, H)
    _membro(s, [(244, 144), (290, 182), (308, 218)], fer, 15, 13)
    _membro(s, [(242, 140), (274, 168)], preto, 18, 17)
    for u in range(5):
        s.pol([(264 + u * 5, 182 - u * 5), (270 + u * 5, 177 - u * 5), (277 + u * 6, 194 - u * 6)], preto)
    s.pol([(303, 184), (314, 200), (321, 222), (309, 232), (303, 208)], pr)
    for y in (200, 214):
        s.lin([(289, y + 3), (319, y - 1)], "#5a3020", 3).px("#ffe0c0", (298, y - 3), (299, y - 3), (316, y - 3))
    s.el(292, 214, 326, 246, "#3a2830").pol([(309, 215), (326, 224), (325, 240), (309, 246)], pr)
    for a0, c2, l in ((2.6, fer, 48), (2.15, fer, 60), (1.75, fer, 64), (1.35, pr, 62), (.95, pr, 54)):
        x, y = 309 + math.cos(a0) * 13, 231 + math.sin(a0) * 13
        px, py = 309 + math.cos(a0) * l, 231 + math.sin(a0) * l
        s.pol([(x - math.sin(a0) * 5, y + math.cos(a0) * 5), (x + math.sin(a0) * 5, y - math.cos(a0) * 5), (px, py)], c2).luz("#ff4a5a", (round(px - math.cos(a0)), round(py - math.sin(a0))))
    _sobe(base, s)
    # a juba, por cima dos ombros
    s = _camada(W, H).lin([(X, 98), (X, 120)], tom(pele, -.2), 24, True)
    s.pol(_curva([(126, 160), (126, 134), (144, 114), (170, 106), (184, 118), (196, 130), (208, 118), (222, 106), (248, 114), (266, 134), (266, 160), (250, 150), (232, 146), (214, 136), (196, 144), (178, 136), (160, 146), (142, 150), (126, 160)], 5), pelo)
    for i in range(16):
        x = 128 + i * 9.1
        y = (157, 154, 150, 147, 144, 140, 138, 141, 141, 138, 140, 144, 147, 150, 154, 157)[i]
        s.pol([(x - 6, y - 10), (x + 6, y - 10), (x + (i - 7.5) * .9, y + 8 + i % 3 * 3)], tom(pelo, -.14 if i % 2 else .08))
    _pelo(s, 120, 104, 272, 160, pelo, 280, 8, 4)
    _sobe(base, s)
    s = _camada(W, H)
    s.img.alpha_composite(_cabeca_kooka().img, (X - 150, 32))
    _sobe(base, s)
    # antenas de pluma
    s = _camada(W, H)
    for d in (-1, 1):
        a = [(round(x), round(y)) for x, y in _curva([(X + d * 6, 36), (X + d * 11, 17), (X + d * 30, 8), (X + d * 56, 10), (X + d * 72, 26)], 9)]
        s.lin(a, "#e8c890", 3)
        for i in range(7, len(a) - 1, 2):
            x, y = a[i]
            u = 10 - 9 * abs(i / len(a) - .6)
            s.lin([(x, y), (x + d * 3, y + u)], "#d8b070", 2).lin([(x, y), (x + d * 3, max(1, y - u * .7))], "#d8b070", 2)
    _sobe(base, s)
    p = _camada(W, H)                                                                   # o pó que dá sono
    for i in range(70):
        x, y = 14 + (i * 53) % 364, 170 + (i * 37) % 164
        if not base.img.getpixel((x, y))[3]:
            p.luz("#ffe9a8" if i % 3 else "#d0a0e8", (x, y))
    base.img = Image.alpha_composite(base.img, p.img)
    return base.img


def kooka_papao(q=0):
    """Armando, depois: do tamanho de um guarda-roupa, com pantufas e vergonha."""
    base = _camada(118, 122)
    p = "#5a4a78"
    s = _camada(118, 122)
    s.pol(_curva([(24, 58), (40, 34), (60, 28), (84, 36), (96, 62), (98, 96), (84, 112), (36, 112), (20, 94), (24, 58)], 5), p)
    _pelo(s, 18, 28, 100, 112, p, 260, 6, 5)
    _sobe(base, s)
    s = _camada(118, 122)
    for x in (30, 76):
        _membro(s, [(x + 6, 92), (x + 4, 104)], tom(p, -.1), 12, 10)
        s.el(x - 9, 100, x + 19, 119, "#d88a9a").el(x - 6, 97, x + 14, 107, "#f0d8dc").pol([(x - 4, 102), (x - 8, 90), (x + 1, 99)], "#d88a9a").pol([(x + 14, 102), (x + 18, 90), (x + 9, 99)], "#d88a9a").px("#1a1020", (x + 1, 109), (x + 9, 109)).px("#a83a4a", (x + 5, 112))
    _membro(s, [(28, 62), (22, 80), (44, 90)], tom(p, .06), 9, 7), _membro(s, [(92, 62), (98, 80), (74, 90)], tom(p, .06), 9, 7)
    s.pol(_curva([(38, 84), (60, 80), (82, 84), (86, 102), (60, 98), (34, 102), (38, 84)], 4), "#c89a4a")
    _colcha(s, 36, 82, 84, 100, 8, 1)
    s.el(36, 83, 50, 96, tom(p, .1)).el(68, 83, 82, 96, tom(p, .1))
    _sobe(base, s)
    h = _camada(118, 122)
    for d in (-1, 1):
        h.pol([(60 + d * 17, 30), (60 + d * 32, 34), (60 + d * 30, 50), (60 + d * 18, 44)], tom(p, .05)).pol([(60 + d * 8, 16), (60 + d * 15, 4), (60 + d * 18, 18)], "#e8dcc0")
    h.el(38, 12, 82, 54, tom(p, .08)).el(46, 34, 74, 54, tom(p, .3))
    _pelo(h, 38, 10, 82, 34, p, 60, 4, 2)
    for d in (-1, 1):
        h.el(60 + d * 9 - 5, 25, 60 + d * 9 + 5, 36, "#fff8e8", False).ret(60 + d * 9 - 2, 31, 60 + d * 9 + 1, 35, "#1a1020", False).lin([(60 + d * 4, 21), (60 + d * 15, 25)], tom(p, -.4), 3)
    h.el(55, 36, 65, 42, "#2a1a34").lin([(52, 49), (56, 46), (64, 46), (68, 49)], "#2a1a34", 2).pol([(54, 46), (57, 46), (55, 41)], "#f8f0dc").luz("#a8d8ff", (74, 38), (74, 39), (75, 40))
    _sobe(base, h)
    return base.img


def kooka_eco(q=0):
    """O que ficou pra trás, embaixo. Só fumaça, ferrugem, prata e coroa."""
    W, H = 132, 156
    v = _camada(W, H)
    c = "#6a2a5a"
    v.pol(_curva([(40, 58), (66, 48), (92, 58), (104, 90), (98, 122), (112, 146), (90, 138), (80, 153), (66, 140), (52, 153), (42, 138), (20, 146), (34, 122), (28, 90), (40, 58)], 5), c)
    for d in (-1, 1):
        _membro(v, [(66 + d * 26, 62), (66 + d * 46, 80), (66 + d * 44, 104)], tom(c, .1), 9, 6)
        for k in range(5):
            a = math.pi / 2 + (k - 2) * .34
            v.pol([(66 + d * 44 - 3, 106), (66 + d * 44 + 3, 106), (66 + d * 44 + math.cos(a) * 27, 106 + math.sin(a) * 27)], "#9a5230" if d < 0 else "#c8ccd8")
    v.fim((60, 16, 40))
    v.img.putalpha(v.img.getchannel("A").point(lambda a: 175 if a else 0))
    s = _camada(W, H)
    s.pol([(48, 28), (66, 24), (66, 58), (54, 52), (46, 40)], "#9a5230").pol([(66, 24), (84, 28), (86, 40), (78, 52), (66, 58)], "#c8ccd8").lin([(66, 24), (64, 36), (68, 44), (66, 58)], "#ff4a5a").pol([(47, 27), (44, 8), (54, 18), (60, 3), (66, 17), (72, 3), (78, 18), (88, 8), (85, 27), (66, 23)], "#8d969e").luz("#ff8a9a", (60, 6), (72, 6), (66, 19))
    for d in (-1, 1):
        s.pol([(66 + d * 4, 38), (66 + d * 15, 34), (66 + d * 14, 41), (66 + d * 6, 43)], "#120608", False).luz("#ff4a5a", *[(66 + d * k, 38) for k in range(7, 13)]).luz("#ffffff", (66 + d * 10, 38))
    s.luz("#ff4a5a", *[(round(x), round(y)) for x, y in _curva([(66, 62), (63, 78), (69, 94), (65, 112)], 8)])
    s.fim((40, 12, 26))
    return Image.alpha_composite(v.img, s.img)


def kooka_colcha(q=0):
    s = _camada(96, 74)
    s.pol(_curva([(8, 66), (12, 40), (26, 16), (48, 8), (70, 16), (84, 40), (90, 66), (76, 60), (62, 69), (48, 61), (34, 69), (20, 60), (8, 66)], 5), "#6a4a8a")
    _colcha(s, 4, 4, 94, 72, 12, 3)
    for d in (-1, 1):
        s.el(48 + d * 13 - 6, 26, 48 + d * 13 + 6, 37, "#140c18", False).luz("#ffe48a", (48 + d * 13, 31), (48 + d * 13 + 1, 31), (48 + d * 13, 32)).pol([(48 + d * 30, 40), (48 + d * 45, 32), (48 + d * 44, 46), (48 + d * 33, 52)], "#8a3a5a")
    s.lin(_curva([(36, 46), (48, 51), (60, 46)], 4), "#140c18", 3)
    return s.fim()


# ---------------------------------------------------------------- Cemitério
def _mao_verde(s, x, y, d):
    """A garra que entrou: uma mão aberta impressa na pele, acesa."""
    s.el(x - 8, y - 7, x + 8, y + 9, "#1c3a1c", False)
    pts = [(x + a, y + b) for a in range(-6, 7) for b in range(-5, 8) if a * a + b * b < 36 and (a + b) % 2 == 0]
    for k in range(5):                                          # quatro dedos juntos e o polegar aberto
        a = -math.pi / 2 + d * .35 + (d * (k - 1.5) * .27 if k < 4 else -d * 1.35)
        L = 21 if k < 4 else 14
        s.lin([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], "#1c3a1c", 5)
        pts += [(round(x + math.cos(a) * r - math.sin(a) * w), round(y + math.sin(a) * r + math.cos(a) * w)) for r in range(6, L) for w in (0, 1)]
    s.luz("#8aff6a", *pts).luz("#f0ffd8", (x, y), (x + 1, y), (x, y + 1))


def lupercio(q=0):
    W, H = 214, 216
    base = _camada(W, H)
    pele, pelo = "#7d9276", "#1e2420"
    # cauda
    s = _camada(W, H)
    _membro(s, [(120, 142), (156, 156), (182, 142), (196, 112)], pelo, 11, 5)
    _pelo(s, 110, 100, 208, 170, "#4a5a50", 90, 6, 3)
    _sobe(base, s)
    # pernas de lobo, de joelho pra trás
    for d in (-1, 1):
        s = _camada(W, H)
        _membro(s, [(107 + d * 15, 134), (107 + d * 32, 156), (107 + d * 22, 176), (107 + d * 28, 198)], pele, 17, 8)
        _membro(s, [(107 + d * 15, 134), (107 + d * 30, 153)], pelo, 18, 14)
        s.el(107 + d * 31 - 17, 193, 107 + d * 31 + 17, 210, pelo)
        for k in (-11, -2, 7, 14):
            s.pol([(107 + d * 31 + k - 3, 203), (107 + d * 31 + k + 3, 203), (107 + d * 31 + k * 1.2, 215)], "#e8e4c8")
        _pelo(s, 50, 130, 170, 210, "#4a5a50", 130, 6, 8 + d)
        _sobe(base, s)
    # braço de trás e corrente
    s = _camada(W, H)
    _membro(s, [(150, 62), (182, 82), (186, 122)], pele, 17, 11)
    _membro(s, [(150, 58), (174, 74)], pelo, 17, 13)
    _garras(s, 186, 128, 1, 5, 12, 27, "#e8e4c8", pele, .34)
    _pelo(s, 140, 44, 204, 112, "#4a5a50", 100, 6, 2)
    s.ret(174, 106, 199, 115, "#8d969e").px("#e4ecf0", (178, 109), (186, 109), (194, 109))
    for i, (x, y) in enumerate(((199, 118), (203, 126), (201, 135), (205, 143))):
        s.el(x - 4, y - 5, x + 4, y + 5, "#8d969e").fura(x - 1, y - 2, x + 1, y + 2)
    _sobe(base, s)
    # tronco
    s = _camada(W, H)
    s.pol(_curva([(54, 66), (74, 46), (107, 50), (140, 46), (160, 66), (152, 96), (138, 122), (134, 146), (107, 152), (80, 146), (76, 122), (62, 96), (54, 66)], 5), pele)
    s.pol(_curva([(52, 68), (72, 44), (107, 48), (142, 44), (162, 68), (148, 72), (138, 62), (124, 74), (107, 64), (90, 74), (76, 62), (66, 72), (52, 68)], 4), pelo).pol([(56, 88), (68, 92), (78, 122), (72, 126)], pelo).pol([(158, 88), (146, 92), (136, 122), (142, 126)], pelo)
    for y in (117, 125):
        s.lin([(93, y), (104, y + 2)], tom(pele, -.4), 2).lin([(110, y + 2), (121, y)], tom(pele, -.4), 2)
    _pelo(s, 50, 42, 164, 80, "#4a5a50", 120, 7, 12)
    _mao_verde(s, 91, 101, -1), _mao_verde(s, 123, 101, 1)
    _sobe(base, s)
    # avental, limpo
    s = _camada(W, H).pol([(82, 134), (132, 134), (138, 178), (126, 186), (107, 183), (88, 186), (76, 178)], "#f0eee4").ret(78, 130, 136, 138, "#d8d4c4").lin([(92, 142), (90, 180)], "#c8c4b4").lin([(122, 142), (124, 180)], "#c8c4b4").ret(95, 150, 119, 168, "#e0dccc").ret(104, 152, 110, 166, "#b03a42", False).ret(100, 156, 114, 162, "#b03a42", False)
    s.pol([(78, 132), (64, 142), (70, 128)], "#f0eee4")
    _sobe(base, s)
    # braço da frente
    s = _camada(W, H)
    _membro(s, [(64, 62), (32, 80), (28, 118)], pele, 18, 11)
    _membro(s, [(64, 58), (40, 74)], pelo, 18, 13)
    _garras(s, 28, 124, -1, 5, 12, 28, "#e8e4c8", pele, .34)
    _pelo(s, 6, 44, 78, 108, "#4a5a50", 100, 6, 7)
    s.lin([(24, 96), (34, 104)], "#4a6a3a", 2).lin([(26, 104), (36, 110)], "#4a6a3a", 2)
    _sobe(base, s)
    # cabeça: o focinho não terminou de sair
    s = _camada(W, H)
    s.pol(_curva([(78, 44), (84, 20), (107, 12), (130, 20), (136, 44), (128, 64), (107, 72), (86, 64), (78, 44)], 5), pelo)
    for d in (-1, 1):
        s.pol([(107 + d * 14, 24), (107 + d * 32, -2 + 3), (107 + d * 34, 20), (107 + d * 26, 38)], pelo).pol([(107 + d * 20, 22), (107 + d * 30, 8), (107 + d * 29, 24)], "#6a7a62", False)
        s.pol([(107 + d * 26, 40), (107 + d * 38, 52), (107 + d * 28, 52), (107 + d * 34, 66), (107 + d * 20, 60)], pelo)
    s.pol([(88, 36), (100, 30), (114, 30), (126, 36), (124, 50), (107, 56), (90, 50)], pele)                       # a cara do homem ainda está aqui
    s.pol([(95, 44), (119, 44), (124, 58), (117, 70), (107, 74), (97, 70), (90, 58)], tom(pele, .12)).pol([(94, 58), (120, 58), (116, 69), (107, 72), (98, 69)], "#3a0c18", False)
    for x in (96, 101, 107, 113, 118):
        s.pol([(x - 2, 57), (x + 2, 57), (x, 65 if x in (96, 118) else 62)], "#f8f4e0", False).px("#e8e4c8", (x + 1, 69))
    s.pol([(99, 42), (115, 42), (111, 50), (103, 50)], "#1a1418")
    for d in (-1, 1):
        s.pol([(107 + d * 6, 38), (107 + d * 17, 33), (107 + d * 17, 40), (107 + d * 9, 42)], "#120c10", False)
        s.luz("#ffc84a" if d < 0 else "#8aff6a", *[(107 + d * k, 37) for k in range(10, 16)], *[(107 + d * k, 38) for k in range(9, 15)]).luz("#ffffff", (107 + d * 12, 37)).lin([(107 + d * 5, 35), (107 + d * 19, 28)], pelo, 3)
    s.pol([(90, 30), (96, 14), (102, 26), (107, 12), (112, 26), (118, 14), (124, 30), (107, 28)], pelo).lin([(100, 16), (104, 26)], "#c8c8bc", 2)
    _pelo(s, 76, 10, 140, 34, "#4a5a50", 60, 5, 5)
    _sobe(base, s)
    return base.img


def lupercio_dia(q=0):
    def e(s, y, c, q):
        s.pol([(9, y + 1), (14, y + 1), (15, 28), (8, 28)], "#f0eee4").px("#b03a42", (11, y + 4), (12, y + 4), (11, y + 3), (12, y + 3), (11, y + 5), (12, y + 5), (10, y + 4), (13, y + 4))
        s.lin([(12, c + 5), (17, c + 5)], "#3a3a40").luz("#e8f4ff", (14, c + 5), (16, c + 5)).px("#f0e8c8", (12, c + 4), (12, c + 5)).ret(16, y + 9, 23, y + 14, "#6a4a30").ret(18, y + 8, 21, y + 8, "#4a3020").px("#f0eee4", (19, y + 11), (20, y + 11), (19, y + 12), (20, y + 12))
    return corpo(dict(pele="#a07858", cabelo="#8a8a84", penteado="curto", roupa="#5a6a72", calca="#3a4048", bigode="#8a8a84", extra=e), 0)


def uivado(q=0):
    im = conviva(0, "")
    s = _camada(*im.size)
    cx = 36
    for d in (-1, 1):
        s.pol([(cx + d * 9, 8), (cx + d * 15, -2), (cx + d * 17, 12)], "#1e2420")
    s.pol([(18, 26), (26, 20), (36, 24), (46, 20), (54, 26), (48, 32), (42, 27), (36, 33), (30, 27), (24, 32)], "#1e2420").luz("#ffc84a", (cx - 5, 12), (cx - 4, 12), (cx + 4, 12), (cx + 5, 12))
    s.fim()
    base = _camada(*im.size)
    base.img = im
    return Image.alpha_composite(im, s.img)


def geminado(q=0, acordo=False):
    """O casal emendado, agora do outro lado da mesa: uma cabeça obedece, a outra ainda não."""
    W, H = 150, 146
    base = _camada(W, H)
    ra, rb, vivo = "#5a4a6a", "#4a6a5a", "#b89a82"
    pa, pb = PELE, (PELE if acordo else vivo)
    s = _camada(W, H)
    for x, d, c in ((52, -1, "#34303e"), (72, 1, "#34303e"), (88, 1, "#2c3a36")):
        _membro(s, [(x, 100), (x + d * 6, 118), (x + d * 2, 134)], c, 9, 6), s.el(x + d * 4 - 11, 130, x + d * 4 + 11, 142, "#2a1c18")
    _sobe(base, s)
    s = _camada(W, H)
    _membro(s, [(98, 54), (124, 62), (132, 36)], rb, 9, 6), s.el(124, 24, 142, 40, pb)
    if acordo:
        _garras(s, 133, 40, 1, 4, 7, 14, GARRA, pb)
    else:                                                                               # esta mão pede calma
        for k in range(4):
            s.lin([(127 + k * 4, 28), (125 + k * 5, 14)], pb, 3, True)
    _membro(s, [(40, 56), (16, 74), (18, 104)], ra, 11, 7), _garras(s, 18, 108, -1, 4, 9, 19, GARRA, pa)
    _sobe(base, s)
    s = _camada(W, H).pol(_curva([(34, 56), (50, 44), (72, 48), (72, 108), (44, 108), (38, 84), (34, 56)], 5), ra).pol(_curva([(72, 48), (92, 44), (106, 56), (104, 84), (98, 108), (72, 108), (72, 48)], 5), rb)
    s.pol([(66, 46), (78, 46), (76, 78), (80, 108), (64, 108), (69, 78)], "#8a2a34")
    for y in range(50, 108, 8):
        s.lin([(63, y), (82, y + 4)], "#e8dcc0", 2).px("#2a1010", (63, y), (82, y + 4))
    for x in (45, 50, 96):
        s.lin([(x, 58), (x + 1, 100)], tom(ra if x < 72 else rb, -.35))
    _sobe(base, s)
    s = _camada(W, H)
    _membro(s, [(46, 66), (62, 82), (84, 80)], ra, 8, 6), _garras(s, 88, 80, 1, 4, 7, 13, GARRA, pa, .4)
    if not acordo:
        _membro(s, [(98, 72), (106, 92), (88, 98)], rb, 6, 5), s.el(76, 90, 92, 104, pb)     # segurando o próprio braço
        for k in (79, 83, 87):
            s.lin([(k, 92), (k - 3, 101)], tom(pb, -.4))
    _sobe(base, s)
    h = _camada(W, H)
    _cara(h, 50, 28, 17, pa, cabelo="#3a2c34")
    _sobe(base, h)
    h = _camada(W, H)
    if acordo:
        _cara(h, 90, 27, 16, pb, cabelo="#8a4a24")
    else:
        h.el(74, 11, 106, 43, pb).pol([(73, 28), (74, 14), (84, 7), (100, 8), (108, 20), (107, 36), (102, 22), (88, 18), (79, 24)], "#8a4a24").el(79, 23, 87, 31, "#f8f4e8", False).el(93, 23, 101, 31, "#f8f4e8", False).ret(80, 26, 83, 29, "#2a4a3a", False).ret(94, 26, 97, 29, "#2a4a3a", False).lin([(79, 20), (87, 18)], "#5a2a14", 2).lin([(93, 18), (101, 20)], "#5a2a14", 2).el(85, 33, 95, 40, "#5a1a20", False).luz("#a8d8ff", (80, 33), (80, 35), (101, 33), (101, 36))
    _sobe(base, h)
    return base.img


def acanto(q=0):
    """A segunda via do príncipe do Espinho: a mesma cara, uma vassoura, e a marca da coroa na testa."""
    def e(s, y, c, q):
        s.pol([(9, y + 1), (15, y + 1), (16, 29), (8, 29)], "#e8dcc0").lin([(9, y + 7), (15, y + 7)], "#b8a888").lin([(19, y - 10), (18, 30)], "#8a5a30", 1).pol([(15, 28), (21, 28), (22, 33), (14, 33)], "#d8b060").px("#9a7030", (16, 31), (18, 31), (20, 31))
        s.px("#c8b8c8", (8, c + 2), (10, c + 1), (12, c + 1), (14, c + 1)).ret(5, y + 2, 7, y + 5, "#ffffff", False).px("#101010", (5, y + 3), (7, y + 3), (6, y + 5)).px("#c08aa0", (15, c + 8), (16, c + 7))
        s.pol([(6, c + 5), (1, c + 2), (6, c + 8)], "#d8a8b8")
    return corpo(dict(pele="#d8a8b8", cabelo="#2a4a34", penteado="longo", roupa="#3a5a48", calca="#4a4048", olho="#6a2a5a", extra=e), 0)


# ---------------------------------------------------------------- Inferno
def danado(q=0):
    """Sem um fio de cabelo, veia à flor da pele, orelha grande, garra, presa. E ouvindo."""
    W, H = 96, 124
    base = _camada(W, H)
    p, v, r = "#cbb0a4", "#7a1c3a", "#3a3440"
    s = _camada(W, H)
    for d in (-1, 1):
        _membro(s, [(48 + d * 8, 78), (48 + d * 14, 96), (48 + d * 11, 114)], r, 8, 5)
        s.pol([(48 + d * 6, 112), (48 + d * 16, 112), (48 + d * 24, 121), (48 + d * 4, 121)], p)
        for k in (9, 15, 21):
            s.pol([(48 + d * k - 1, 117), (48 + d * k + 2, 117), (48 + d * (k + 3), 123)], "#2a1a20")
    _sobe(base, s)
    s = _camada(W, H)
    _membro(s, [(66, 48), (82, 62), (80, 82)], p, 7, 5), _garras(s, 80, 86, 1, 4, 6, 15, "#2a1a20", p)
    s.lin(_curva([(68, 48), (80, 62), (79, 82)], 6), v, 2).lin([(79, 64), (84, 74)], v)
    _sobe(base, s)
    s = _camada(W, H).pol(_curva([(29, 48), (48, 42), (67, 48), (63, 66), (64, 84), (32, 84), (33, 66), (29, 48)], 5), p)
    s.pol([(30, 50), (40, 46), (42, 84), (32, 84)], r).pol([(66, 50), (56, 46), (54, 84), (64, 84)], r).lin([(32, 84), (64, 84)], "#8a6a4a", 3)
    for pts in ([(48, 46), (46, 58), (51, 68), (48, 82)], [(46, 58), (42, 64), (43, 72)], [(50, 62), (54, 70), (52, 80)]):
        s.lin(_curva(pts, 5), v, 2)
    _sobe(base, s)
    s = _camada(W, H)                                                                   # a outra mão em concha, na orelha
    _membro(s, [(30, 50), (12, 54), (13, 34)], p, 7, 5)
    for k in range(4):
        a = -math.pi / 2 + (k - 1) * .36
        s.lin([(14, 32), (14 + math.cos(a) * 11, 32 + math.sin(a) * 11)], p, 3, True).pol([(14 + math.cos(a) * 9 - 1, 32 + math.sin(a) * 9), (14 + math.cos(a) * 9 + 2, 32 + math.sin(a) * 9), (14 + math.cos(a) * 19, 32 + math.sin(a) * 19)], "#2a1a20")
    s.lin(_curva([(28, 50), (13, 53), (13, 36)], 6), v, 2)
    _sobe(base, s)
    h = _camada(W, H)
    for d in (-1, 1):
        h.pol([(48 + d * 14, 24), (48 + d * 31, 4), (48 + d * 33, 20), (48 + d * 24, 36), (48 + d * 15, 36)], p).pol([(48 + d * 17, 26), (48 + d * 28, 11), (48 + d * 28, 22), (48 + d * 19, 32)], "#a86a70", False).lin([(48 + d * 18, 30), (48 + d * 30, 10)], v)
    h.pol(_curva([(31, 26), (35, 9), (48, 4), (61, 9), (65, 26), (60, 40), (48, 47), (36, 40), (31, 26)], 5), p)
    for pts in ([(48, 5), (43, 12), (45, 19), (41, 22)], [(43, 12), (37, 15), (35, 22)], [(52, 6), (56, 13), (54, 18), (58, 23)], [(56, 13), (61, 17)], [(36, 38), (40, 34)], [(60, 38), (56, 34)]):
        h.lin(_curva(pts, 4), v, 1)
    for d in (-1, 1):
        h.pol([(48 + d * 3, 26), (48 + d * 13, 22), (48 + d * 13, 28), (48 + d * 6, 30)], "#1a0c14", False).luz("#ffd8a0", (48 + d * 8, 26), (48 + d * 9, 26)).lin([(48 + d * 3, 23), (48 + d * 14, 19)], tom(p, -.35), 2)
    h.pol([(38, 35), (58, 35), (54, 42), (42, 42)], "#3a0c18", False).pol([(39, 35), (43, 35), (41, 42)], "#f8f4e8", False).pol([(53, 35), (57, 35), (55, 42)], "#f8f4e8", False).px("#f8f4e8", (46, 36), (48, 36), (50, 36), (46, 41), (50, 41)).px("#6a3a44", (46, 31), (50, 31))
    _sobe(base, h)
    return base.img


# ---------------------------------------------------------------- Roxo: suricatos
def suricato(q=0, meio=False):
    """De vigia. O inteiro é bicho em corpo de gente: focinho, listra, garra. O meio é gente com orelha, mancha e cauda."""
    W, H, X = 142, 178, 70
    base = _camada(W, H)
    p, cl, esc, lis = "#c49a62", "#f0dfbc", "#2e221e", "#7e5a38"
    pele, cab = "#b27c56", "#9a6a3a"
    pano, colete, calca = ("#8a3e4e", "#e4d6ba", "#3e3a52") if meio else ("#6f7e40", "#d8c490", "#4e4436")
    # cauda fina, de ponta preta
    s = _camada(W, H)
    pts = [(80, 112), (104, 134), (118, 116), (114, 88), (122, 72)]
    _membro(s, pts, p, 5.5, 2.6)
    _membro(s, [(115, 92), (115, 82), (122, 70)], esc, 3.6, 2.8)
    _sobe(base, s)
    # pernas
    for d in (-1, 1):
        s = _camada(W, H)
        x = X + d * 12
        if meio:
            _membro(s, [(X + d * 7, 110), (X + d * 11, 134), (x, 156)], calca, 8, 6.5)
            s.pol([(x - 7, 150), (x + 7, 150), (x + 8 + d * 4, 168), (x - 8 + d * 4, 168)], "#5a3a28").lin([(x - 6, 154), (x + 6, 154)], "#c8a060", 2)
        else:
            _membro(s, [(X + d * 7, 110), (X + d * 13, 132), (X + d * 9, 150)], p, 8, 4.5)           # canela de bicho, pelo à mostra
            _pelo(s, X + d * 11 - 10, 126, X + d * 11 + 10, 156, p, 34, 4, 3)
            s.pol([(X + d * 1, 106), (X + d * 17, 108), (X + d * 22, 136), (X + d * 16, 133), (X + d * 11, 139), (X + d * 5, 133)], calca)
            s.pol(_curva([(x - 8, 166), (x - 6, 155), (x + 2, 152), (x + 8, 158), (x + 10, 166), (x - 8, 166)], 4), p)
            for k in (-6, -1, 4, 9):
                s.pol([(x + k - 1.5, 163), (x + k + 1.5, 163), (x + k * 1.15, 171)], esc)
        _sobe(base, s)
    # tronco
    s = _camada(W, H).pol(_curva([(49, 66), (60, 59), (80, 59), (91, 66), (88, 86), (90, 118), (70, 122), (50, 118), (52, 86), (49, 66)], 5), pano)
    s.pol([(62, 59), (78, 59), (76, 116), (64, 116)], colete)
    if not meio:                                                                        # peito de pelo claro, aberto
        s.pol([(61, 58), (79, 58), (75, 84), (70, 90), (65, 84)], cl)
        _pelo(s, 62, 58, 78, 90, cl, 40, 4, 2)
    else:
        for y in (76, 86, 96):
            s.el(68, y - 1, 72, y + 3, "#7a4a2a")
        s.pol([(60, 58), (70, 70), (80, 58), (84, 64), (72, 78), (68, 78), (56, 64)], "#d8a03a")                 # lenço
    s.lin([(52, 66), (88, 104)], "#5a3a22", 4)
    for k in (.25, .5, .75):
        s.ret(52 + 36 * k - 3, 66 + 38 * k - 2, 52 + 36 * k + 3, 66 + 38 * k + 5, "#8a5a34")
    s.lin([(51, 107), (89, 107)], "#4a2e1c", 5).ret(66, 104, 74, 111, "#e0b050").ret(54, 108, 63, 118, "#8a5a34").lin([(55, 111), (62, 111)], "#4a2e1c")
    _sobe(base, s)
    # braço da luneta
    def antebraco(s, a, b):
        cor = p if not meio else pele
        _membro(s, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2), b], cor, 5.4, 4.2)
        if not meio:
            for k in (.25, .5, .75):                                                    # listra
                x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k + 1
                s.lin([(x - 4, y - 2), (x + 4, y + 2)], lis, 2)
    def mao(s, x, y, d):
        s.el(x - 5, y - 5, x + 5, y + 5, p if not meio else pele)
        for k in (-4, -1, 2, 5):
            s.lin([(x + k * .8, y), (x + d * 6, y + k)], p if not meio else pele, 2)
            if not meio:
                s.lin([(x + d * 6, y + k), (x + d * 10, y + k + 1)], esc, 2)
    s = _camada(W, H)
    antebraco(s, (99, 86), (82, 94))
    _membro(s, [(88, 67), (98, 78), (99, 86)], pano, 7, 6)
    s.lin([(66, 100), (92, 88)], "#a8742e", 7, True).lin([(62, 102), (68, 99)], "#e0b050", 9, True).lin([(80, 94), (84, 92)], "#e0b050", 8)
    mao(s, 82, 94, -1)
    _sobe(base, s)
    # braço do cajado, com o sino do alarme
    s = _camada(W, H).lin([(28, 24), (31, 168)], "#7a5230", 4, True).lin([(28, 26), (20, 20), (14, 26)], "#7a5230", 3, True)
    s.pol([(10, 28), (18, 28), (22, 41), (6, 41)], "#e0b050").el(12, 40, 16, 45, "#8a5a24").lin([(8, 38), (20, 38)], "#fff0b0")
    s.pol([(28, 34), (40, 38), (29, 46)], "#c84a3a")
    _sobe(base, s)
    s = _camada(W, H)
    antebraco(s, (40, 84), (31, 70))
    _membro(s, [(53, 67), (43, 78), (40, 86)], pano, 7, 6)
    s.el(25, 63, 36, 75, p if not meio else pele)
    for k in range(4):
        s.lin([(25, 65 + k * 3), (33, 64 + k * 3)], tom(p if not meio else pele, .12), 2)
        if not meio:
            s.px(esc, (24, 65 + k * 3), (23, 65 + k * 3))
    _sobe(base, s)
    # cabeça
    h = _camada(W, H)
    if meio:
        h.lin([(70, 52), (70, 62)], tom(pele, -.15), 10, True)
        h.pol(_curva([(50, 34), (51, 16), (62, 7), (78, 7), (89, 16), (90, 34), (92, 54), (84, 50), (56, 50), (48, 54), (50, 34)], 5), cab)            # cabelo, atrás
        for d in (-1, 1):                                                               # orelha de suricato, redonda e baixa
            h.el(X + d * 21 - 7, 21, X + d * 21 + 7, 35, p).el(X + d * 21 - 4, 24, X + d * 21 + 4, 33, esc, False)
        h.pol(_curva([(54, 26), (62, 16), (78, 16), (86, 26), (85, 40), (78, 50), (70, 55), (62, 50), (55, 40), (54, 26)], 5), pele)
        for d in (-1, 1):                                                               # a mancha, em gota, como sombra de olho
            h.pol(_curva([(X + d * 4, 32), (X + d * 9, 27), (X + d * 15, 30), (X + d * 16, 38), (X + d * 11, 37), (X + d * 6, 37), (X + d * 4, 32)], 4), "#5e3a2c", False)
            h.pol([(X + d * 5, 33), (X + d * 9, 30), (X + d * 13, 33), (X + d * 9, 36)], "#fbf4e4", False).ret(X + d * 9 - 1, 31, X + d * 9 + 1, 35, "#6a3a12", False).px("#120a08", (X + d * 9, 32), (X + d * 9, 33), (X + d * 9, 34)).luz("#ffffff", (X + d * 9 - 1, 31))
            h.lin([(X + d * 4, 27), (X + d * 13, 24)], "#6a4424", 2)
            h.px(tom(pele, .25), (X + d * 11, 42), (X + d * 12, 42)).px(tom(pele, -.2), (X + d * 8, 41), (X + d * 10, 43))
        h.lin([(70, 36), (69, 41), (72, 42)], tom(pele, -.3)).lin([(64, 47), (70, 49), (77, 46)], "#6a2a2a", 2).px("#fbf4e4", (69, 48), (71, 48))
        for m in ([(52, 30), (54, 14), (66, 6), (72, 9), (62, 18)], [(68, 6), (82, 8), (90, 20), (88, 32), (80, 17)], [(64, 8), (74, 6), (73, 20), (66, 15)]):
            h.pol(m, tom(cab, .12))
        h.lin([(56, 12), (62, 8)], tom(cab, .45), 2).lin([(78, 9), (85, 15)], tom(cab, .45), 2)
    else:
        h.lin([(70, 50), (70, 62)], p, 15, True)
        for d in (-1, 1):
            h.el(X + d * 21 - 6, 22, X + d * 21 + 6, 36, esc).el(X + d * 21 - 3, 25, X + d * 21 + 3, 33, "#6a4c3e", False)
        h.pol(_curva([(50, 26), (55, 13), (70, 6), (85, 13), (90, 26), (87, 38), (79, 46), (75, 57), (70, 60), (65, 57), (61, 46), (53, 38), (50, 26)], 6), p)
        _pelo(h, 50, 8, 90, 46, p, 90, 4, 6)
        h.pol(_curva([(63, 34), (70, 28), (77, 34), (78, 46), (74, 57), (70, 59), (66, 57), (62, 46), (63, 34)], 5), cl)                                          # focinho comprido e claro
        for d in (-1, 1):
            h.pol([(X + d * 9, 38), (X + d * 19, 36), (X + d * 16, 46), (X + d * 9, 51)], tom(p, .22), False)                                                                       # bochecha
            h.pol(_curva([(X + d * 4, 29), (X + d * 9, 20), (X + d * 16, 21), (X + d * 19, 31), (X + d * 14, 35), (X + d * 7, 35), (X + d * 4, 29)], 5), esc, False)  # a mancha
            h.el(X + d * 10 - 4, 24, X + d * 10 + 4, 32, "#e8a038", False).el(X + d * 10 - 2, 25, X + d * 10 + 2, 31, "#120a08", False).luz("#ffffff", (X + d * 10 - 1, 26), (X + d * 10, 26)).lin([(X + d * 5, 22), (X + d * 15, 20)], tom(p, .3), 2)
        h.pol([(64, 47), (76, 47), (73, 53), (67, 53)], esc).luz("#ffffff", (67, 48), (68, 48)).lin([(70, 53), (70, 56)], esc).lin([(65, 57), (70, 56), (75, 57)], esc)
        for m in ([(58, 14), (60, 2), (67, 7), (68, 16)], [(64, 15), (69, 0), (75, 6), (74, 17)], [(71, 16), (79, 2), (82, 9), (82, 15)]):                     # topete
            h.pol(m, lis)
    _sobe(base, h)
    if not meio:                                                                        # lenço de família
        s = _camada(W, H).pol([(56, 58), (63, 57), (70, 66), (77, 57), (84, 58), (85, 66), (74, 80), (70, 84), (66, 80), (55, 66)], "#c8583a").lin([(60, 64), (69, 76)], "#f0d8a0").lin([(80, 64), (71, 76)], "#f0d8a0")
        _sobe(base, s)
    return base.img


# ---------------------------------------------------------------- Inferno: os onze tigres
def _listras(s, x0, x1, topo, base_y, cor, n=7, luz=None, inclina=5):
    """Listras de tigre, em cunha, que descem do lombo e só pintam onde existe corpo."""
    m = _camada(s.w, s.h)
    pts = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        k = .62 if i % 2 else .9
        a = _curva([(x, topo), (x + inclina, topo + (base_y - topo) * .4), (x - inclina * .4, topo + (base_y - topo) * k)], 5)
        m.lin(a[:len(a) // 2 + 1], cor, 5).lin(a[len(a) // 2:], cor, 3)
        pts += [(round(px), round(py)) for px, py in a[::2]]
    a = s.img.getchannel("A")
    s.img = Image.alpha_composite(s.img, Image.composite(m.img, Image.new("RGBA", s.img.size), a))
    if luz:
        s.luz(luz, *[k for k in pts if 0 <= k[0] < s.w and 0 <= k[1] < s.h and s.img.getpixel(k)[3]])


def _tigre(s, pele, lava, claro, olho, sabre=9, W=210):
    """Um tigre andando pra direita, em 210x150. A listra é a lava: por isso ela é clara, e o bicho é que é escuro."""
    k = _camada(W, 150)
    _membro(k, [(44, 74), (20, 66), (10, 44), (22, 26)], pele, 7, 4.5)                    # cauda
    for i, (x, y) in enumerate(_curva([(44, 74), (20, 66), (10, 44), (22, 26)], 3)[1:]):
        k.lin([(x - 6, y - 2), (x + 6, y + 2)], lava, 2)
    k.pol([(16, 30), (20, 10), (24, 18), (30, 6), (30, 28)], lava).pol([(20, 28), (23, 18), (27, 28)], claro, False)
    _sobe(s, k)
    for pts, c in (([(60, 86), (52, 104), (64, 122), (58, 138)], -.22), ([(140, 88), (150, 108), (146, 124), (150, 138)], -.22), ([(48, 82), (36, 104), (48, 122), (40, 140)], .03), ([(126, 86), (122, 108), (130, 124), (126, 140)], .03)):
        k = _camada(W, 150)
        _membro(k, pts, tom(pele, c), 15, 8)
        x, y = pts[-1]
        k.el(x - 10, y - 6, x + 15, y + 7, tom(pele, c))
        for d in (2, 7, 12):
            k.pol([(x + d - 2, y + 3), (x + d + 2, y + 3), (x + d + 3, y + 10)], claro, False)
        _listras(k, x - 8, x + 12, y - 44, y - 6, lava, 3, None, 3)
        _sobe(s, k)
    k = _camada(W, 150)
    k.pol(_curva([(34, 78), (44, 56), (74, 50), (106, 56), (136, 44), (156, 54), (154, 88), (132, 104), (96, 98), (62, 104), (40, 96), (34, 78)], 6), pele).pol(_curva([(60, 98), (96, 92), (136, 98), (120, 106), (80, 104)], 4), tom(pele, .1))
    _listras(k, 46, 150, 46, 104, lava, 9, claro)
    _sobe(s, k)
    k = _camada(W, 150)
    for x in (148, 176):
        k.el(x - 7, 22, x + 7, 38, pele).el(x - 3, 26, x + 3, 34, lava, False)
    k.pol(_curva([(138, 52), (144, 34), (162, 27), (180, 34), (188, 50), (184, 70), (172, 82), (152, 80), (140, 70), (138, 52)], 5), pele)
    for d, x in ((-1, 140), (1, 188)):                                                    # suíças em chama
        k.pol([(x, 52), (x + d * 11, 60), (x + d * 2, 64), (x + d * 9, 76), (x - d * 3, 74), (x - d * 6, 56)], lava)
    for a, b in (([(162, 27), (162, 40)], 4), ([(153, 30), (156, 41)], 3), ([(171, 30), (168, 41)], 3), ([(141, 48), (150, 52)], 3), ([(186, 48), (177, 52)], 3), ([(142, 58), (150, 60)], 2), ([(186, 58), (178, 60)], 2)):
        k.lin(a, lava, b).luz(claro, a[0], a[1])
    k.el(152, 56, 176, 78, tom(pele, .22)).pol([(158, 54), (170, 54), (164, 62)], "#1a0c0c").lin([(164, 61), (164, 66)], "#1a0c0c")
    k.pol([(154, 66), (174, 66), (170, 82), (158, 82)], claro, False).pol([(156, 68), (172, 68), (169, 80), (159, 80)], lava if sabre > 40 else "#ff7a1a", False)
    for x in (156, 172):
        k.pol([(x - 3, 65), (x + 3, 65), (x, 65 + sabre)], "#fff4dc")
    for x in (161, 167):
        k.pol([(x - 1, 82), (x + 2, 82), (x, 76)], "#fff4dc", False)
    for x in (154, 174):
        k.pol([(x - 6, 49), (x + 5, 47), (x + 4, 53), (x - 4, 53)], "#120606", False).luz(olho, *[(x + a, 50) for a in range(-3, 4)], *[(x + a, 51) for a in range(-2, 3)]).luz("#ffffff", (x, 50))
    _sobe(s, k)
    return s


def _pingos(s, pts):
    for x, y in pts:
        s.pol([(x - 2, y), (x + 2, y), (x, y + 6)], "#ff7a1a").luz("#ffe08a", (x, y + 2))


def tigrelava(q=0):
    s = _camada(210, 150)
    k = _camada(210, 150)                                                                # a pegada que ele deixa
    for x in (44, 66, 132, 156):
        k.el(x - 14, 138, x + 22, 148, "#c8421a").el(x - 6, 141, x + 14, 146, "#ffb040", False)
    _sobe(s, k)
    _tigre(s, "#2e2426", "#ff7a1a", "#ffd45a", "#fff0a0", 13)
    k = _camada(210, 150)
    _pingos(k, ((164, 86), (92, 106), (118, 104)))
    _sobe(s, k)
    return s.img


def tigrelava_filhote(q=0):
    """Onze passos de comprimento de uma jaula que não existe mais: este nasceu depois dela."""
    base = _camada(96, 84)
    p, l, c = "#4a3634", "#ff8a2a", "#ffe08a"
    s = _camada(96, 84)
    _membro(s, [(24, 58), (8, 52), (8, 34)], p, 5, 3), s.pol([(3, 36), (7, 22), (13, 36)], l)
    for x in (28, 58):
        s.lin([(x, 62), (x, 76)], p, 11, True).el(x - 8, 70, x + 9, 82, p)
    s.pol(_curva([(18, 58), (28, 44), (50, 42), (68, 50), (68, 68), (46, 74), (24, 72), (18, 58)], 5), p)
    _listras(s, 26, 62, 40, 70, l, 5, c, 3)
    _sobe(base, s)
    h = _camada(96, 84)
    for x in (44, 80):
        h.el(x - 8, 8, x + 8, 24, p).el(x - 4, 12, x + 4, 20, l, False)
    h.el(38, 12, 86, 56, p).el(50, 36, 74, 54, tom(p, .28)).pol([(58, 36), (66, 36), (62, 41)], "#1a0c0c").lin([(57, 46), (62, 44), (67, 46)], "#1a0c0c", 2).pol([(57, 47), (60, 47), (58, 51)], "#fff4dc", False).pol([(64, 47), (67, 47), (66, 51)], "#fff4dc", False)
    for a in ([(62, 12), (62, 22)], [(54, 14), (56, 22)], [(70, 14), (68, 22)], [(39, 34), (46, 35)], [(85, 34), (78, 35)], [(41, 41), (47, 41)], [(83, 41), (77, 41)]):
        h.lin(a, l, 3).luz(c, a[1])
    for x in (52, 72):
        h.el(x - 6, 24, x + 6, 36, "#ffe8a0", False).ret(x - 2, 26, x + 2, 34, "#1a0c0c", False).luz("#ffffff", (x - 1, 28), (x, 28))
    _sobe(base, h)
    return base.img


def dentevulcao(q=0, frio=False):
    """O mais velho dos onze. Cresceu tanto que o lombo virou cratera, e o dente, montanha."""
    W, H = 240, 210
    base = _camada(W, H)
    pele, lava, claro, olho = ("#22262e", "#5a6a7e", "#a8c0d8", "#8ad8ff") if frio else ("#3a2a28", "#ff5a1a", "#ffc84a", "#ffffff")
    k = _camada(W, H)
    if not frio:
        for x, y, r in ((92, 22, 13), (108, 12, 11), (76, 12, 9), (120, 26, 9), (98, 4, 8)):
            k.el(x - r, y - r + 4, x + r, y + r + 4, "#6a5a5a")
    k.pol([(58, 122), (74, 74), (84, 44), (92, 50), (102, 42), (112, 48), (120, 72), (140, 118)], tom(pele, -.05))
    for a in ([(84, 46), (80, 74), (68, 100), (66, 120)], [(102, 44), (100, 70), (108, 92), (102, 118)], [(112, 48), (120, 80), (128, 116)]):
        r = _curva(a, 7)
        k.lin(r, lava, 5).luz(claro, *[(round(x), round(y)) for x, y in r[::2]])
    k.pol([(84, 44), (92, 50), (102, 42), (112, 48), (106, 54), (90, 55)], claro if not frio else "#3a4654", False)
    for x, y in ((66, 92), (124, 90), (76, 70), (134, 108)):
        k.pol([(x - 8, y + 6), (x - 2, y - 10), (x + 6, y + 5)], tom(pele, .12))
    _sobe(base, k)
    t = _camada(210, 150)
    _tigre(t, pele, lava, claro, olho, 46)
    base.img.alpha_composite(t.img, (6, 58))
    if not frio:
        k = _camada(W, H)
        for x, y in ((92, 30), (108, 34), (84, 18), (118, 16), (72, 32), (130, 38)):
            k.pol([(x - 2, y - 2), (x + 3, y - 1), (x + 1, y + 3)], "#ff7a1a").luz("#ffe08a", (x, y))
        _sobe(base, k)
    return base.img


def listraviva(q=0):
    """Só as listras. O bicho que as usava já queimou inteiro."""
    t = _camada(210, 150)
    _tigre(t, "#3a2a28", "#ff00ff", "#ff00ff", "#ff00ff", 14)
    s = _camada(210, 150)
    corpo_, tinta = t.img.load(), s.img.load()
    for y in range(150):
        for x in range(210):
            r, g, b, a = corpo_[x, y]
            if not a:
                continue
            if r > 120 and b > 120 and g < 140:                                           # era listra: fica, acesa
                tinta[x, y] = (255, 168 if (x + y) % 5 else 224, 58 if (x * 3 + y) % 4 else 120, 255)
            elif r > 230 and g > 220:
                tinta[x, y] = (255, 244, 220, 255)                                        # dente e pupila
            elif (x + 2 * y) % 9 == 0:
                tinta[x, y] = (232, 120, 60, 90)                                          # o ar tremendo em volta
    borda = _camada(210, 150)
    borda.img = s.img.point(lambda v: v)
    solido = borda.img.getchannel("A").point(lambda v: 255 if v > 200 else 0)
    from PIL import ImageChops
    volta = solido
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        m = Image.new("L", solido.size, 0)
        m.paste(solido, (dx, dy))
        volta = ImageChops.lighter(volta, m)
    fora = Image.new("RGBA", solido.size, (110, 24, 12, 255))
    fora.putalpha(ImageChops.subtract(volta, solido))
    return Image.alpha_composite(borda.img, fora)


# ---------------------------------------------------------------- a cena da coroação
def taca_da_coroacao():
    """O salão no minuto depois do brinde: a taça grande no meio, e em volta quem mudou."""
    W, H = 480, 230
    base = _camada(W, H)
    s = _camada(W, H).ret(0, 0, W - 1, 172, "#3a2048", False).pol([(0, 172), (W, 172), (W, H), (0, H)], "#5a3a4a", False)
    for x in range(-60, W + 60, 40):
        s.lin([(W / 2 + (x - W / 2) * .55, 172), (x, H)], "#4a2e3e")
    for y in (182, 196, 214):
        s.lin([(0, y), (W, y)], "#4a2e3e")
    for x in (34, 120, 330, 416):
        s.pol([(x, 150), (x, 62), (x + 15, 36), (x + 30, 62), (x + 30, 150)], "#8a5ab0", False).pol([(x + 3, 148), (x + 3, 64), (x + 15, 42), (x + 27, 64), (x + 27, 148)], "#e8b0d8", False).lin([(x + 15, 42), (x + 15, 148)], "#8a5ab0", 2).lin([(x + 3, 92), (x + 27, 92)], "#8a5ab0", 2)
    for x in (84, 176, 296, 388):
        s.ret(x - 7, 14, x + 7, 176, "#7a5a8a").ret(x - 11, 170, x + 11, 178, "#9a7aa8").ret(x - 11, 10, x + 11, 18, "#9a7aa8")
        s.lin(_curva([(x - 6, 172), (x + 7, 140), (x - 7, 104), (x + 7, 66), (x - 5, 30)], 8), "#4f8a4c", 3, True)
        for k in range(5):
            s.el(x + (-1) ** k * 8 - 4, 38 + k * 28, x + (-1) ** k * 8 + 4, 46 + k * 28, "#8a3a8e")
    s.lin(_curva([(0, 14), (84, 26), (176, 12), (240, 28), (296, 12), (388, 26), (480, 14)], 8), "#4f8a4c", 4, True)
    base.img = s.img
    t = _camada(W, H)                                                                   # a taça
    t.pol([(208, 196), (272, 196), (282, 212), (198, 212)], "#a87a30").pol([(232, 140), (248, 140), (252, 198), (228, 198)], "#d8a848").el(228, 156, 252, 172, "#e8c060")
    t.pol(_curva([(190, 74), (194, 110), (212, 134), (240, 144), (268, 134), (286, 110), (290, 74), (190, 74)], 6), "#e0b050").el(188, 64, 292, 86, "#f4d890").el(195, 68, 285, 82, "#7a1a4a", False)
    for x in (206, 223, 240, 257, 274):
        t.el(x - 5, 96, x + 5, 108, "#8a3a8e").luz("#f0d0ff", (x - 1, 99))
    t.luz("#ff9ad8", (214, 74), (230, 72), (246, 76), (262, 73), (238, 70))
    _sobe(base, t)
    l = _camada(W, H)
    for i in range(46):
        a = i * 2.4
        r = 30 + (i * 13) % 74
        l.luz("#f0a0f0" if i % 3 else "#fff0c0", (round(240 + math.cos(a) * r), round(48 + math.sin(a) * r * .55)))
    base.img = Image.alpha_composite(base.img, l.img)
    for fn, x, y, k in ((ogro, 14, 84, 1), (spriggan, 88, 32, 1), (noitibo, 322, 4, .62), (trollpedra, 338, 84, 1), (bugbear, 276, 98, 1)):
        im = fn()
        if k != 1:
            im = im.resize((round(im.width * k), round(im.height * k)), Image.NEAREST)
        base.img.paste(im, (x, y), im)
    from gente_futura import ROXO
    for i, x in (("purpuro", 212), ("vinagre", 430), ("purpuro", 4)):
        im = corpo(ROXO[i], 0)
        im = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
        im = im.transpose(Image.FLIP_LEFT_RIGHT) if x > 300 else im
        base.img.paste(im, (x, 158 if x != 4 else 160), im)
    return base.img


FIGURAS = {f.__name__: f for f in (spriggan, spriggan_carvalho, bugbear, ogro, trollpedra, noitibo, austral, glacial, atlante, indico, tritao, musgo, gremlins, prego, kooka, kooka_papao, kooka_eco, kooka_colcha, lupercio, lupercio_dia, uivado, geminado, acanto, danado, suricato, tigrelava, tigrelava_filhote, dentevulcao, listraviva, taca_da_coroacao)}
FIGURAS["feral_suricato"] = FIGURAS.pop("suricato")
FIGURAS["meio_suricato"] = lambda: suricato(0, True)
FIGURAS["dentevulcao_extinto"] = lambda: dentevulcao(0, True)
FIGURAS["geminado_acordo"] = lambda: geminado(0, True)
DESENHO = {}
