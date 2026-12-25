"""
gente.py — os seis personagens do cânone e os onze povos, de lado (olhando pra direita).

Folha de 6 quadros de 24x34: parado, 4 de andar, pulo.
As cores dos seis personagens foram tiradas dos sprites originais da equipe em
06_Historia_Noite_do_Pacto/Sprites; o desenho é novo (a versão original é de frente
e tem um quadro só, então não servia pra animar).
"""
from pixel import Sprite, tira, tom

W, H = 24, 34
ANDAR = {0: (0, 0, 0), 1: (3, -2, 0), 2: (1, 0, 1), 3: (-3, 2, 0), 4: (-1, 0, 1), 5: (2, -3, 0)}


def corpo(p, q):
    """p = dicionário de aparência; q = quadro (0 a 5)."""
    s = Sprite(W, H)
    pe_a, pe_b, sobe = ANDAR[q]
    dy = -sobe
    larg = p.get("larg", 0)              # povos mais largos
    baixo = p.get("baixo", 0)            # povos mais baixos
    y = 14 + dy + baixo                  # topo do tronco
    pele, roupa, calca = p["pele"], p["roupa"], p.get("calca", "#2a2b38")
    x0, x1 = 8 - larg, 15 + larg

    # asas atrás do corpo; batem no pulo
    if p.get("asas"):
        k = 3 if q == 5 else (1 if q in (1, 3) else 0)
        s.pol([(9, y + 2), (1, y - 5 - k), (0, y + 1), (4, y + 5)], p["asas"])
        s.pol([(9, y + 4), (2, y + 5), (3, y + 10 - k), (8, y + 8)], tom(p["asas"], -.2))
        s.px(p.get("asas2", "#8a4fd0"), (3, y - 2), (4, y), (4, y + 7))
    if p.get("capa"):
        s.pol([(x0, y + 1), (x0 - 3 - (1 if q in (1, 5) else 0), y + 14), (x1 - 2, y + 14), (x1 - 2, y)], p["capa"])

    # pernas
    base = 32
    if p.get("fantasma"):
        s.pol([(x0, y + 8), (x1, y + 8), (x1 - 2, base - 1), (12, base - 4), (x0 + 1, base)], roupa)
    else:
        for desl, cor in ((pe_b - larg, tom(calca, -.25)), (pe_a + larg, calca)):
            cx = 11 + desl
            topo = y + 8
            pe = base - (1 if desl in (pe_a, pe_b) and abs(desl) == 2 or (q == 5 and desl < 0) else 0)
            s.pol([(cx - 1 if larg else 10, topo), (cx + 3 if larg else 14, topo), (cx + 2, pe), (cx - 1, pe)], cor)
            s.ret(cx - 1, pe - 1, cx + 3, pe, p.get("bota", "#1a1b24"))

    # tronco ou manto
    if p.get("manto"):
        s.pol([(x0 + 1, y), (x1 - 1, y), (x1 + 1, base - 3), (x0 - 1, base - 3)], roupa)
        s.lin([(12, y + 2), (12, base - 4)], tom(roupa, -.35))
    else:
        s.ret(x0, y, x1, y + 9, roupa)
        s.lin([(x0, y + 9), (x1, y + 9)], p.get("cinto", tom(roupa, -.5)))
    if p.get("gola"):
        s.ret(9, y, 15, y + 1, p["gola"], False)
    if p.get("colete"):
        s.ret(x0, y + 1, x0 + 2, y + 8, p["colete"], False).ret(x1 - 1, y + 1, x1, y + 8, p["colete"], False)

    # cabeça
    c = y - 11
    cab = p.get("cabeca", "gente")
    if cab == "gente":
        s.el(6, c, 17, c + 11, pele)
        s.olho(14, c + 5, p.get("olho", "#101018"))
        if p.get("bigode"):
            s.lin([(13, c + 9), (17, c + 9)], p["bigode"])
        if p.get("oculos"):
            s.lin([(12, c + 5), (17, c + 5)], "#c9d4dc").luz("#8ff0ff", (15, c + 5), (16, c + 5))
        _cabelo(s, p, c)
    else:
        CABECAS[cab](s, p, c, q)

    # braço da frente
    bal = {0: 0, 1: -2, 2: 0, 3: 2, 4: 0, 5: 3}[q]
    ombro = 11
    s.lin([(ombro, y + 2), (ombro + bal, y + 7 - (4 if q == 5 else 0))], tom(roupa, .08), 3, True)
    s.px(pele, (ombro + bal, y + 9 - (4 if q == 5 else 0)), (ombro + bal + 1, y + 9 - (4 if q == 5 else 0)),
         (ombro + bal, y + 8 - (4 if q == 5 else 0)))
    if p.get("anel"):
        s.px(p["anel"], (ombro + bal + 1, y + 8 - (4 if q == 5 else 0)))
    if p.get("livro"):
        s.ret(16, y + 4, 19, y + 9, p["livro"]).px("#e8c878", (18, y + 6))
    if p.get("extra"):
        p["extra"](s, y, c, q)
    return s.fim()


def _cabelo(s, p, c):
    cor, est = p.get("cabelo"), p.get("penteado")
    if not est:
        return
    if est == "curto":
        s.pol([(6, c + 6), (6, c + 1), (10, c - 1), (15, c - 1), (17, c + 2), (17, c + 3), (10, c + 3), (8, c + 7)], cor)
    elif est == "longo":
        s.pol([(5, c + 13), (5, c + 1), (9, c - 1), (15, c - 1), (18, c + 3), (12, c + 3), (10, c + 6), (9, c + 13)], cor)
    elif est == "tranca":
        s.pol([(6, c + 7), (6, c + 1), (10, c - 1), (15, c - 1), (17, c + 3), (11, c + 3), (8, c + 8)], cor)
        for i in range(5):
            s.px(tom(cor, .2 if i % 2 else -.3), (5, c + 8 + i * 2), (6, c + 8 + i * 2), (6, c + 9 + i * 2))
    elif est == "franja":
        s.pol([(5, c + 9), (5, c + 1), (9, c - 2), (15, c - 1), (18, c + 5), (13, c + 4), (9, c + 5), (8, c + 9)], cor)
    elif est == "careca":
        s.lin([(6, c + 5), (7, c + 8)], cor, 2)


# ---- cabeças dos outros povos ---------------------------------------------
def cb_ferrenho(s, p, c, q):
    s.ret(5, c + 1, 18, c + 10, p["pele"])
    s.pol([(7, c + 7), (18, c + 7), (18, c + 13), (13, c + 15), (8, c + 12)], p["cabelo"])
    s.ret(5, c, 18, c + 2, "#8d969e").px("#c4ccd2", (7, c + 1), (12, c + 1), (17, c + 1))
    s.olho(14, c + 4, "#1a1008", "#ffd98a")


def cb_mareano(s, p, c, q):
    s.pol([(9, c + 1), (3, c - 2), (5, c + 5), (3, c + 10), (9, c + 9)], "#8a5fd0")
    s.el(6, c, 17, c + 11, p["pele"])
    s.pol([(9, c + 1), (12, c - 4), (15, c + 1)], "#8a5fd0")
    s.el(13, c + 4, 16, c + 7, "#0a1830", False).luz("#8ff0ff", (15, c + 4), (9, c + 5), (10, c + 7), (9, c + 9))


def cb_nomeado(s, p, c, q):
    s.ret(6, c + 1, 17, c + 10, p["pele"])
    s.lin([(9, c), (8, c - 4)], "#93a0ad").luz("#ff6b6b", (8, c - 4))
    s.el(11, c + 3, 16, c + 8, "#1c2a36").luz("#f0b44c", (14, c + 5), (15, c + 5), (14, c + 6))
    s.lin([(8, c + 9), (15, c + 9)], "#44505d").px("#5c6875", (7, c + 2), (7, c + 5))


def cb_urutau(s, p, c, q):
    s.pol([(5, c + 12), (4, c + 2), (7, c - 3), (10, c), (15, c), (18, c + 3), (17, c + 11)], p["pele"])
    for x, y in ((6, 3), (8, 7), (6, 9), (11, 1), (9, 11), (12, 10)):
        s.px(tom(p["pele"], -.4), (x, c + y), (x, c + y + 1))
    s.el(12, c + 2, 17, c + 7, "#f0b44c").px("#120c08", (15, c + 4), (15, c + 5), (16, c + 4), (16, c + 5))
    s.pol([(16, c + 7), (21, c + 8), (16, c + 10)], "#5c4a3c")


def cb_micelial(s, p, c, q):
    s.el(8, c + 3, 16, c + 12, p["pele"]).olho(13, c + 7, "#2a4a80")
    s.pol([(2, c + 5), (4, c), (9, c - 3), (15, c - 3), (20, c), (22, c + 5)], p["cabelo"])
    s.luz("#d8f4ff", (6, c + 1), (7, c + 1), (12, c - 1), (17, c + 2), (18, c + 2), (13, c + 3))


def cb_cinzarro(s, p, c, q):
    k = q % 2
    s.pol([(6, c + 5), (5, c - 1 - k), (8, c + 1), (10, c - 4 + k), (13, c), (16, c - 3 - k), (17, c + 4)], "#ff8a2a")
    s.pol([(8, c + 3), (10, c - 1), (13, c + 2), (15, c), (15, c + 4)], "#ffd45a", False)
    s.el(6, c + 1, 17, c + 11, p["pele"])
    s.luz("#ff8a2a", (8, c + 5), (9, c + 6), (9, c + 7), (10, c + 8), (12, c + 9))
    s.luz("#ffe08a", (15, c + 5), (15, c + 6))


def cb_eco(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"]).luz("#ffffff", (14, c + 5), (14, c + 6))
    s.pol([(6, c + 5), (6, c + 1), (10, c - 1), (15, c - 1), (17, c + 3), (9, c + 3)], p["cabelo"])
    for y in range(c + 3 + q % 2, 32, 6):           # linhas de varredura
        for x in range(4, 20):
            if s.img.getpixel((x, y))[3]:
                s.px("#b8f0f4", (x, y)) if (x + y) % 2 else None


def cb_capivano(s, p, c, q):
    s.pol([(5, c + 3), (8, c + 1), (13, c + 1), (20, c + 4), (21, c + 10), (17, c + 12), (6, c + 12)], p["pele"])
    s.el(6, c - 1, 9, c + 3, tom(p["pele"], -.2))
    s.px("#1a100a", (13, c + 4), (14, c + 4), (13, c + 5)).px("#2a1a12", (20, c + 5), (20, c + 6), (19, c + 10), (18, c + 10))


CABECAS = {k[3:]: v for k, v in list(globals().items()) if k.startswith("cb_")}


def lanterna(s, y, c, q):
    s.ret(17, y + 6, 20, y + 10, "#4a4030").luz("#ffd45a", (18, y + 8), (19, y + 8))


def ferramenta(s, y, c, q):
    s.lin([(17, y + 11), (17, y + 1)], "#93a0ad", 2).ret(15, y - 1, 19, y + 1, "#c4ccd2")


def caderno(s, y, c, q):
    s.ret(16, y + 3, 20, y + 8, "#6a4426").px("#e8dcc0", (17, y + 4), (18, y + 4), (17, y + 6), (19, y + 6))


def olhos_implante(s, y, c, q):
    s.luz("#ff5a7a", (15, c + 5), (15, c + 6))


PERSONAGENS = {
    "corvina": dict(pele="#e8b48c", cabelo="#6a3414", penteado="franja", roupa="#7c1030", manto=True, gola="#efe8e0",
                    asas="#e6c860", asas2="#8a30e0", extra=olhos_implante),
    "doc": dict(pele="#a06a48", cabelo="#9a9aa4", penteado="curto", bigode="#2a2a30", roupa="#8c2028", gola="#efe8e0",
                calca="#282834", anel="#d8dee4", colete="#6a1820"),
    "lirio": dict(pele="#e8b48c", cabelo="#8a5a10", penteado="tranca", roupa="#0f4a86", gola="#efe8e0", asas="#c8b060",
                  asas2="#8a30e0", olho="#b040d8", calca="#1a2a48"),
    "ivone": dict(pele="#8a4a24", cabelo="#a4a4a8", penteado="tranca", roupa="#143a78", colete="#e0a030",
                  calca="#1c2c50", bota="#3a2a1a", extra=ferramenta),
    "ysolde": dict(pele="#f0c49c", cabelo="#e0b020", penteado="longo", roupa="#8a8494", manto=True, gola="#f4f4f8",
                   asas="#c8ccd8", asas2="#f0d060", olho="#1090a0"),
    "bene": dict(pele="#e8bc90", cabelo="#1c1c24", penteado="curto", roupa="#aab0bc", gola="#f0f0f4", calca="#24242e",
                 oculos=True, extra=caderno),
}

POVOS = {
    "feerico": dict(pele="#d8a8c0", cabelo="#3a2a6a", penteado="longo", roupa="#4a3a8a", manto=True, asas="#a8e0e8",
                    asas2="#f0f4ff", olho="#20c0a0"),
    "humano": dict(pele="#7a4a2c", cabelo="#1a1418", penteado="curto", roupa="#c87a2a", calca="#2c4468", extra=lanterna),
    "trocado": dict(pele="#c08a60", cabelo="#2a4a3a", penteado="franja", roupa="#2a7a6a", calca="#3a3048", asas="#9ad0a0",
                    asas2="#e8f0c0", olho="#d060c0"),
    "ferrenho": dict(cabeca="ferrenho", pele="#a85a34", cabelo="#5a2a1a", roupa="#5a4a40", calca="#3a322c", larg=2,
                     baixo=3, cinto="#e0a030"),
    "mareano": dict(cabeca="mareano", pele="#3a86c8", roupa="#1c4a6a", calca="#16364e", cinto="#8ff0ff"),
    "nomeado": dict(cabeca="nomeado", pele="#a8b4bc", roupa="#6a7884", calca="#44505d", cinto="#f0b44c", larg=1),
    "urutau": dict(cabeca="urutau", pele="#8a7460", roupa="#6a5644", calca="#4a3c30", capa="#5a4838", bota="#c89a4a"),
    "micelial": dict(cabeca="micelial", pele="#e0d8c4", cabelo="#4a70d0", roupa="#c8bca4", calca="#a89c84", manto=True),
    "cinzarro": dict(cabeca="cinzarro", pele="#3a3236", roupa="#5a2a20", calca="#2a2226", cinto="#ff8a2a"),
    "eco": dict(cabeca="eco", pele="#8ad8e0", cabelo="#4aa0b8", roupa="#5ab8c8", fantasma=True),
    "capivano": dict(cabeca="capivano", pele="#9a6a3c", roupa="#3a7a58", calca="#7a5430", larg=2, baixo=2,
                     cinto="#e8dcc0"),
}


def folha(p):
    return tira([corpo(p, q) for q in range(6)])
