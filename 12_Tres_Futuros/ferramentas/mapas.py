"""
Desenha os seis mapas dos três jogos. Uso: python3 mapas.py

O terreno NÃO é novo: é o de 09_Universo_Expandido/ferramentas/gerar_mapas.py, com o
mesmo litoral, os mesmos rios e as mesmas serras. Cada futuro tinge as regiões que
tomou (campo "regioes" de cada reino) e desenha por cima o que aconteceu com elas:
raiz, muro de sal, cratera. Assim quem jogou Pacto & Brecha reconhece o lugar.

  <jogo>/Mapa_do_Mundo.png     as oito terras
  <jogo>/Mapa_das_Cortes.png   os reinos do jogo
"""
import json
import math
import random
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ.parent / "09_Universo_Expandido/ferramentas"))
import gerar_mapas as base
from gerar_mapas import hexa, fonte, rotulo, moldura, rosa, W, H, K

JOGOS = ("roxo_como_o_vinho", "cemiterio_das_fadas", "inferno_abissal")
# de quanto em quanto espaço cada ícone aparece
PASSO = dict(parreira=9, monte=11, gelo=12, savana=14, torre=13, duna=13, colmeia=15, taca=9, tumulo=12, vela=13, cruz=10, muro=12, barco=99, seca=8, cova=17, espinho=12, ruina=13, vulcao=14, pena=13, raiz=9, lava=12, flutua=9)


def icone(d, t, x, y, r):
    P, L, E = d.polygon, d.line, d.ellipse
    R = d.rectangle
    if t == "parreira":
        L((x, y, x, y - 5), fill="#4a2f3a"); P([(x - 4, y - 4), (x + 4, y - 4), (x + 2, y - 8), (x - 2, y - 8)], fill="#5a8a4a"); R((x - 3, y - 3, x - 2, y - 1), fill="#c060c8"); R((x + 2, y - 3, x + 3, y - 2), fill="#c060c8")
    elif t in ("monte", "gelo"):
        a, b, c = ("#4a342e", "#a07a60", "#d8c4b4") if t == "monte" else ("#8a946a", "#d4dab4", "#ffffff")
        P([(x - 7, y), (x + 7, y), (x, y - 9)], fill=a); P([(x - 7, y), (x - 1, y), (x, y - 9)], fill=b); P([(x - 2, y - 6), (x + 1, y - 6), (x, y - 9)], fill=c)
    elif t == "savana":
        L((x, y, x, y - 4), fill="#5a3a20"); L((x - 4, y - 5, x + 4, y - 5), fill="#5a7a34", width=2)
    elif t == "torre":
        a = r.randint(6, 14); R((x - 2, y - a, x + 2, y), fill="#28303e"); [d.point((x + r.choice((-1, 1)), y - k), fill=r.choice(("#8ff0ff", "#ffe08a"))) for k in range(2, a, 3)]
    elif t == "duna":
        P([(x - 7, y), (x + 7, y), (x, y - 7)], fill="#8a6a34"); P([(x - 7, y), (x, y), (x, y - 7)], fill="#f0dca0")
    elif t == "colmeia":
        for k, w in ((0, 5), (3, 6), (6, 5), (9, 3)):
            R((x - w, y - k - 2, x + w, y - k), fill=("#c88a1a", "#f0c050")[(k // 3) % 2])
        R((x - 1, y - 2, x + 1, y), fill="#3a2008")
    elif t == "taca":
        L((x, y, x, y - 4), fill="#ffffff"); L((x - 2, y, x + 2, y), fill="#ffffff"); P([(x - 3, y - 8), (x + 3, y - 8), (x + 1, y - 4), (x - 1, y - 4)], fill="#e8f8ff"); L((x - 2, y - 6, x + 2, y - 6), fill="#a03070")
    elif t == "tumulo":
        R((x - 3, y - 5, x + 2, y), fill="#8a9088"); R((x - 2, y - 7, x + 1, y - 5), fill="#a4aaa0"); L((x - 1, y - 4, x, y - 4), fill="#4a5048"); L((x - 4, y, x + 3, y), fill="#2a302a")
    elif t == "vela":
        R((x - 1, y - 5, x + 1, y), fill="#f0e8d0"); d.point((x, y - 7), fill="#ffc04a"); d.point((x, y - 6), fill="#ff8a2a")
    elif t == "cruz":
        L((x, y, x, y - 7), fill="#f4ecd4"); L((x - 2, y - 5, x + 2, y - 5), fill="#f4ecd4"); d.point((x + 1, y), fill="#f4a0d4"); d.point((x - 1, y), fill="#f0d060")
    elif t == "muro":
        R((x - 5, y - 6, x + 5, y), fill="#f4f2ea"); L((x - 5, y - 3, x + 5, y - 3), fill="#a8a498"); [R((x + k, y - 8, x + k + 1, y - 7), fill="#f4f2ea") for k in (-5, -1, 3)]
    elif t == "seca":
        L((x, y, x, y - 8), fill="#141a18"); L((x, y - 4, x - 3, y - 7), fill="#141a18"); L((x, y - 5, x + 3, y - 9), fill="#141a18")
    elif t == "cova":
        E((x - 6, y - 3, x + 6, y + 2), fill="#1c1410", outline="#a08468"); P([(x + 5, y), (x + 11, y), (x + 8, y - 4)], fill="#8a705a")
    elif t == "espinho":
        P([(x - 3, y), (x + 3, y), (x + 1, y - 13)], fill="#1c1018"); L((x - 1, y - 2, x + 1, y - 12), fill="#b04048")
    elif t == "ruina":
        R((x - 4, y - 5, x - 2, y), fill="#3c3634"); R((x + 1, y - 8, x + 3, y), fill="#3c3634"); L((x - 4, y, x + 4, y), fill="#a89c94")
    elif t == "vulcao":
        P([(x - 8, y), (x + 8, y), (x + 2, y - 9), (x - 2, y - 9)], fill="#4a2420"); P([(x - 2, y - 9), (x + 2, y - 9), (x + 3, y - 3), (x, y - 5), (x - 2, y - 2)], fill="#ff8a2a")
    elif t == "pena":
        P([(x - 1, y), (x - 4, y - 6), (x + 1, y - 11), (x + 2, y - 4)], fill="#fbe0e6"); L((x - 1, y, x, y - 9), fill="#c85a7a")
    elif t == "raiz":
        L((x, y, x, y - 9), fill="#2a1e14", width=2); [L((x, y - 5, x + a, y - 5 - b), fill="#2a1e14") for a, b in ((-4, 6), (4, 7), (-2, 8))]
    elif t == "lava":
        E((x - 6, y - 3, x + 6, y + 2), fill="#ffb03a", outline="#7a2a18"); E((x - 3, y - 2, x + 2, y), fill="#fff0b0")
    elif t == "flutua":
        L((x, y, x, y - 3), fill="#3a2a1a"); P([(x - 3, y - 3), (x + 3, y - 3), (x, y - 9)], fill="#2f6a3c")


def tinge(img, m, lo, hi, k=.82):
    """Troca a paleta e guarda o desenho: a luz de cada pixel escolhe entre a cor escura e a clara."""
    l = (img @ np.array([.3, .59, .11]) / 255)[..., None]
    l = np.clip((l - .12) / .72, 0, 1)
    novo = hexa(lo) * (1 - l) + hexa(hi) * l
    img[m] = (img * (1 - k) + novo * k)[m]


def tinge_mar(img, m, cores):
    """O mar da base tem cinco faixas; cada uma vira a faixa correspondente."""
    fx = np.stack([np.abs(img - hexa(c)).sum(-1) for c in ("#5fb0c8", "#3f86b8", "#2c64a0", "#214c86", "#183a6c")])
    perto, qual = fx.min(0), fx.argmin(0)
    alvo = np.stack([hexa(c) for c in cores])[qual]
    img[m & (perto < 40)] = alvo[m & (perto < 40)]
    tinge(img, m & (perto >= 40), cores[-1], cores[0], .7)


def raiz(d, a, b, rnd, esp=5, folha=True):
    """Ponte de raiz sobre o mar, com três fios trançados."""
    n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 2)
    curva = rnd.uniform(-14, 14)
    eixo = [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n + math.sin(t / n * math.pi) * curva) for t in range(n + 1)]
    d.line(eixo, fill="#1e1420", width=esp + 3)
    for f, c in ((0, "#6a4a58"), (2.1, "#8a6a70"), (4.2, "#543848")):
        d.line([(x, y + math.sin(i * .35 + f) * esp * .45) for i, (x, y) in enumerate(eixo)], fill=c, width=max(1, esp // 2))
    if folha:
        for i in range(3, n, 5):
            x, y = eixo[i]
            s = rnd.choice((-1, 1)) * (esp * .5 + 1)
            d.rectangle((x - 1, y + s - 1, x + 1, y + s), fill=rnd.choice(("#6aa04a", "#4a7a3a", "#c060c8")))


def espinha(d, a, b, rnd, esp=5):
    """Ponte de vértebras entre continentes, com lava correndo no meio. A versão de Icarus da ponte de vinha."""
    n = int(math.hypot(b[0] - a[0], b[1] - a[1]))
    dx, dy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    curva = rnd.uniform(-12, 12)
    eixo = [(a[0] + dx * t, a[1] + dy * t + math.sin(t / n * math.pi) * curva) for t in range(n + 1)]
    d.line(eixo, fill="#16060a", width=esp + 4)
    for i in range(2, n, 4):                                   # costelas pra fora, vértebra no meio
        x, y = eixo[i]
        for s in (-1, 1):
            d.line((x, y, x - dy * s * (esp * .9 + 2) - dx * 2, y + dx * s * (esp * .9 + 2) - dy * 2), fill="#a89478")
            d.point((x - dy * s * (esp * .9 + 3) - dx * 3, y + dx * s * (esp * .9 + 3) - dy * 3), fill="#f0e4c8")
        r = esp / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill="#e0d0b0", outline="#6a5444")
    d.line(eixo, fill="#c83a1e", width=2)
    d.line(eixo[::1], fill="#ffb84a", width=1)
    for x, y in (eixo[0], eixo[-1]):                           # um portão de costela em cada ponta
        d.arc((x - 6, y - 8, x + 6, y + 6), 180, 360, fill="#f0e4c8", width=2)
        d.rectangle((x - 1, y - 3, x + 1, y + 1), fill="#ff8a2a")


def marco(d, t, x, y):
    """O que cada regente pôs no meio da terra dele."""
    if t == "urrana":                                          # a lua que não sai do lugar
        d.ellipse((x - 9, y - 22, x + 9, y - 4), fill="#c02a2a", outline="#3a0c14"), d.ellipse((x - 5, y - 19, x, y - 14), fill="#e86a5a")
        for s in (-1, 1):
            d.line((x + s * 7, y - 7, x + s * 11, y + 3), fill="#e8d8c0"), d.polygon([(x + s * 11 - 3, y + 4), (x + s * 11 + 3, y + 4), (x + s * 11, y - 3)], fill="#2a1420")
    elif t == "vertice":                                       # a torre com rosto
        d.polygon([(x - 6, y + 4), (x + 6, y + 4), (x + 4, y - 24), (x - 4, y - 24)], fill="#14101c"), d.rectangle((x - 5, y - 31, x + 5, y - 23), fill="#e8e4ec"), d.rectangle((x - 3, y - 29, x + 3, y - 25), fill="#14101c")
        d.line((x - 2, y - 26, x + 2, y - 26), fill="#ff3a4a")
        for k in range(6):
            d.point([(x - 2, y - 20 + k * 4), (x + 1, y - 18 + k * 4)], fill=("#ffd070", "#ff5a4a")[k % 2])
    elif t == "areal":                                         # pirâmides de ponta-cabeça
        for dx, r in ((-13, 7), (13, 7), (0, 11)):
            d.polygon([(x + dx - r, y - r), (x + dx + r, y - r), (x + dx, y + r * .7)], fill="#8a4a1a"), d.polygon([(x + dx - r, y - r), (x + dx, y - r), (x + dx, y + r * .7)], fill="#ffd070")
        d.line((x, y + 8, x, y + 13), fill="#fff0a0")
    elif t == "tralhares":                                     # coroa de sucata com guindaste
        d.polygon([(x - 8, y + 3), (x - 9, y - 8), (x - 4, y - 3), (x, y - 11), (x + 4, y - 3), (x + 9, y - 8), (x + 8, y + 3)], fill="#c8a040", outline="#3a2010"), d.line((x + 10, y + 3, x + 10, y - 13, x + 18, y - 13, x + 18, y - 7), fill="#a8a0a4")
    elif t == "varandas":                                      # ilhas penduradas
        for dx, h in ((-14, 10), (0, 15), (13, 9)):
            for k in range(0, h, 2):
                d.point((x + dx, y - 12 + k), fill="#e8e0f0")
            d.polygon([(x + dx - 6, y - 12 + h), (x + dx + 6, y - 12 + h), (x + dx, y - 6 + h)], fill="#5a5a9a"), d.line((x + dx - 5, y - 12 + h, x + dx + 5, y - 12 + h), fill="#c84a6a")
    else:                                                      # tentáculos na água
        for dx, a, s in ((-14, 10, 1), (-5, 15, -1), (5, 13, 1), (14, 9, -1)):
            pts = [(x + dx + math.sin(k * .5) * 2.5 * s, y - k) for k in range(a)]
            d.line(pts, fill="#a83a4a", width=3), d.point(pts[::3], fill="#f8d0b0")
        for r in (18, 23):
            d.arc((x - r, y - r * .3, x + r, y + r * .35), 0, 360, fill="#ffb03a")


def rachadura(d, x, y, a, passos, rnd, dentro):
    pts = []
    for _ in range(passos):
        pts.append((x, y))
        a += rnd.uniform(-.42, .42)
        x += math.cos(a) * 6
        y += math.sin(a) * 4
    pts = [p for p in pts if 2 < p[0] < W - 3 and 2 < p[1] < H - 3 and dentro[int(p[1]), int(p[0])]]
    if len(pts) > 1:
        d.line(pts, fill="#4a0c14", width=3)
        d.line(pts, fill="#ffa03a", width=1)


def boca(d, x, y, r):
    for k, c in ((1.3, "#ff9a3a"), (1.12, "#c83a1e"), (.92, "#5a1418"), (.66, "#22080e"), (.34, "#080204")):
        d.ellipse((x - r * k, y - r * .55 * k, x + r * k, y + r * .55 * k), fill=c)


def dados(jogo):
    return json.loads((RAIZ / jogo / "dados.json").read_text(encoding="utf-8"))


def cortes(jogo):
    D = dados(jogo)
    m, reinos = D["mapa"], [r for r in D["reinos"] if "xy" in r]
    im, regs = base.mundo()
    solo, reg = base.mundo.solo, base.mundo.regiao.astype("<U10").copy()
    yy, xx = np.mgrid[0:H, 0:W]
    reg[((xx - 283) / 40) ** 2 + ((yy - 192) / 20) ** 2 < 1] = "micelio"
    reg[solo & (yy > 212) & (xx < 206)] = "ancoras"
    img = np.array(im, float)
    tinge_mar(img, ~solo, m["mar"])
    de = np.full((H, W), -1)
    for i, r in enumerate(reinos):
        dele = solo & np.isin(reg, r["regioes"])
        de[dele] = i
        lo, hi = hexa(r["cor"][0]) * .55, hexa(r["cor"][1]) * .75 + 255 * .25
        tinge(img, dele, "#%02x%02x%02x" % tuple(int(v) for v in lo), "#%02x%02x%02x" % tuple(int(v) for v in hi))
    if jogo == JOGOS[1]:                                       # o Domínio cresceu: o que não é ele virou ilha dentro dele
        n = base.ruido(W, H, 24, 77)
        ide = [r["id"] for r in reinos]
        dom = ide.index("dominio")
        for i, r in enumerate(reinos):
            if "resta" in r:
                x, y, raio = r["resta"]
                perde = (de == i) & (np.hypot(xx - x, (yy - y) * 1.35) > raio * (.72 + n * .56))
                de[perde] = dom
                lo, hi = hexa(reinos[dom]["cor"][0]) * .5, hexa(reinos[dom]["cor"][1]) * .8
                tinge(img, perde, "#%02x%02x%02x" % tuple(int(v) for v in lo), "#%02x%02x%02x" % tuple(int(v) for v in hi))
    front = solo & np.roll(solo, 1, 0) & np.roll(solo, 1, 1) & ((de != np.roll(de, 1, 0)) | (de != np.roll(de, 1, 1)))
    img[front] *= .4
    im = Image.fromarray(img.clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    rnd = random.Random(len(jogo))
    cid = tuple(int(v / 2) for v in regs["cidade"]["mapa"])
    if jogo == JOGOS[0]:                                       # a videira nasce no palácio e sai pelas praias
        for alvo, e in (((60, 92), 4), ((150, 40), 3), ((262, 4), 3), ((452, 96), 4), ((420, 210), 3), ((170, 200), 4), ((300, 262), 3), ((8, 130), 3)):
            raiz(d, cid, alvo, rnd, e)
    # ícones do que é novo
    livres = [(r["xy"][0], r["xy"][1], 10 + max(len(r["nome"]), len(r["antes"]) * .62) * 1.9) for r in reinos]
    postos = []
    for _ in range(9000):
        x, y = rnd.uniform(8, W - 8), rnd.uniform(16, H - 6)
        i = de[int(y), int(x)]
        if i < 0 or "icone" not in reinos[i] or de[max(0, int(y) - 6), int(x)] != i or math.hypot(x - cid[0], (y - cid[1]) * 1.3) < 27:
            continue
        t = reinos[i]["icone"]
        e = PASSO[t] * (1.7 if i == 0 and t == "parreira" else 1.25)
        if any(abs(x - a) < l and -4 < y - b < 17 for a, b, l in livres) or any(math.hypot(x - a, (y - b) * 1.3) < max(e, f) for a, b, f, _ in postos):
            continue
        postos.append((x, y, e, t))
    for x, y, _, t in sorted(postos, key=lambda p: p[1]):
        icone(d, t, round(x), round(y), rnd)
    cx, cy = cid
    if jogo == JOGOS[0]:                                       # um palácio só, em andaime, agarrado pela videira
        d.rectangle((cx - 17, cy - 12, cx + 17, cy + 4), fill="#e8dcec")
        for dx, a, c in ((-17, 21, "#b08ac0"), (-5, 30, "#d8c0e0"), (9, 21, "#b08ac0")):
            d.rectangle((cx + dx, cy - a, cx + dx + 8, cy + 4), fill=c); d.polygon([(cx + dx - 2, cy - a), (cx + dx + 10, cy - a), (cx + dx + 4, cy - a - 8)], fill="#6a2a72")
        for dx in range(-20, 22, 6):
            d.line((cx + dx, cy - 18, cx + dx, cy + 4), fill="#a8803a")
        for dy in (-14, -6):
            d.line((cx - 20, cy + dy, cx + 20, cy + dy), fill="#a8803a")
        for k in range(26):
            d.rectangle((cx - 16 + k * 1.3, cy - 2 + math.sin(k * .7) * 5, cx - 14 + k * 1.3, cy + math.sin(k * .7) * 5), fill=("#4a8a4a", "#6aa04a", "#a03aa8")[k % 3])
        d.rectangle((cx - 2, cy - 3, cx + 2, cy + 4), fill="#3a1c40")
    elif jogo == JOGOS[1]:                                     # as três torres ainda estão lá; a mesa também
        i = [r["id"] for r in reinos].index("dominio")
        dentro = solo & (de == i)
        lim = dentro & ~(np.roll(dentro, 2, 0) & np.roll(dentro, -2, 0) & np.roll(dentro, 2, 1) & np.roll(dentro, -2, 1))
        for y, x in zip(*np.nonzero(lim)):
            im.putpixel((int(x), int(y)), (246, 242, 232) if (x + y) % 6 else (120, 124, 116))
        d.rectangle((cx - 20, cy - 8, cx + 20, cy + 6), fill="#2a302c")
        for dx, a, inc in ((-9, 19, -3), (0, 12, 2), (9, 21, 4)):
            d.polygon([(cx + dx - 2, cy + 2), (cx + dx + 2, cy + 2), (cx + dx + 2 + inc, cy - a), (cx + dx - 2 + inc, cy - a + 4)], fill="#5a665c"); d.point((cx + dx, cy - 5), fill="#ffd84a")
        d.rectangle((cx - 18, cy + 3, cx + 18, cy + 7), fill="#e8e0d0"); d.line((cx - 18, cy + 8, cx + 18, cy + 8), fill="#6a4a34")
        for dx in range(-16, 17, 4):
            d.point((cx + dx, cy + 5), fill="#8a2030"); d.point((cx + dx, cy + 1), fill="#8aa08e"); d.point((cx + dx, cy + 10), fill="#8aa08e")
    else:
        for alvo in ((72, 98), (268, 4), (452, 92), (430, 206), (166, 204), (300, 262)):      # as Espinhas saem pelas mesmas praias
            espinha(d, (cx + (alvo[0] - cx) * .16, cy + (alvo[1] - cy) * .16), alvo, rnd, 5)
        for k in range(11):
            a = k * math.tau / 11 + .2
            rachadura(d, cx + math.cos(a) * 26, cy + math.sin(a) * 15, a, rnd.randint(12, 34), rnd, solo)
        boca(d, cx, cy, 25)
        for k in range(16):                                    # a cidade de osso em volta
            a = k * math.tau / 16
            x, y, h = cx + math.cos(a) * 34, cy + math.sin(a) * 19 + 2, 7 + (k * 5) % 7
            d.polygon([(x - 2, y), (x + 2, y), (x + 1, y - h)], fill=("#1c1018", "#e0d0bc")[k % 3 == 0])
        for _ in range(60):                                    # o mar de vidro, a oeste, ainda mole
            x, y = rnd.gauss(76, 34), rnd.gauss(196, 22)
            if 6 < x < W - 6 and 10 < y < H - 6 and not solo[int(y), int(x)]:
                d.line((x - 4, y, x + 4, y), fill=rnd.choice(("#ffd070", "#ffb03a", "#ff8a2a")))
        for x, y, r in ((66, 50, 15), (92, 40, 8), (42, 72, 7), (98, 66, 6)):      # as últimas ilhas
            d.ellipse((x - r, y + 14, x + r, y + 14 + r * .5), fill="#200a10")
            d.polygon([(x - r, y), (x + r, y), (x + r * .3, y + r * .8), (x - r * .4, y + r)], fill="#7a6a62"); d.ellipse((x - r, y - r * .35, x + r, y + r * .35), fill="#6ab05a")
            icone(d, "flutua", x, y, rnd)
    g = im.resize((W * K, H * K), Image.NEAREST)
    d = ImageDraw.Draw(g)
    for r in reinos:
        x, y = r["xy"][0] * K, r["xy"][1] * K
        rotulo(d, x, y, r["nome"], fonte("TitilliumWeb-Bold.ttf", 34), "#fff8e8", "#120c18")
        rotulo(d, x, y + 31, "antes: " + r["antes"], fonte("TitilliumWeb-Italic.ttf", 20), "#ffe6b0", "#120c18", esp=3)
    rotulo(d, cx * K, cy * K + (78 if jogo == JOGOS[2] else 48), reinos[0]["capital"].split(",")[0], fonte("TitilliumWeb-SemiBold.ttf", 25), "#ffffff", "#120c18")
    moldura(g, m["nome"], m["sub"])
    rosa(d, 1800, 150, 48)
    g.save(RAIZ / jogo / "Mapa_das_Cortes.png", optimize=True)


def mundo(jogo):
    D = dados(jogo)
    w = D["mundo"]
    im, dono, solo = base.mapa_global(so_terreno=True)
    grupo = {}
    for r in json.loads((base.RAIZ / "dados/regioes.json").read_text(encoding="utf-8")):
        if "terra" in r:
            grupo[r["id"]] = r["terra"]
    terra = np.vectorize(lambda k: grupo.get(k, k))(dono)
    img = np.array(im, float)
    tinge_mar(img, ~solo, D["mapa"]["mar"])
    for k, (lo, hi) in w["terras"].items():
        tinge(img, solo & (terra == k), lo, hi, .72)
    im = Image.fromarray(img.clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    if jogo == JOGOS[0]:
        for a, b, e in (((140, 108), (124, 152), 4), ((166, 104), (268, 150), 5), ((172, 88), (322, 74), 5), ((168, 110), (240, 204), 3), ((132, 88), (92, 66), 3)):
            raiz(d, a, b, rnd, e)
    elif jogo == JOGOS[1]:
        n = base.ruido(W, H, 14, 41)
        yy, xx = np.mgrid[0:H, 0:W]
        a = np.array(im, float)
        morto = np.zeros((H, W), bool)
        for x, y, r in w["praias"]:                            # eles andaram pelo fundo do mar
            morto |= solo & (np.hypot(xx - x, (yy - y) * 1.3) < r * (.7 + n * .6))
        tinge(a, morto, "#10160f", "#5c6e52", .92)
        borda = morto & ~(np.roll(morto, 1, 0) & np.roll(morto, -1, 0) & np.roll(morto, 1, 1) & np.roll(morto, -1, 1))
        a[borda] = hexa("#f4f0e4")
        im = Image.fromarray(a.clip(0, 255).astype("uint8"))
        d = ImageDraw.Draw(im)
        for x, y, r in w["praias"]:
            ang = math.atan2(96 - y, 150 - x)
            n_ = int(math.hypot(150 - x, 96 - y))
            for t in range(int(r * .8), n_ - 22, 5):           # pegadas no fundo
                px, py = x + math.cos(ang) * t, y + math.sin(ang) * t + (t // 5 % 2) * 2
                if not solo[int(py), int(px)]:
                    d.rectangle((px, py, px + 1, py), fill="#a8c8a0")
            for k in range(r // 5):
                px, py = x + rnd.uniform(-r, r) * .6, y + rnd.uniform(-r, r) * .45
                if morto[int(min(H - 1, max(0, py))), int(px)]:
                    icone(d, "tumulo", round(px), round(py), rnd)
        for k in range(150):                                   # o cerco
            a = k * math.tau / 150
            x, y = 150 + math.cos(a) * 34, 96 + math.sin(a) * 24
            if k % 3:
                d.rectangle((x, y, x + 1, y), fill="#f4f0e4")
        for k in range(9):
            a = k * math.tau / 9 + .2
            x, y = 150 + math.cos(a) * 44, 95 + math.sin(a) * 31
            d.polygon([(x - 4, y), (x + 4, y), (x + 2, y + 3), (x - 2, y + 3)], fill="#2a2420"); d.polygon([(x, y - 7), (x, y - 1), (x + 4, y - 1)], fill="#f4f0e4")
    else:
        for k in range(8):
            a = k * math.tau / 8 + .1
            rachadura(d, 150 + math.cos(a) * 9, 95 + math.sin(a) * 6, a, rnd.randint(4, 9), rnd, solo)
        for x, y in ((130, 190), (95, 215), (300, 160), (335, 170), (385, 70), (370, 90)):
            rachadura(d, x, y, rnd.uniform(0, 6), 12, rnd, solo)
        for a, b, e in (((140, 107), (124, 154), 5), ((166, 103), (268, 148), 5), ((172, 88), (322, 74), 5), ((166, 110), (240, 202), 4), ((134, 86), (76, 56), 4), ((364, 100), (330, 130), 4), ((284, 206), (396, 188), 4)):
            espinha(d, a, b, rnd, e)
        boca(d, 150, 95, 9)
        for t, x, y in (("urrana", 128, 206), ("vertice", 414, 96), ("areal", 318, 148), ("tralhares", 254, 214), ("varandas", 44, 50), ("mar", 420, 192)):
            marco(d, t, x, y)
        for x, y in ((146, 122), (152, 190), (398, 104), (268, 226), (352, 166), (118, 226)):      # as bocas da Fundura, agora acesas
            boca(d, x, y, 5)
    g = im.resize((W * K, H * K), Image.NEAREST)
    d = ImageDraw.Draw(g)
    for n, x, y, s in w["nomes"]:
        rotulo(d, x, y, n, fonte("TitilliumWeb-Bold.ttf", 38), "#ffe6b0", "#120c18", esp=5)
        rotulo(d, x, y + 33, s, fonte("TitilliumWeb-Italic.ttf", 21), "#fff8e8", "#120c18", esp=3)
    moldura(g, w["nome"], w["sub"], 400)
    rosa(d, 1690, 524, 44)
    g.save(RAIZ / jogo / "Mapa_do_Mundo.png", optimize=True)


if __name__ == "__main__":
    for j in JOGOS:
        cortes(j)
        mundo(j)
        print("mapas de", j)
