"""
Desenha os mapas em pixel art. Uso: python3 gerar_mapas.py

Saída em ../Mapas:
  Mapa_de_Arrebol.png           mundo, versão da mesa (sem segredos)
  Mapa_de_Arrebol_Mestre.png    mundo, com os lugares secretos marcados
  Mapa_de_Nova_Aurora.png       a cidade e seus onze bairros

O terreno é ruído fractal com semente fixa: rodar de novo dá o mesmo mapa.
As posições das regiões vêm de ../dados/regioes.json.
"""
import json
import math
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ.parent / "08_Identidade_e_Creditos" / "Fontes"
SAIDA = RAIZ / "Mapas"
W, H, K = 480, 270, 4            # células do mapa e tamanho de cada uma em pixels
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5


def fonte(nome, t):
    return ImageFont.truetype(str(FONTES / nome), t)


def ruido(w, h, escala, semente, oitavas=4):
    rng = np.random.default_rng(semente)
    tot, amp, soma = np.zeros((h, w)), 1.0, 0.0
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    for o in range(oitavas):
        e = escala / 2 ** o
        g = rng.random((int(h / e) + 3, int(w / e) + 3))
        x, y = xx / e, yy / e
        x0, y0 = x.astype(int), y.astype(int)
        fx, fy = x - x0, y - y0
        fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        v = (g[y0, x0] * (1 - fx) + g[y0, x0 + 1] * fx) * (1 - fy) + (g[y0 + 1, x0] * (1 - fx) + g[y0 + 1, x0 + 1] * fx) * fy
        tot += v * amp
        soma += amp
        amp *= .5
    return tot / soma


def hexa(c):
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)


BIOMAS = {
    "planicie": ("#5f8a56", "#7aa364"), "cidade": ("#55705e", "#6d8a6c"), "espinhal": ("#23503c", "#35684a"),
    "ferro": ("#7a5a48", "#9a7558"), "sal": ("#d8cfd8", "#efe6e2"), "geleira": ("#b8d4e4", "#e8f4fa"),
    "prata": ("#93a2ac", "#b9c4ca"), "semnome": ("#8c9484", "#a5ab98"), "nucleo": ("#3a2a30", "#5c3a38"),
}


def mundo():
    regs = {r["id"]: r for r in json.loads((RAIZ / "dados/regioes.json").read_text(encoding="utf-8"))}
    pos = {k: (r["mapa"][0] / 2, r["mapa"][1] / 2) for k, r in regs.items()}
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    n1, n2, n3 = ruido(W, H, 48, 7), ruido(W, H, 40, 21), ruido(W, H, 18, 5)
    # terra: elipses somadas, com a borda mordida pelo ruído
    elipses = [(235, 130, 125, 72), (131, 100, 66, 52), (334, 92, 100, 62), (376, 165, 76, 60), (412, 224, 52, 36),
               (300, 218, 86, 40), (186, 64, 62, 36), (235, 30, 112, 25), (280, 186, 74, 44)]
    terra = np.full((H, W), -9.0)
    for cx, cy, rx, ry in elipses:
        terra = np.maximum(terra, 1 - np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))
    baia = 1 - np.sqrt(((xx - 172) / 48) ** 2 + ((yy - 178 + (xx - 172) * .28) / 24) ** 2)
    terra = np.minimum(terra, .35 - baia * 1.2)
    terra += (n1 - .5) * .95 + (n3 - .5) * .35
    ilhas = [(165, 235, 13, 9), (150, 222, 7, 5), (182, 243, 8, 6), (142, 242, 9, 6), (170, 256, 7, 4), (196, 229, 5, 4),
             (128, 230, 5, 4), (155, 251, 4, 3), (60, 60, 9, 6), (48, 72, 4, 3), (440, 60, 8, 5)]
    for cx, cy, rx, ry in ilhas:
        terra = np.maximum(terra, (1 - np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)) + (n3 - .5) * .7)
    solo = terra > .06
    # biomas: região mais próxima, com a fronteira torcida por ruído
    centros = {k: pos[k] for k in ("espinhal", "ferro", "sal", "geleira", "prata", "semnome", "nucleo", "cidade")}
    peso = {"geleira": 1.25, "nucleo": .95, "ferro": 1.15, "cidade": .8, "prata": .85, "espinhal": 1.1}
    wx, wy = xx + (n2 - .5) * 44, yy + (n1 - .5) * 44
    ids = list(centros)
    dist = np.stack([np.hypot(wx - centros[k][0], (wy - centros[k][1]) * 1.25) / peso.get(k, 1) for k in ids])
    bio = dist.argmin(0)
    longe = dist.min(0) > 62
    d4 = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    img = np.zeros((H, W, 3))
    # mar em faixas, com pontilhado
    fundo = np.clip(-terra, 0, 1.2) / 1.2 + d4 * .10 + (n1 - .5) * .18
    faixas = [hexa(c) for c in ("#5fb0c8", "#3f86b8", "#2c64a0", "#214c86", "#183a6c")]
    img[:] = faixas[-1]
    for i, lim in enumerate((.09, .24, .42, .62)):
        img[(fundo < lim) & (fundo >= ((-9, .09, .24, .42)[i]))] = faixas[i]
    luz = n1 - np.roll(np.roll(n1, 2, 0), 2, 1)
    for i, k in enumerate(ids + ["planicie"]):
        m = solo & (longe if k == "planicie" else (bio == i) & ~longe)
        a, b = hexa(BIOMAS[k][0]), hexa(BIOMAS[k][1])
        img[m & (luz * 9 + d4 * .9 + (n3 - .5) * 1.6 <= 0)] = a
        img[m & (luz * 9 + d4 * .9 + (n3 - .5) * 1.6 > 0)] = b
    # praia e penhasco
    viz = solo & ~(np.roll(solo, 1, 0) & np.roll(solo, -1, 0) & np.roll(solo, 1, 1) & np.roll(solo, -1, 1))
    img[viz] = img[viz] * .45 + hexa("#e8d8a8") * .55
    img[~solo & np.roll(solo, 1, 0)] = hexa("#12304e")
    im = Image.fromarray(img.clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)

    def bioma(x, y):
        x, y = int(x), int(y)
        if not (3 < x < W - 4 and 3 < y < H - 4) or not solo[y, x]:
            return None
        return "planicie" if longe[y, x] else ids[bio[y, x]]

    def rio(pts, cor="#3f86b8", esp=2):
        p = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for t in range(1, 9):
                p.append((x0 + (x1 - x0) * t / 8 + rnd.uniform(-1.8, 1.8), y0 + (y1 - y0) * t / 8 + rnd.uniform(-1.8, 1.8)))
        d.line(p, fill=cor, width=esp)
    rio([(322, 98), (296, 112), (270, 122), (240, 140), (218, 156), (204, 166)])
    rio([(186, 74), (170, 96), (160, 122), (170, 150), (172, 166)])
    rio([(240, 40), (232, 66), (238, 100), (236, 130)], esp=1)
    rio([(352, 122), (330, 160), (306, 190), (288, 214), (262, 238)], esp=1)
    # estradas pontilhadas
    for a, b in (("cidade", "espinhal"), ("cidade", "ferro"), ("cidade", "prata"), ("cidade", "semnome"), ("ferro", "sal"), ("prata", "geleira"), ("sal", "nucleo")):
        (x0, y0), (x1, y1) = pos[a], pos[b]
        n = int(math.hypot(x1 - x0, y1 - y0) / 4)
        for t in range(3, n - 2):
            x, y = x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n + math.sin(t * .5) * 2.4
            if bioma(x, y):
                d.rectangle((x, y, x + 1, y), fill="#e8d8a8")

    # ícones de terreno
    def arvore(x, y):
        d.polygon([(x - 3, y), (x + 3, y), (x, y - 7)], fill="#123426")
        d.polygon([(x - 2, y - 2), (x, y - 2), (x, y - 7)], fill="#4a8a5a")

    def monte(x, y, c=("#5a4036", "#b08a68", "#e8d8c8"), t=8):
        d.polygon([(x - t, y), (x + t, y), (x, y - t - 2)], fill=c[0])
        d.polygon([(x - t, y), (x - 1, y), (x, y - t - 2)], fill=c[1])
        d.polygon([(x - 2, y - t + 1), (x + 1, y - t + 1), (x, y - t - 2)], fill=c[2])

    def cristal(x, y):
        d.polygon([(x - 2, y), (x + 2, y), (x + 1, y - 7), (x, y - 8)], fill="#a890c8")
        d.line((x - 1, y - 1, x, y - 7), fill="#ffffff")

    def cogumelo(x, y):
        d.line((x, y, x, y - 3), fill="#e0d8c4")
        d.rectangle((x - 2, y - 5, x + 2, y - 4), fill="#4a70d0")
        d.point((x, y - 6), fill="#8ab0ff")

    def cratera(x, y):
        d.ellipse((x - 6, y - 3, x + 6, y + 3), fill="#1a1014", outline="#7a4a3a")
        d.ellipse((x - 3, y - 1, x + 3, y + 1), fill="#ff8a2a")

    alvo = {"espinhal": (arvore, 5.2), "ferro": (monte, 11), "sal": (cristal, 12), "geleira": (lambda x, y: monte(x, y, ("#7a9ab4", "#d8ecf6", "#ffffff"), 6), 13),
            "prata": (lambda x, y: monte(x, y, ("#5c6a76", "#a8b4bc", "#e8eef0"), 5), 14), "nucleo": (cratera, 16), "planicie": (arvore, 17)}
    livres = [(pos[k][0], pos[k][1], 15) for k in regs if k not in ("espinhal", "ferro")] + [(pos["ferro"][0], pos["ferro"][1], 9), (pos["espinhal"][0], pos["espinhal"][1], 9)]
    postos = []
    for _ in range(9000):
        x, y = rnd.uniform(6, W - 6), rnd.uniform(10, H - 6)
        b = bioma(x, y)
        if b not in alvo:
            continue
        f, esp = alvo[b]
        if any(math.hypot(x - a, (y - c) * 1.4) < e for a, c, e in postos) or any(math.hypot(x - a, y - c) < r for a, c, r in livres):
            continue
        postos.append((x, y, esp))
    for x, y, _ in sorted(postos, key=lambda p: p[1]):
        alvo[bioma(x, y)][0](round(x), round(y))
    mx, my = pos["micelio"]
    for _ in range(26):
        x, y = mx + rnd.gauss(0, 12), my + rnd.gauss(0, 7)
        if bioma(x, y) and abs(y - my) > 2:
            cogumelo(round(x), round(y))

    # Nova Aurora: três torres e a chuva
    cx, cy = map(int, pos["cidade"])
    for i in range(-15, 16, 3):
        a = 5 + (i * 7) % 6
        d.rectangle((cx + i, cy - a, cx + i + 2, cy + 3), fill=("#24303c", "#2f3e4c")[i % 2])
        d.point((cx + i + 1, cy - a + 2), fill="#ffe08a")
        d.point((cx + i + 1, cy - 1), fill="#8ff0ff")
    for dx, c, a in ((-8, "#d2423e", 17), (0, "#e8eef2", 22), (8, "#2c74c9", 17)):
        d.rectangle((cx + dx - 1, cy - a, cx + dx + 1, cy + 2), fill=c)
        d.point((cx + dx, cy - a - 1), fill="#ffffff")
    for i in range(24):
        x, y = cx + rnd.randint(-20, 20), cy - rnd.randint(12, 34)
        d.line((x, y, x, y + 1), fill=rnd.choice(("#ff6bd0", "#5af0ff", "#b28dff")))
    # palafitas da Baixa-Maré
    bx, by = map(int, pos["canal"])
    for i in range(4):
        d.rectangle((bx - 8 + i * 5, by - 3 - i % 2, bx - 5 + i * 5, by), fill=("#a86a3a", "#c88a4a")[i % 2])
        d.line((bx - 7 + i * 5, by, bx - 7 + i * 5, by + 2), fill="#4a3020")
    # torres afundadas, fossa e âncoras
    sx, sy = map(int, pos["mar"])
    for dx, a in ((-7, 7), (-1, 11), (5, 6), (10, 9)):
        d.rectangle((sx + dx, sy - a, sx + dx + 2, sy), fill="#2f78b0")
        d.point((sx + dx + 1, sy - a + 2), fill="#d8ffff")
    fx, fy = map(int, pos["fossa"])
    for r, c in ((18, "#132c58"), (13, "#0d1f44"), (8, "#081430")):
        d.ellipse((fx - r, fy - r * .45, fx + r, fy + r * .45), fill=c)
    d.point((fx, fy), fill="#8ff0ff")
    d.point((fx + 1, fy), fill="#8ff0ff")
    ax, ay = map(int, pos["ancoras"])
    for x, y in ((ax, ay - 6), (ax - 22, ay + 5), (ax + 17, ay + 7)):
        d.line((x, y - 4, x, y + 3), fill="#f4eee0")
        d.line((x - 3, y + 1, x - 2, y + 3), fill="#f4eee0")
        d.line((x + 3, y + 1, x + 2, y + 3), fill="#f4eee0")
        d.line((x - 2, y + 3, x + 2, y + 3), fill="#f4eee0")
    # neblina dos Campos Sem Nome
    nx, ny = pos["semnome"]
    for _ in range(70):
        x, y = int(nx + rnd.gauss(0, 24)), int(ny + rnd.gauss(0, 8))
        if bioma(x, y):
            d.line((x, y, x + rnd.randint(3, 8), y), fill="#c8ccc4")
    return im, regs


def rotulo(d, x, y, txt, f, cor="#fff8e8", borda="#0e1a28", anc="mm", esp=4):
    d.text((x, y), txt, font=f, fill=cor, stroke_width=esp, stroke_fill=borda, anchor=anc)


def moldura(im, titulo, sub):
    d = ImageDraw.Draw(im)
    w, h = im.size
    for i, c in ((0, "#0e1a28"), (12, "#d9a441"), (18, "#0e1a28")):
        d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=c, width=12 if i == 0 else 6)
    rotulo(d, 60, 58, titulo, fonte("TitilliumWeb-Bold.ttf", 60), "#ffe6b0", anc="lt", esp=6)
    rotulo(d, 62, 128, sub, fonte("TitilliumWeb-Italic.ttf", 26), anc="lt")


def rosa(d, x, y, r):
    for i in range(8):
        a, k = i * math.pi / 4, (r if i % 2 == 0 else r * .5)
        p = [(x + math.sin(a) * k, y - math.cos(a) * k), (x + math.sin(a + .4) * r * .2, y - math.cos(a + .4) * r * .2), (x, y), (x + math.sin(a - .4) * r * .2, y - math.cos(a - .4) * r * .2)]
        d.polygon(p, fill="#f0b44c" if i % 2 == 0 else "#d5d9dd", outline="#0e1a28")
    rotulo(d, x, y - r - 18, "N", fonte("Dosis-Bold.ttf", 30))


DESLOCA = {"cidade": (84, -44, "lm"), "canal": (40, 6, "lm"), "espinhal": (0, 0, "mm"), "ferro": (0, 0, "mm"), "sal": (0, 0, "mm"), "geleira": (0, 4, "mm"),
           "mar": (0, 26, "mm"), "fossa": (0, 52, "mm"), "ancoras": (0, 74, "mm"), "micelio": (0, 0, "mm"), "semnome": (0, 0, "mm"), "prata": (0, 0, "mm"),
           "nucleo": (-20, 0, "mm")}

SECRETOS = [("A", 262, 176, "Clareira da Quebra", "onde a primeira mentira foi assinada"),
            ("B", 514, 282, "Casa de bombas velha", "empurra alguma coisa pra baixo"),
            ("C", 720, 120, "A montanha desligada", "máquina da guerra das cortes, dormindo"),
            ("D", 236, 420, "Válvula do fundo", "a luz que os mareanos seguem"),
            ("E", 646, 480, "Sede da Casa Nenhures", "um prédio que ninguém consegue nomear"),
            ("F", 866, 430, "A Primeira Cláusula", "no fim da descida; vence esta semana"),
            ("G", 800, 300, "A voz do sal", "um eco que ainda responde perguntas"),
            ("H", 560, 44, "Arquivo da Geada", "a cópia do contrato da Casa Vésper")]


def mapa_mundo():
    base, regs = mundo()
    g = base.resize((W * K, H * K), Image.NEAREST)
    d = ImageDraw.Draw(g)
    for k, (dx, dy, anc) in DESLOCA.items():
        x, y = regs[k]["mapa"][0] * 2 + dx, regs[k]["mapa"][1] * 2 + dy
        agua = k in ("mar", "fossa")
        t = 38 if k == "cidade" else 26 if k == "canal" else 30
        rotulo(d, x, y, regs[k]["nome"], fonte("TitilliumWeb-Italic.ttf" if agua else "TitilliumWeb-Bold.ttf", t), "#c8f0ff" if agua else "#fff8e8", anc=anc)
    moldura(g, "Arrebol", "O mundo sob contrato, ano 412 depois da Quebra")
    rosa(d, 1800, 150, 56)
    # escala: 1 célula = 2 km
    d.rectangle((1560, 1020, 1760, 1028), fill="#fff8e8", outline="#0e1a28")
    d.rectangle((1560, 1020, 1660, 1028), fill="#d9a441", outline="#0e1a28")
    rotulo(d, 1660, 1000, "100 km (4 dias a pé)", fonte("TitilliumWeb-Regular.ttf", 22))
    SAIDA.mkdir(exist_ok=True)
    g.save(SAIDA / "Mapa_de_Arrebol.png", optimize=True)
    f, f2 = fonte("Dosis-Bold.ttf", 30), fonte("TitilliumWeb-Regular.ttf", 20)
    for l, x, y, _, _ in SECRETOS:
        x, y = x * 2, y * 2
        d.rectangle((x - 19, y - 19, x + 19, y + 19), fill="#d2423e", outline="#0e1a28", width=4)
        d.text((x, y - 1), l, font=f, fill="#ffffff", anchor="mm")
    d.rectangle((44, 180, 420, 462), fill="#0e1a28", outline="#d2423e", width=4)
    d.text((62, 192), "SÓ PRO MESTRE", font=f, fill="#ff8a86")
    for i, (l, _, _, n, t) in enumerate(SECRETOS):
        d.text((62, 234 + i * 27), f"{l}  {n}", font=fonte("TitilliumWeb-Bold.ttf", 21), fill="#fff8e8")
    g.save(SAIDA / "Mapa_de_Arrebol_Mestre.png", optimize=True)


BAIRROS = [
    (1, "Distrito do Espinho", 118, 62, "#6a3844"), (2, "Praça do Sino", 226, 74, "#7c8894"), (3, "Distrito da Maré", 330, 92, "#3a5c86"),
    (4, "Casa Vésper", 250, 140, "#3a7a74"), (5, "Baixa-Maré", 96, 196, "#8a6440"), (6, "Mercado dos Nomes", 168, 132, "#8a7a3a"),
    (7, "Vila das Bombas", 338, 164, "#7a5a44"), (8, "Porto das Âncoras", 60, 132, "#4a5c6a"), (9, "As Oficinas", 410, 126, "#6a6a72"),
    (10, "Viela dos Postes", 196, 206, "#4a4a62"), (11, "Jardim Suspenso", 408, 52, "#5a7a4a")]


def mapa_cidade():
    n1, n2 = ruido(W, H, 60, 33), ruido(W, H, 26, 12)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    agua = np.zeros((H, W), bool)
    agua |= xx < 26 + (n1 - .5) * 50 + np.maximum(0, (yy - 150)) * .12
    canais = [[(20, 168), (90, 164), (150, 170), (214, 166), (290, 192), (380, 206), (480, 196)], [(214, 166), (206, 110), (178, 60), (170, -5)],
              [(290, 192), (296, 120), (282, 60), (290, -5)], [(130, 168), (140, 220), (128, 275)]]
    mask = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(mask)
    for i, c in enumerate(canais):
        dm.line(c, fill=255, width=9 if i == 0 else 5, joint="curve")
    agua |= np.array(mask) > 0
    cx = np.array([b[2] for b in BAIRROS], float)
    cy = np.array([b[3] for b in BAIRROS], float)
    dist = np.stack([np.hypot(xx - a + (n2 - .5) * 16, (yy - b) * 1.15 + (n1 - .5) * 16) for a, b in zip(cx, cy)])
    dono = dist.argmin(0)
    img = np.zeros((H, W, 3))
    d4 = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    img[:] = hexa("#1c2430")
    img[agua] = hexa("#1f4a72")
    img[agua & (n2 + d4 * .3 > .56)] = hexa("#2c6492")
    im = Image.fromarray(img.astype("uint8"))
    d = ImageDraw.Draw(im)
    rnd = random.Random(9)
    livre = ~agua
    # quarteirões: retângulos entre as ruas, com telhado, sombra e janelas acesas
    y = 6
    while y < H - 8:
        alt = rnd.choice((7, 8, 10))
        x = 4 + (y * 3) % 7
        while x < W - 8:
            larg = rnd.choice((8, 10, 12, 14))
            if livre[max(0, y - 1):y + alt + 1, max(0, x - 1):x + larg + 1].all():
                b = BAIRROS[dono[y + alt // 2, min(W - 1, x + larg // 2)]]
                c = hexa(b[4]) * rnd.uniform(.72, 1.12)
                cor = tuple(int(v) for v in c.clip(0, 255))
                d.rectangle((x, y, x + larg - 1, y + alt - 1), fill=cor)
                d.line((x, y + alt - 1, x + larg - 1, y + alt - 1), fill=tuple(int(v * .5) for v in cor))
                d.line((x, y, x + larg - 1, y), fill=tuple(min(255, int(v * 1.35)) for v in cor))
                if b[0] in (5, 7) and rnd.random() < .5:
                    d.line((x + larg // 2, y + 1, x + larg // 2, y + alt - 2), fill=tuple(int(v * .7) for v in cor))
                if b[0] == 11:
                    for _ in range(4):
                        d.point((x + rnd.randrange(larg), y + rnd.randrange(alt - 1)), fill="#8ac06a")
                for _ in range(rnd.randint(0, 3)):
                    d.point((x + 1 + rnd.randrange(larg - 2), y + 1 + rnd.randrange(alt - 2)), fill=rnd.choice(("#ffe08a", "#8ff0ff", "#ff6bd0", "#ffe08a")))
            x += larg + 2
        y += alt + 2
    # pontes
    for x, yb in ((110, 160), (182, 162), (250, 174), (330, 192), (420, 197)):
        d.rectangle((x, yb, x + 3, yb + 14), fill="#a89878")
    for x, yp in ((200, 108), (178, 70), (290, 104), (281, 66)):
        d.rectangle((x - 3, yp, x + 10, yp + 2), fill="#a89878")

    def torre(x, y, a, c, l):
        d.rectangle((x - 7, y - 3, x + 7, y + 5), fill="#101820")
        d.rectangle((x - 5, y - a, x + 5, y + 3), fill=c)
        d.rectangle((x - 5, y - a, x - 3, y + 3), fill=l)
        for j in range(y - a + 3, y, 4):
            d.line((x - 1, j, x + 3, j), fill="#fff4c0")
        d.line((x, y - a - 7, x, y - a), fill="#ffffff")
    torre(118, 62, 30, "#a8323a", "#e06a68")
    torre(226, 74, 40, "#a8b2ba", "#eef4f6")
    torre(330, 92, 30, "#2c64b0", "#6aa8ea")
    # Casa Vésper: tanques
    for x, y, r in ((238, 138, 8), (258, 134, 10), (252, 150, 6)):
        d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill="#2a5a5a", outline="#0e2424")
        d.ellipse((x - r * .6, y - r * .4, x + r * .6, y + r * .4), fill="#5ac8c0")
    # porto
    for i in range(5):
        d.rectangle((28, 108 + i * 10, 46, 110 + i * 10), fill="#8a6a44")
    for _ in range(420):
        x, y = rnd.randrange(W), rnd.randrange(H - 2)
        d.point((x, y), fill=rnd.choice(("#ff6bd0", "#5af0ff", "#b28dff")))
    g = im.resize((W * K, H * K), Image.NEAREST)
    d = ImageDraw.Draw(g)
    fn, ft = fonte("Dosis-Bold.ttf", 28), fonte("TitilliumWeb-Bold.ttf", 28)
    for n, nome, x, y, _ in BAIRROS:
        X, Y = x * K, y * K + 44
        w = d.textlength(nome, font=ft)
        d.rectangle((X - w / 2 - 34, Y - 20, X - w / 2 + 4, Y + 20), fill="#f0b44c", outline="#0e1a28", width=4)
        d.text((X - w / 2 - 15, Y), str(n), font=fn, fill="#0e1a28", anchor="mm")
        rotulo(d, X - w / 2 + 14, Y, nome, ft, anc="lm")
    rotulo(d, 640, 700, "Canal dos Trocados", fonte("TitilliumWeb-Italic.ttf", 24), "#c8f0ff")
    moldura(g, "Nova Aurora", "Onze bairros, três torres e um canal que ninguém regularizou")
    g.save(SAIDA / "Mapa_de_Nova_Aurora.png", optimize=True)


if __name__ == "__main__":
    mapa_mundo()
    mapa_cidade()
    print("mapas em", SAIDA)
