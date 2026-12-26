"""
gente.py — personagens do cânone, aventureiros prontos, povos, linhagens e híbridos,
de lado (olhando pra direita).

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


def cb_lobo(s, p, c, q):
    """Ferais: focinho, orelha e juba mudam por parâmetro, e cada linhagem sai desta função."""
    pele, juba = p["pele"], p.get("juba", tom(p["pele"], -.3))
    s.pol([(5, c + 13), (4, c + 3), (8, c), (13, c + 1), (12, c + 13)], juba)
    s.el(6, c + 1, 16, c + 11, pele)
    fc = p.get("focinho", 21)
    s.pol([(13, c + 4), (fc, c + 6), (fc, c + 9), (14, c + 11)], tom(pele, .15))
    s.px("#120c10", (fc, c + 6), (fc - 1, c + 6))
    o = p.get("orelha", "ponta")
    if o == "ponta":
        s.pol([(7, c + 2), (7, c - 5), (12, c + 1)], pele).px("#d08a8a", (8, c - 1), (8, c))
    elif o == "redonda":
        s.el(6, c - 3, 10, c + 2, pele).px(tom(pele, -.5), (8, c - 1), (8, c))
    elif o == "asa":
        s.pol([(8, c + 3), (3, c - 6), (12, c)], pele).px("#d08a8a", (7, c - 1), (6, c - 2), (8, c))
    if p.get("pinta"):
        s.px(p["pinta"], (8, c + 4), (11, c + 2), (9, c + 8), (12, c + 9), (7, c + 6))
    if p.get("presa", True):
        s.px("#f8f4e8", (fc - 3, c + 10), (fc - 1, c + 9))
    if p.get("presao"):
        s.px("#f8f4e8", (fc - 1, c + 5), (fc - 1, c + 4), (fc - 2, c + 8))
    s.luz(p.get("olho", "#f0c030"), (13, c + 5), (14, c + 5))


def cb_sucuri(s, p, c, q):
    s.pol([(7, c + 13), (6, c + 3), (10, c), (16, c + 1), (21, c + 5), (20, c + 9), (13, c + 10), (13, c + 13)], p["pele"])
    s.px("#2a3a1a", (9, c + 4), (8, c + 8), (11, c + 2), (10, c + 11)).luz("#ffe060", (15, c + 4), (15, c + 5))
    s.px("#e04050", (21, c + 8), (22, c + 8), (23, c + 7), (23, c + 9)) if q % 2 == 0 else None


def cb_goblin(s, p, c, q):
    pele = p["pele"]
    s.pol([(9, c + 5), (0, c + 1), (3, c + 7), (9, c + 9)], tom(pele, -.12))
    s.el(6, c + 1, 17, c + 11, pele)
    s.pol([(15, c + 5), (21, c + 7), (16, c + 9)], tom(pele, .12))
    s.olho(13, c + 4, "#201008", "#ffe060").px("#f8f4e8", (13, c + 10), (15, c + 10))
    if p.get("oculos_solda"):
        s.lin([(6, c + 3), (17, c + 3)], "#5a3a20", 1).el(10, c, 15, c + 3, "#6ad0e0")
    if p.get("quepe"):
        s.ret(5, c - 1, 17, c + 1, p["quepe"]).ret(14, c + 1, 19, c + 2, tom(p["quepe"], -.4)).px("#f0b44c", (12, c))
    if p.get("topete"):
        s.pol([(6, c + 5), (4, c - 1), (8, c), (7, c - 3), (12, c - 1), (15, c), (16, c + 3), (9, c + 3)], p["topete"])


def cb_ciborgue(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"])
    _cabelo(s, p, c)
    s.pol([(11, c + 1), (17, c + 2), (17, c + 8), (13, c + 10), (11, c + 6)], "#9aa6b0")
    s.el(12, c + 3, 16, c + 7, "#28323c", False).luz(p.get("olho", "#ff5a4a"), (14, c + 5), (15, c + 5))
    s.px("#5c6875", (12, c + 9), (16, c + 9))


def cb_androide(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"])
    _cabelo(s, p, c)
    s.ret(14, c + 4, 16, c + 6, "#ffffff", False).luz(p.get("olho", "#30c0ff"), (15, c + 5), (15, c + 6))
    s.lin([(12, c + 6), (12, c + 11)], tom(p["pele"], -.3)).luz("#30c0ff", (7, c + 9))


def cb_enxame(s, p, c, q):
    cor = p["pele"]
    s.el(7, c + 1, 17, c + 11, cor)
    for i in range(26):                                  # as peças que não quiseram combinar
        x, y = (i * i * 5 + i * 3 + q * 5) % 22 + 1, (i * i * 7 + i * 13 + q * 3) % 31 + 1
        if not s.img.getpixel((x, y))[3]:
            s.px(tom(cor, .3 if i % 3 else -.3), (x, y))
        elif i % 2:
            s.px(tom(cor, -.45), (x, y))
    s.luz(p.get("olho", "#a0ffd0"), (12, c + 5), (15, c + 5), (12, c + 6), (15, c + 6))


def cb_toupo(s, p, c, q):
    s.el(4, c, 17, c + 12, p["pele"])
    s.pol([(14, c + 4), (20, c + 6), (20, c + 9), (14, c + 10)], "#e0909a")
    s.px("#ffc0c8", (21, c + 5), (22, c + 7), (21, c + 9), (20, c + 4), (20, c + 10)).px("#101010", (13, c + 4))
    s.ret(4, c - 1, 14, c + 2, p.get("capacete", "#d8a030")).luz("#fff4b0", (14, c), (15, c), (15, c + 1))


def cb_quitino(s, p, c, q):
    s.pol([(6, c + 3), (11, c), (16, c + 3), (17, c + 8), (12, c + 12), (7, c + 9)], p["pele"])
    s.lin([(11, c + 1), (13, c - 4), (17, c - 5 + q % 2)], "#7a64a0").lin([(9, c + 1), (9, c - 5), (12, c - 6 + q % 2)], "#7a64a0")
    s.el(12, c + 3, 17, c + 8, p.get("olho", "#e04878")).px("#ffffff", (14, c + 4))
    s.pol([(14, c + 9), (19, c + 10), (15, c + 12)], tom(p["pele"], -.3))


def cb_palido(s, p, c, q):
    s.pol([(9, c + 5), (2, c - 2), (3, c + 7), (9, c + 9)], tom(p["pele"], -.12))
    s.el(6, c, 17, c + 11, p["pele"])
    s.lin([(12, c + 5), (16, c + 5)], "#8a90b0").px("#8a90b0", (13, c + 6), (15, c + 6)).px("#7a5a78", (15, c + 9), (16, c + 9))
    _cabelo(s, p, c)


def cb_alisio(s, p, c, q):
    k = q % 2
    s.pol([(7, c + 8), (0, c + 3 - k), (3, c), (0, c - 3 + k), (8, c - 3), (15, c - 1), (17, c + 3), (10, c + 3)], p["cabelo"])
    s.el(7, c, 17, c + 11, p["pele"])
    s.pol([(7, c + 4), (8, c - 2), (15, c - 1), (17, c + 2), (10, c + 3)], p["cabelo"])
    s.olho(14, c + 5, p.get("olho", "#3060c0")).px("#ffffff", (10, c + 8), (11, c + 8))


def cb_teiu(s, p, c, q):
    s.pol([(6, c + 12), (5, c + 3), (9, c), (15, c + 1), (21, c + 5), (21, c + 8), (14, c + 10), (13, c + 13)], p["pele"])
    s.lin([(13, c + 8), (21, c + 7)], "#20180c").luz(p.get("olho", "#ffb030"), (14, c + 3), (14, c + 4)).px("#101010", (15, c + 3))
    for x, y in ((8, 3), (10, 5), (8, 7), (11, 2), (17, 5), (10, 9)):
        s.px("#1c1a14", (x, c + y), (x + 1, c + y))
    if p.get("crista"):
        s.pol([(5, c + 7), (2, c + 1), (6, c + 1), (6, c - 4), (10, c), (12, c - 4), (13, c + 1)], p["crista"])


def cb_vigia(s, p, c, q):                                  # híbrido de urutau e pálido
    s.pol([(5, c + 12), (4, c + 2), (7, c - 3), (10, c), (15, c), (18, c + 3), (17, c + 11)], p["pele"])
    s.lin([(12, c + 4), (16, c + 4)], "#6a7098", 1).pol([(16, c + 6), (21, c + 7), (16, c + 9)], "#b0a088")


CABECAS = {k[3:]: v for k, v in list(globals().items()) if k.startswith("cb_")}


def lanterna(s, y, c, q):
    s.ret(17, y + 6, 20, y + 10, "#4a4030").luz("#ffd45a", (18, y + 8), (19, y + 8))


def ferramenta(s, y, c, q):
    s.lin([(17, y + 11), (17, y + 1)], "#93a0ad", 2).ret(15, y - 1, 19, y + 1, "#c4ccd2")


def caderno(s, y, c, q):
    s.ret(16, y + 3, 20, y + 8, "#6a4426").px("#e8dcc0", (17, y + 4), (18, y + 4), (17, y + 6), (19, y + 6))


def olhos_implante(s, y, c, q):
    s.luz("#ff5a7a", (15, c + 5), (15, c + 6))


def cauda(cor, esp=2):
    def f(s, y, c, q):
        s.lin([(9, y + 8), (4, y + 11), (1, y + 7 + q % 2)], cor, esp, True)
    return f


def braco_metal(s, y, c, q):
    s.lin([(12, y + 2), (13, y + 6)], "#9aa6b0", 4, True).ret(12, y + 6, 16, y + 9, "#c4ccd2").luz("#ff9a3a", (13, y + 4))


def quatro_bracos(s, y, c, q):
    s.lin([(12, y + 5), (18, y + 7 + q % 2), (19, y + 4)], "#4a3a5a", 2, True).lin([(12, y + 3), (18, y + 1), (20, y - 2 + q % 2)], "#4a3a5a", 2, True)


def pa(s, y, c, q):
    s.ret(13, y + 6, 18, y + 10, "#e0a0a4").px("#fff0e0", (18, y + 7), (18, y + 9), (19, y + 8))


def mochila(s, y, c, q):
    s.ret(3, y, 8, y + 8, "#8a5a30").lin([(5, y), (4, y - 4)], "#93a0ad").px("#f0b44c", (5, y + 3)).luz("#6af0ff", (4, y - 4))


def etiqueta(s, y, c, q):
    s.ret(13, y + 2, 15, y + 5, "#ffffff", False).px("#101010", (13, y + 3), (15, y + 3), (14, y + 5))


def cachecol(s, y, c, q):
    s.lin([(8, y + 1), (15, y + 1)], "#e8604a", 2).lin([(8, y + 2), (2, y + 4 - q % 2), (0, y + 2 + q % 2)], "#e8604a", 2)


def flores(s, y, c, q):
    s.px("#ff7ab0", (6, c + 2), (8, c - 1), (7, c + 8), (9, y + 3), (11, y + 7)).px("#7ad070", (7, c + 3), (5, c + 6), (13, y + 5))


def vapor(s, y, c, q):
    for x, h in ((6, 4), (11, 6), (15, 3)):
        s.px("#e8f4f8", (x, c - h + q % 2), (x + 1, c - h - 1 + q % 2))


def tranca_na_frente(s, y, c, q):
    """Trança que cai pelo ombro, como no sprite de frente da história original."""
    cor = "#a87418"
    s.lin([(8, c + 9), (9, y + 3), (9, y + 11)], cor, 3)
    for i in range(6):
        s.px(tom(cor, .35), (9 - i % 2, y + 1 + i * 2)).px(tom(cor, -.45), (8 + i % 2 * 2, y + 1 + i * 2))
    s.ret(8, y + 12, 10, y + 12, "#b040d8", False).px("#e8b4e8", (8, c + 1), (9, c), (7, c + 2))


def dois(*fs):
    def f(s, y, c, q):
        for g in fs:
            g(s, y, c, q)
    return f


PERSONAGENS = {
    "corvina": dict(pele="#e8b48c", cabelo="#6a3414", penteado="franja", roupa="#7c1030", manto=True, gola="#efe8e0",
                    asas="#e6c860", asas2="#8a30e0", extra=olhos_implante),
    "doc": dict(pele="#a06a48", cabelo="#9a9aa4", penteado="curto", bigode="#2a2a30", roupa="#8c2028", gola="#efe8e0",
                calca="#282834", anel="#d8dee4", colete="#6a1820"),
    "lirio": dict(pele="#e8b48c", cabelo="#8a5a10", penteado="franja", roupa="#0f4a86", manto=True, gola="#efe8e0", asas="#c8b060",
                  asas2="#8a30e0", olho="#b040d8", calca="#1a2a48", extra=tranca_na_frente),   # a trança comprida e a túnica são do sprite original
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
    "feral": dict(cabeca="lobo", pele="#6a6a78", juba="#4a4a58", roupa="#7a3a2a", calca="#3a3230", bota="#4a4a58", larg=1, extra=cauda("#4a4a58", 3)),
    "goblin": dict(cabeca="goblin", pele="#6aa03a", roupa="#8a5a2a", calca="#4a4038", baixo=5, oculos_solda=True, extra=mochila),
    "ciborgue": dict(cabeca="ciborgue", pele="#b07848", cabelo="#2a1c18", penteado="curto", roupa="#3a4654", calca="#28303a", cinto="#ff7a3a", larg=1, extra=braco_metal),
    "androide": dict(cabeca="androide", pele="#e8e4e8", cabelo="#c8d4e0", penteado="franja", roupa="#f0f0f4", calca="#5a6a7a", cinto="#30c0ff", gola="#30c0ff", bota="#c0c8d0"),
    "enxame": dict(cabeca="enxame", pele="#4a6a74", roupa="#3e5a64", fantasma=True),
    "bis": dict(pele="#d8a884", cabelo="#3a3040", penteado="careca", roupa="#58b0a0", calca="#e8ece8", gola="#e8ece8", bota="#8a9a98", extra=etiqueta),
    "toupo": dict(cabeca="toupo", pele="#5a5460", roupa="#a86a30", calca="#4a3a30", larg=2, baixo=4, colete="#e8d060", extra=pa),
    "quitino": dict(cabeca="quitino", pele="#5a4478", roupa="#5a4470", calca="#2a2036", cinto="#a0f0c0", extra=quatro_bracos),
    "palido": dict(cabeca="palido", pele="#ece8f0", cabelo="#b8b4c8", penteado="longo", roupa="#3a3a5a", manto=True, gola="#7a7aa0"),
    "alisio": dict(cabeca="alisio", pele="#a8c8e8", cabelo="#f0f8ff", roupa="#e8d8b0", calca="#6a90b8", bota="#c8a060", extra=cachecol),
    "teiu": dict(cabeca="teiu", pele="#c8b070", roupa="#e8e0d0", calca="#8a6a40", manto=True, gola="#4a90a0", extra=cauda("#c8b070", 3)),
}

# Linhagens que mudam a silhueta. As outras 67 existem só em dados/linhagens.json.
LINHAGENS = {
    "feral_onca": dict(cabeca="lobo", pele="#e0a040", juba="#c88a30", orelha="redonda", pinta="#3a2410", focinho=19, roupa="#3a6a4a", calca="#4a3a28", bota="#c88a30", extra=cauda("#c88a30")),
    "feral_urso": dict(cabeca="lobo", pele="#6a4428", juba="#5a3820", orelha="redonda", focinho=20, presa=False, olho="#ffffff", roupa="#5a6a80", calca="#3a2c22", bota="#5a3820", larg=3),
    "feral_queixada": dict(cabeca="lobo", pele="#5a5050", juba="#2a2426", orelha="ponta", focinho=21, presao=True, olho="#ff6a4a", roupa="#8a7a3a", calca="#2a2426", bota="#2a2426", larg=2, baixo=2),
    "feral_hiena": dict(cabeca="lobo", pele="#b8a070", juba="#4a3a2a", orelha="redonda", pinta="#4a3a2a", focinho=20, roupa="#7a4a8a", calca="#4a3a2a", bota="#4a3a2a"),
    "feral_morcego": dict(cabeca="lobo", pele="#5a4a68", juba="#3a2e48", orelha="asa", focinho=18, olho="#ff5a7a", roupa="#2a2a3a", calca="#1c1c28", asas="#4a3a5a", asas2="#7a5a8a"),
    "feral_sucuri": dict(cabeca="sucuri", pele="#7a8a3a", roupa="#5a4a30", calca="#5a6a2a", bota="#5a6a2a", extra=cauda("#7a8a3a", 4)),
    "hobgoblin": dict(cabeca="goblin", pele="#c0602a", quepe="#2a3a5a", roupa="#2a3a5a", calca="#1c2438", cinto="#f0b44c", gola="#e8e0d0"),
    "bichopapao": dict(cabeca="goblin", pele="#6a5a8a", topete="#4a3a6a", roupa="#4a3a6a", calca="#3a2c56", larg=4, bota="#4a3a6a"),
    "gremlin": dict(cabeca="goblin", pele="#4aa08a", roupa="#c8b040", calca="#6a5a30", baixo=8, topete="#e8f0a0"),
}

HIBRIDOS = {
    "meiofada": dict(pele="#c08a60", cabelo="#2a4a3a", penteado="franja", roupa="#2a7a6a", calca="#3a3048", asas="#9ad0a0", asas2="#e8f0c0", olho="#d060c0"),
    "fadaferro": dict(cabeca="ferrenho", pele="#a86a80", cabelo="#4a2a5a", roupa="#5a4a6a", calca="#3a2c40", larg=1, baixo=2, asas="#c8a8d0", asas2="#e0a030"),
    "salgado": dict(pele="#5a8ab0", cabelo="#1c3a4a", penteado="tranca", roupa="#d8c890", calca="#2a4a6a", olho="#8ff0ff", extra=lanterna),
    "brejeiro": dict(cabeca="capivano", pele="#5a8a8a", roupa="#3a5a7a", calca="#3a6a6a", larg=2, baixo=2, cinto="#8ff0ff"),
    "vapor": dict(cabeca="cinzarro", pele="#3a5a7a", roupa="#d8e4e8", calca="#2a3a50", cinto="#ff8a2a", extra=vapor),
    "meiolobo": dict(pele="#b08460", cabelo="#5a4a40", penteado="longo", roupa="#6a3a3a", calca="#3a3a48", olho="#e0a020", extra=cauda("#5a4a40", 3)),
    "lobofada": dict(cabeca="lobo", pele="#7a6a9a", juba="#4a8a5a", roupa="#3a5a4a", calca="#2a4a3a", asas="#c8e8a0", asas2="#ff7ab0", olho="#ff8ac0", bota="#5a4a7a", extra=flores),
    "mascate": dict(cabeca="goblin", pele="#9aa860", roupa="#a83a3a", calca="#3a3a4a", topete="#4a2a18", baixo=1, extra=mochila),
    "chaveiro": dict(cabeca="goblin", pele="#8a7a3a", roupa="#6a5a4a", calca="#4a3e34", cinto="#e0a030", topete="#8a3a20", larg=1, baixo=5, extra=ferramenta),
    "filhodeoficina": dict(cabeca="androide", pele="#c89a78", cabelo="#5a2a2a", penteado="tranca", olho="#f0b44c", roupa="#c8663a", calca="#3a4a5a"),
    "bolordelata": dict(cabeca="micelial", pele="#a8b4bc", cabelo="#c86aa0", roupa="#7a8894", calca="#5a6670", larg=1, cinto="#c86aa0"),
    "vigiacego": dict(cabeca="vigia", pele="#d8d4dc", roupa="#8a88a0", calca="#5a5870", capa="#a8a4b8", bota="#b0a088"),
    "enxertado": dict(cabeca="quitino", pele="#a86a5a", olho="#50d0a0", roupa="#e8ece8", calca="#4a5a6a", extra=etiqueta),
    "meiomorto": dict(cabeca="eco", pele="#b0a0b8", cabelo="#4a4a68", roupa="#5a5a78", calca="#3a3a50"),
    "brasaescama": dict(cabeca="teiu", pele="#8a3a2a", crista="#ff8a2a", olho="#ffe060", roupa="#3a2a2a", calca="#5a2a20", extra=cauda("#8a3a2a", 3)),
    "pipa": dict(cabeca="enxame", pele="#c8a0d8", roupa="#e8d0a0", fantasma=True, olho="#ffffff", capa="#e87a6a"),
}

# Os seis prontos que não vêm das Cortes (branch rpg-de-mesa)
AVENTUREIROS = {
    "tainara": dict(cabeca="lobo", pele="#8a5a3c", juba="#5a3424", roupa="#d08a3a", calca="#4a3428", bota="#5a3424", colete="#e8d8b0", extra=cauda("#5a3424", 3)),
    "zuca": dict(cabeca="goblin", pele="#7ab048", roupa="#c04a5a", calca="#3a4a6a", baixo=5, oculos_solda=True, extra=dois(mochila, lanterna)),
    "seteoito": dict(cabeca="ciborgue", pele="#6a4430", cabelo="#e85a9a", penteado="tranca", olho="#50f0ff", roupa="#2a2e3a", calca="#1c2028", cinto="#50f0ff", extra=braco_metal),
    "vovoescora": dict(cabeca="toupo", pele="#8a8690", capacete="#c04a3a", roupa="#3a5a7a", calca="#4a3a30", larg=2, baixo=4, colete="#f0e0a0", extra=pa),
    "miragaio": dict(cabeca="alisio", pele="#b8b0e0", cabelo="#3a3a78", roupa="#d85a4a", calca="#e8e0c8", bota="#6a4a30", extra=cachecol),
    "brasa": dict(cabeca="teiu", pele="#6a4a3a", crista="#ff9a3a", olho="#ffe060", roupa="#c8b080", calca="#5a4030", manto=True, extra=cauda("#6a4a3a", 3)),
}


# Quem aparece nos eventos secretos (dados/monstros_secretos.json tem as criaturas)
COADJUVANTES = {
    "donaceleste": dict(cabeca="eco", pele="#a8d8e8", cabelo="#e8f4fc", roupa="#7a9ac8", fantasma=True, capa="#c8b0e0", gola="#f0f0f8", baixo=2),
}


def folha(p):
    return tira([corpo(p, q) for q in range(6)])
