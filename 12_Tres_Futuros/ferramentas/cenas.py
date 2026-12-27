"""
As três cenas de trono, que também são as capas. Uso: python3 cenas.py

  Icarus no trono, satisfeito, entre ruínas em chamas
  Amaro num trono simples, no vinhedo, com o Cromo ao pé
  O trono vazio do Domínio, quebrado, com a coroa podre

Cada cena tem 480x270 pontos, ampliados 4 vezes. Semente fixa.
"""
import math
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import feras_futuras as F
from pixel import Sprite, tom, rgb
from gerar_mapas import ruido, hexa, BAYER

RAIZ = Path(__file__).resolve().parent.parent
W, H, K = 480, 270, 4
D4 = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]


def ceu(cores, ate, semente, nuvem=.35):
    """Degradê pontilhado, rasgado por ruído."""
    n = ruido(W, H, 90, semente)
    yy = np.mgrid[0:H, 0:W][0] / ate
    v = np.clip(yy + (n - .5) * nuvem + D4 * .13, 0, .999) * len(cores)
    return np.stack([hexa(c) for c in cores])[v.astype(int)]


def tela(img):
    return Image.fromarray(img.clip(0, 255).astype("uint8")).convert("RGBA")


def cola(im, s, x, y):
    im.alpha_composite(s if isinstance(s, Image.Image) else s.fim(), (int(x), int(y))) if x >= 0 and y >= 0 else im.paste(s if isinstance(s, Image.Image) else s.fim(), (int(x), int(y)), s if isinstance(s, Image.Image) else s.img)


def halo(im, x, y, r, cor, forca=.5):
    """Luz em anéis pontilhados, sem borrar o pixel."""
    a = np.array(im, float)
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.hypot(xx - x, (yy - y) * 1.15) / r, 0, 1)
    g = np.floor((g + D4 * .16) * 6) / 6
    a[..., :3] += (np.array(rgb(cor)) - a[..., :3]) * np.clip(g, 0, 1)[..., None] * forca
    return tela(a[..., :3])


def chama(s, x, y, a, rnd):
    l = a * .42
    s.pol([(x - l, y), (x - l * .7, y - a * .5), (x - l * .2, y - a * .35), (x + rnd.uniform(-2, 2), y - a), (x + l * .4, y - a * .4), (x + l * .8, y - a * .6), (x + l, y)], "#d83a1a", False)
    s.pol([(x - l * .6, y), (x - l * .3, y - a * .36), (x, y - a * .68), (x + l * .4, y - a * .3), (x + l * .6, y)], "#ff8a2a", False).pol([(x - l * .3, y), (x, y - a * .4), (x + l * .3, y)], "#ffe08a", False)


def cranio(s, x, y, c="#e0d4b8", k=1.0):
    s.el(x - 5 * k, y - 6 * k, x + 5 * k, y + 3 * k, c).ret(x - 3 * k, y + 1 * k, x + 3 * k, y + 5 * k, c)
    s.ret(x - 3 * k, y - 2 * k, x - 1 * k, y, "#1a1014", False).ret(x + 1 * k, y - 2 * k, x + 3 * k, y, "#1a1014", False).px("#1a1014", (x, y + 1), (x - 1, y + 4), (x + 1, y + 4))


def osso(s, x, y, a, t=12, c="#d8ccb0"):
    dx, dy = math.cos(a) * t, math.sin(a) * t
    s.lin([(x, y), (x + dx, y + dy)], c, 2, True)
    for px, py in ((x, y), (x + dx, y + dy)):
        s.el(px - 2, py - 2, px + 1, py + 1, c)


# ------------------------------------------------------------------ Inferno Abissal
def cena_icarus():
    rnd = random.Random(66)
    im = tela(ceu(["#14060c", "#240a12", "#3c0e18", "#5e1620", "#8a2422", "#b83e22", "#e0662a", "#f89a3a"], 215, 3, .5))
    im = halo(im, 240, 96, 150, "#ffb04a", .55)
    # cidade destruída, em duas camadas
    for tomz, base, cor in ((0, 196, "#4a1620"), (1, 212, "#260c14")):
        s = Sprite(W, H)
        x = -10
        while x < W:
            w, a = rnd.randint(16, 34), rnd.randint(34, 96) - (30 if abs(x - 232) < 70 else 0)
            q = [(x, base), (x, base - a)] + [(x + w * k / 5, base - a + rnd.randint(-12, 14)) for k in range(1, 5)] + [(x + w, base - a + rnd.randint(4, 24)), (x + w, base)]
            s.pol(q, cor)
            for yj in range(int(base - a) + 16, base - 6, 9):
                for xj in range(int(x) + 4, int(x + w) - 4, 7):
                    if rnd.random() < .45:
                        s.ret(xj, yj, xj + 2, yj + 4, rnd.choice(("#ff8a2a", "#ffd070", "#120408", "#120408")), False)
            if rnd.random() < .7:
                chama(s, x + w / 2, base - a + 10, rnd.randint(16, 34), rnd)
            x += w + rnd.randint(-3, 7)
        cola(im, s, 0, 0)
    d = ImageDraw.Draw(im)
    # chão rachado
    g = np.array(im, float)
    n = ruido(W, H, 26, 9)
    yy, xx = np.mgrid[0:H, 0:W]
    chao = yy > 206 + (n - .5) * 8
    g[chao, :3] = np.stack([hexa(c) for c in ("#1a0a10", "#2a1016", "#3a161c", "#4e2022")])[np.clip(((n + D4 * .25) * 4).astype(int), 0, 3)][chao]
    veio = chao & (np.abs(n - .5) < .012)
    g[veio, :3] = hexa("#ff8a2a")
    im = tela(g[..., :3])
    # trono: espinhos de osso e ferro, sobre uma escada de crânios
    s = Sprite(W, H)
    for a in range(-5, 6):
        x = 240 + a * 15
        s.pol([(x - 8, 150), (x + 8, 150), (240 + a * 25, 34 + abs(a) * 13)], ("#1c1018", "#30202a")[a % 2])
        s.lin([(x, 146), (240 + a * 24.4, 40 + abs(a) * 13)], "#7a2a2a")
    s.pol([(196, 64), (284, 64), (296, 206), (184, 206)], "#2a1c26").pol([(204, 74), (276, 74), (282, 196), (198, 196)], "#5a1420")
    for y in range(84, 190, 16):
        for x in range(212, 274, 16):
            s.px("#d8a040", (x, y), (x + 1, y), (x, y + 1))
    s.pol([(166, 150), (200, 146), (202, 160), (168, 164)], "#3a2832").pol([(280, 146), (314, 150), (312, 164), (278, 160)], "#3a2832").pol([(170, 162), (186, 160), (188, 214), (166, 214)], "#2a1c26").pol([(294, 160), (310, 162), (314, 214), (292, 214)], "#2a1c26")
    cranio(s, 172, 152, k=1.3), cranio(s, 308, 152, k=1.3), cranio(s, 240, 56, k=1.8)
    s.luz("#ff5a3a", (237, 55), (238, 55), (242, 55), (243, 55))
    s.pol([(140, 214), (340, 214), (352, 228), (128, 228)], "#33222c").pol([(116, 228), (364, 228), (378, 244), (102, 244)], "#281a22").pol([(88, 244), (392, 244), (410, 262), (70, 262)], "#1e131a")
    for y, x0, x1 in ((222, 138, 344), (237, 112, 370), (254, 84, 398)):
        for x in range(x0, x1, 13):
            if abs(x - 240) > 42 or y > 230:
                cranio(s, x + rnd.randint(-1, 1), y, tom("#d8ccb0", rnd.uniform(-.35, .05)), .9)
    cola(im, s, 0, 0)
    # asas e caudas, atrás dele
    for lado, x in ((-1, 228), (1, 252)):
        a = Sprite(W, H)
        F._pena(a, x, 118, lado, 0)
        cola(im, a, 0, 0)
    for pts, lado, b in ((((226, 176), (186, 206), (146, 196), (124, 160), (132, 122), (156, 98)), 1, "#9a5230"), (((254, 176), (296, 208), (346, 214), (384, 196), (394, 160), (378, 130)), -1, "#c8ccd8"), (((222, 184), (188, 222), (138, 236), (92, 226), (66, 196)), 1, "#b02a3a")):
        cola(im, F._cauda_cromo(W, H, list(pts), lado, b), 0, 0)
    cola(im, F.icarus_sentado(), 150, 62)
    f = F._ceifacetro(1.0).fim()
    cola(im, f, 250, 18)
    m = Sprite(24, 20)
    m.el(2, 2, 20, 17, "#dce0ec")
    for i in range(4):
        m.lin([(4 + i * 4, 6), (3 + i * 4, 15)], "#8a92a8")
    cola(im, m, 301, 140)
    # a almofada do gato, ao lado do trono; é a única coisa limpa da cena
    s = Sprite(W, H)
    s.el(332, 208, 368, 222, "#8a3a5a").el(338, 206, 362, 216, "#a84a6e").px("#ffffff", (348, 209), (351, 211), (344, 212)).lin([(342, 213), (356, 213)], "#7a2a4a")
    # mortos e restos, na frente
    for x, y, c, v in ((30, 236, "#7a4a4a", 1), (424, 238, "#5a4a5a", -1), (96, 254, "#4a3a44", 1), (372, 256, "#6a4a3a", -1)):
        s.pol([(x, y), (x + v * 30, y - 5), (x + v * 34, y + 6), (x + v * 4, y + 9)], c).el(x - 8 if v > 0 else x, y - 4, x + 2 if v > 0 else x + 10, y + 7, "#c8a898").lin([(x + v * 14, y + 2), (x + v * 20, y + 14)], c, 4, True).lin([(x + v * 32, y), (x + v * 50, y + 4)], tom(c, -.3), 5, True)
        s.lin([(x + v * 16, y - 4), (x + v * 24, y - 30)], "#8a7a6a", 2).pol([(x + v * 24 - 2, y - 29), (x + v * 24 + 3, y - 30), (x + v * 25, y - 40)], "#c8ccd4")
    for _ in range(34):
        x = rnd.choice((rnd.randint(4, 120), rnd.randint(360, 474)))
        osso(s, x, rnd.randint(222, 264), rnd.uniform(0, 6.2), rnd.randint(7, 14), tom("#d8ccb0", rnd.uniform(-.4, 0)))
    for x, y in ((18, 260), (62, 226), (140, 262), (330, 264), (408, 226), (456, 262), (446, 220)):
        cranio(s, x, y, k=1.2)
    for x, a in ((8, 40), (52, 28), (440, 30), (474, 44), (404, 20), (80, 18)):
        chama(s, x, 268, a, rnd)
    cola(im, s, 0, 0)
    d = ImageDraw.Draw(im)
    for _ in range(170):
        x, y = rnd.randrange(W), rnd.randrange(H - 40)
        d.point((x, y), fill=rnd.choice(("#ffb04a", "#ffe08a", "#ff6a2a", "#e8d0c0")))
    return im


# ------------------------------------------------------------------ Roxo como o Vinho
def cena_amaro():
    rnd = random.Random(13)
    im = tela(ceu(["#4a3a7a", "#6a4a8e", "#9a62a0", "#c884a8", "#e8a8a8", "#f8cca8", "#fce4b8"], 150, 21, .3))
    im = halo(im, 372, 92, 90, "#fff4d0", .8)
    s = Sprite(W, H)
    ImageDraw.Draw(im).ellipse((358, 78, 386, 106), fill="#fff8e0")
    for pts, c in ((((0, 126), (60, 96), (130, 122), (210, 92), (290, 118), (370, 98), (480, 122), (480, 170), (0, 170)), "#7a6aa0"), (((0, 142), (90, 118), (200, 140), (320, 116), (480, 140), (480, 180), (0, 180)), "#5e6a86")):
        s.pol(pts, c)
    # palácio em andaime, ao fundo
    s.ret(62, 82, 134, 136, "#d8c8e0").pol([(56, 84), (98, 60), (140, 84)], "#7a4a8a")
    for x, a in ((54, 50), (92, 34), (130, 54)):
        s.ret(x, a, x + 12, 136, "#c8b0d4").pol([(x - 3, a + 1), (x + 15, a + 1), (x + 6, a - 16)], "#6a2a72").ret(x + 4, a + 12, x + 7, a + 20, "#fce4b8", False)
    for x in range(48, 152, 13):
        s.lin([(x, 52), (x, 138)], "#a8844a")
    for y in (62, 84, 108):
        s.lin([(48, y), (150, y)], "#a8844a")
    cola(im, s, 0, 0)
    # fileiras do vinhedo, em perspectiva
    s = Sprite(W, H)
    s.pol([(0, 140), (480, 138), (480, 270), (0, 270)], "#6a8a4a")
    for k in range(-9, 10):
        x0, x1 = 240 + k * 26, 240 + k * 92
        s.pol([(x0 - 3, 142), (x0 + 3, 142), (x1 + 13, 270), (x1 - 13, 270)], "#8a6a4e", False)
    cola(im, s, 0, 0)
    for f, (y, esc) in enumerate(((150, .5), (162, .7), (178, .95), (200, 1.3))):
        s = Sprite(W, H)
        x = -20 + f * 7
        while x < W + 20:
            if abs(x - 240) > 50 + f * 14:
                a = 24 * esc
                s.lin([(x, y + 4), (x, y - a)], "#5a4030", max(1, round(2 * esc)), True)
                for k in range(5):
                    fx, fy, fr = x + rnd.uniform(-9, 9) * esc, y - a + rnd.uniform(-4, 8) * esc, rnd.uniform(5, 8) * esc
                    s.pol([(fx + math.cos(b * math.pi / 5) * fr * (1 if b % 2 else .7), fy + math.sin(b * math.pi / 5) * fr * (1 if b % 2 else .7)) for b in range(10)], rnd.choice(("#4a7a3e", "#5e9048", "#3e6a3c")))
                for k in range(3):
                    gx, gy = x + rnd.uniform(-9, 9) * esc, y - a + rnd.uniform(6, 13) * esc
                    for u, v in ((-1, 0), (1, 0), (0, 1.6), (-1.9, -1.3), (1.9, -1.3), (0, -1)):
                        s.el(gx + u * 1.5 * esc - 1.4 * esc, gy + v * 1.7 * esc - 1.4 * esc, gx + u * 1.5 * esc + 1.4 * esc, gy + v * 1.7 * esc + 1.4 * esc, "#8a3a8e", esc > .8)
            x += 26 * esc
        cola(im, s, 0, 0)
    # relva, caminho e o trono: uma cadeira de madeira boa, e só
    s = Sprite(W, H)
    s.pol([(0, 218), (110, 210), (240, 216), (370, 210), (480, 218), (480, 270), (0, 270)], "#5a8a44").pol([(196, 214), (284, 214), (326, 270), (154, 270)], "#c8a87e")
    for _ in range(420):
        x, y = rnd.randrange(W), rnd.randrange(218, H)
        if not (196 - (y - 214) * .75 < x < 284 + (y - 214) * .75):
            s.lin([(x, y), (x + rnd.randint(-1, 1), y - rnd.randint(2, 5))], rnd.choice(("#7ab05a", "#4a7638", "#8ac06a")))
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(222, H - 2)
        if not (190 - (y - 214) * .75 < x < 290 + (y - 214) * .75):
            F._flor(s, x, y, rnd.choice(("#f4a8d8", "#ffffff", "#d8a0f0", "#f8e08a")))
    mad = "#a8784a"
    s.el(182, 238, 300, 256, tom("#c8a87e", -.3), False)
    s.pol([(204, 98), (276, 98), (278, 200), (202, 200)], mad).pol([(212, 108), (268, 108), (269, 196), (211, 196)], tom(mad, -.22))
    for x in (224, 240, 256):
        s.lin([(x, 110), (x, 194)], tom(mad, -.45))
    s.pol([(200, 102), (204, 88), (222, 84), (240, 76), (258, 84), (276, 88), (280, 102)], mad).el(234, 82, 246, 94, tom(mad, .25)).px("#8a3a8e", (239, 87), (241, 87), (240, 89))
    s.ret(196, 196, 284, 208, tom(mad, .1)).ret(198, 206, 206, 250, mad).ret(274, 206, 282, 250, mad).lin([(204, 226), (276, 226)], tom(mad, -.3), 3)
    s.ret(190, 160, 206, 167, tom(mad, .15)).ret(274, 160, 290, 167, tom(mad, .15)).ret(192, 166, 198, 200, mad).ret(282, 166, 288, 200, mad)
    for pts in (((200, 214), (194, 180), (203, 150), (198, 118), (210, 90), (232, 76)), ((282, 210), (288, 176), (278, 146), (284, 112), (270, 88), (250, 76))):
        c = F._curva(pts, 8)
        s.lin(c, "#4a7a3e", 2)
        for x, y in c[::5]:
            s.pol([(x, y), (x + 4, y - 4), (x + 6, y + 1), (x + 2, y + 3)], "#6aa04a")
        for x, y in c[3::11]:
            F._flor(s, round(x) - 3, round(y), "#f4a8d8")
    cola(im, s, 0, 0)
    cola(im, F.amaro(True), 240 - 46, 118)
    # Cromo, pequeno, na sombra
    g = F._gato(0).fim()
    s = Sprite(W, H)
    s.el(298, 250, 332, 258, tom("#5a8a44", -.35), False)
    cola(im, s, 0, 0)
    cola(im, g, 300, 232)
    s = Sprite(W, H)                                              # suco, não vinho
    s.ret(150, 232, 172, 250, mad).lin([(148, 232), (174, 232)], tom(mad, .3), 2).pol([(157, 220), (165, 220), (164, 231), (158, 231)], "#dcecf4").pol([(158, 224), (164, 224), (163, 230), (159, 230)], "#8a3a8e", False)
    cola(im, s, 0, 0)
    d = ImageDraw.Draw(im)
    for _ in range(46):
        x, y = rnd.randrange(W), rnd.randrange(60, H)
        d.point((x, y), fill=rnd.choice(("#fff4d0", "#f4c8e8")))
    return im


# ------------------------------------------------------------------ Cemitério das Fadas
def cena_trono_quebrado():
    rnd = random.Random(40)
    im = tela(ceu(["#1a2628", "#22302f", "#2c3e3a", "#384e46", "#4a6454"], 210, 31, .4))
    im = halo(im, 330, 34, 120, "#c8e0b0", .5)
    s = Sprite(W, H)
    d = ImageDraw.Draw(im)
    d.ellipse((314, 16, 350, 52), fill="#dcecc0"), d.ellipse((320, 22, 328, 30), fill="#c0d4a4"), d.ellipse((334, 34, 344, 42), fill="#c0d4a4")
    # a cidade, pela parede que caiu
    for x, a, w in ((206, 60, 16), (232, 92, 14), (268, 74, 20), (300, 104, 14), (330, 66, 24), (364, 88, 16), (392, 56, 20)):
        s.pol([(x, 176), (x, 176 - a), (x + w * .4, 170 - a), (x + w * .7, 182 - a), (x + w, 176 - a + rnd.randint(4, 14)), (x + w, 176)], "#26332f", False)
    s.luz("#ffd070", (238, 110), (305, 98), (338, 130))
    cola(im, s, 0, 0)
    # paredes em volta do buraco
    s = Sprite(W, H)
    parede = "#4a5650"
    s.pol([(0, 0), (208, 0), (200, 22), (188, 30), (194, 52), (180, 70), (188, 96), (172, 116), (180, 142), (168, 180), (0, 200)], parede).pol([(480, 0), (392, 0), (398, 20), (412, 34), (404, 58), (420, 76), (412, 104), (430, 126), (424, 160), (438, 184), (480, 196)], parede)
    s.pol([(200, 0), (396, 0), (380, 10), (352, 6), (330, 16), (300, 8), (268, 18), (240, 8), (214, 16)], tom(parede, -.2))
    for y in range(12, 196, 14):
        for x in range((y // 14) % 2 * 12 - 6, W, 24):
            if (x < 156 or x > 440) and rnd.random() < .85:
                s.lin([(x, y), (x + 22, y)], tom(parede, -.35)).lin([(x, y), (x, y + 13)], tom(parede, -.35))
    # estandarte rasgado e janela
    s.pol([(60, 20), (96, 20), (95, 104), (86, 92), (80, 116), (72, 96), (62, 110)], "#5a3a5e").lin([(78, 24), (77, 104)], "#8a7a8e").el(70, 44, 87, 62, "#8a8468").lin([(56, 19), (100, 19)], "#7a6a4a", 3, True)
    cola(im, s, 0, 0)
    # chão de laje e colunas
    g = np.array(im, float)
    n = ruido(W, H, 30, 12)
    yy, xx = np.mgrid[0:H, 0:W]
    chao = yy > 184 + (n - .5) * 6
    g[chao, :3] = np.stack([hexa(c) for c in ("#2a3430", "#36423c", "#445048", "#525e54")])[np.clip(((n + D4 * .22 + (yy - 184) / 400) * 4).astype(int), 0, 3)][chao]
    for k in range(-14, 15):
        x = 240 + k * (18 + (yy - 184) * .62)
        g[chao & (np.abs(xx - x) < .7), :3] *= .62
    for y in (190, 199, 212, 230, 254):
        g[y:y + 1, :, :3] *= .62
    im = tela(g[..., :3])
    s = Sprite(W, H)
    col = "#7a857a"
    for x, topo, inteira in ((112, 0, True), (156, 96, False), (448, 60, False)):
        s.pol([(x - 13, 206), (x - 11, topo), (x - 5, topo - 5), (x + 3, topo + 6), (x + 11, topo - 2), (x + 13, 206)], col)
        for u in (-6, 0, 6):
            s.lin([(x + u, topo + 8), (x + u, 204)], tom(col, -.35))
        s.ret(x - 17, 204, x + 17, 213, tom(col, .1))
    s.pol([(330, 226), (420, 212), (426, 232), (336, 246)], col).el(322, 224, 342, 248, tom(col, .1))      # a que tombou
    for t in (.2, .45, .7):
        s.lin([(330 + 90 * t, 226 - 14 * t), (336 + 90 * t, 246 - 14 * t)], tom(col, -.35))
    cola(im, s, 0, 0)
    im = halo(im, 252, 150, 110, "#b8d8a0", .28)
    # estrado e trono partido
    s = Sprite(W, H)
    ped = "#8a8c80"
    s.pol([(168, 214), (330, 214), (344, 228), (154, 228)], "#5e6860").pol([(146, 228), (352, 228), (368, 244), (130, 244)], "#505a52")
    s.pol([(200, 214), (206, 74), (214, 58), (226, 66), (230, 48), (240, 40), (246, 58), (252, 74), (246, 92), (256, 108), (250, 128), (262, 146), (264, 160), (206, 168)], ped)      # meio encosto
    s.pol([(210, 156), (212, 86), (226, 76), (238, 82), (236, 100), (244, 114), (240, 132), (250, 152)], "#5a3a4e").px("#c8b070", (218, 100), (226, 116), (220, 132), (234, 142), (228, 94))
    for pts in (((218, 72), (224, 90), (218, 108), (226, 124)), ((244, 62), (238, 80), (246, 96))):
        s.lin(pts, tom(ped, -.6))
    s.pol([(194, 162), (276, 156), (284, 172), (196, 178)], tom(ped, .1)).pol([(196, 176), (282, 170), (276, 214), (200, 214)], tom(ped, -.15)).pol([(202, 164), (268, 159), (274, 168), (204, 173)], "#6a4458")
    s.ret(184, 138, 204, 148, ped).ret(186, 146, 198, 214, ped)                       # o braço que sobrou
    s.pol([(284, 200), (304, 188), (318, 206), (300, 216)], ped).pol([(300, 222), (322, 214), (334, 226), (312, 234)], tom(ped, -.1)).pol([(268, 206), (282, 202), (286, 214), (270, 216)], ped)
    s.pol([(288, 206), (300, 156), (316, 146), (326, 162), (322, 190), (312, 216)], tom(ped, -.05)).lin([(302, 162), (312, 186)], tom(ped, -.6)).pol([(296, 200), (306, 164), (316, 159), (314, 186)], "#5a3a4e")   # a outra metade, encostada
    for x, y in ((190, 210), (206, 120), (246, 176), (300, 214), (214, 66), (318, 152), (262, 210), (186, 150)):                 # musgo
        for _ in range(9):
            s.px(rnd.choice(("#5a8a4a", "#7aa85a", "#3e6a3c")), (x + rnd.randint(-6, 6), y + rnd.randint(-3, 4)))
    cola(im, s, 0, 0)
    # a coroa: ferrugem, buraco, fungo e o que mora dentro
    s = Sprite(74, 54)
    fer, pod = "#8a4a28", "#5a6a34"
    s.el(5, 32, 68, 50, tom(fer, -.4)).pol([(5, 40), (2, 14), (13, 28), (19, 5), (28, 26), (37, 1), (42, 16), (48, 26), (55, 8), (60, 27), (71, 17), (68, 41)], fer).pol([(5, 36), (68, 36), (67, 45), (52, 51), (22, 51), (6, 45)], tom(fer, .06))
    s.pol([(40, 10), (43, 16), (48, 26), (44, 30), (38, 22)], "#3a2418", False)              # a ponta que faltou
    for x, y, a, b in ((10, 26, 5, 6), (30, 32, 7, 5), (52, 34, 6, 7), (62, 28, 5, 5), (20, 44, 8, 4), (42, 46, 9, 4)):
        s.el(x - a, y - b, x + a, y + b, rnd.choice((pod, "#4a5a30", "#6a3a20")))
    for x, y in ((12, 34), (26, 40), (47, 38), (60, 42), (36, 28)):
        s.el(x - 2, y - 2, x + 2, y + 2, "#1a120e", False)
    for x, y in ((20, 42), (37, 43), (55, 43)):                                             # pedras cegas
        s.el(x - 4, y - 3, x + 4, y + 4, "#6a7a70").px("#2a3a34", (x - 1, y), (x, y + 1), (x + 1, y - 1))
    for x, y, h in ((8, 28, 7), (13, 26, 5), (64, 26, 8), (59, 24, 5), (31, 24, 6)):          # cogumelos
        s.lin([(x, y), (x, y - h)], "#d8d0b0").el(x - 3, y - h - 3, x + 3, y - h + 1, "#a8b088")
    for pts in (((16, 50), (15, 53)), ((34, 51), (34, 54)), ((50, 50), (51, 53))):
        s.lin(pts, "#7a9a4a", 2)
    s.lin([(47, 37), (52, 33), (57, 35), (61, 31)], "#e0b8a8", 2, True).px("#5a2a2a", (61, 31))   # verme
    s.px("#d88a4a", (4, 20), (20, 12), (37, 7), (55, 14), (69, 22), (28, 38), (62, 36))
    cola(im, s, 202, 122)
    # restos do banquete, ossos, velas e quem ficou olhando
    s = Sprite(W, H)
    for x, y, k in ((28, 232, 1.0), (70, 254, 1.2), (404, 256, 1.2), (456, 240, 1.0), (116, 238, .9)):
        cranio(s, x, y, "#c0bc9c", k)
    for _ in range(20):
        x = rnd.choice((rnd.randint(6, 130), rnd.randint(350, 470)))
        osso(s, x, rnd.randint(222, 262), rnd.uniform(0, 6.2), rnd.randint(7, 13), "#aaa88c")
    s.pol([(380, 262), (470, 250), (478, 258), (390, 270)], "#5a4636").el(424, 246, 444, 254, "#a8aca4").el(430, 248, 438, 252, "#5a2028", False)
    for x, y in ((176, 224), (182, 228), (322, 226)):
        s.ret(x, y - 9, x + 3, y, "#d8d0b0")
    s.luz("#ffd070", (183, 217), (184, 217), (183, 216), (184, 215)).luz("#fff4d0", (183, 218))
    for x, y in ((290, 98), (420, 64), (206, 50)):                                          # corvos
        s.el(x - 5, y - 4, x + 5, y + 3, "#12181a").el(x + 3, y - 8, x + 9, y - 2, "#12181a").pol([(x + 9, y - 6), (x + 13, y - 4), (x + 9, y - 3)], "#a89a70").lin([(x - 5, y), (x - 11, y + 3)], "#12181a", 3).luz("#d8ff90", (x + 6, y - 5))
    cola(im, s, 0, 0)
    for v, x, y in (("", 28, 146), ("conviva_alado", 392, 132)):                            # dois convivas, na sombra
        c = np.array(F.conviva(0, v), float)
        olho = c[..., :3].sum(-1) > 610
        c[..., :3] = np.where(olho[..., None], c[..., :3], c[..., :3] * .38 + np.array([18, 28, 26]))
        cola(im, Image.fromarray(c.astype("uint8")), x, y)
    # onde queimaram os dois na última noite: um círculo de cinza em que ninguém pisa, e uma flor recente
    s = Sprite(W, H)
    s.el(334, 232, 382, 248, "#1c1e1c", False).el(339, 234, 377, 246, "#3a3c38", False).lin([(344, 242), (356, 238)], "#141412", 2).lin([(362, 243), (371, 238)], "#141412", 2)
    s.lin([(358, 241), (361, 230)], "#6a8a5a", 1).el(358, 226, 364, 231, "#f4f0f4", False).px("#e8c060", (361, 228), (361, 229))
    cola(im, s, 0, 0)
    d = ImageDraw.Draw(im)
    for _ in range(60):
        d.point((rnd.randint(180, 400), rnd.randint(10, 220)), fill=rnd.choice(("#c8dcb0", "#8aa88a")))
    return im


CENAS = {"inferno_abissal": cena_icarus, "roxo_como_o_vinho": cena_amaro, "cemiterio_das_fadas": cena_trono_quebrado}

if __name__ == "__main__":
    for j, f in CENAS.items():
        im = f().convert("RGB").resize((W * K, H * K), Image.NEAREST)
        im.save(RAIZ / j / "Cena.png", optimize=True)
        print("cena de", j)
