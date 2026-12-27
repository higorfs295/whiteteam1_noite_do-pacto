"""
gente_futura.py — as espécies jogáveis dos três jogos alternativos, oito por jogo.

O corpo é o de 09_Universo_Expandido/ferramentas/gente.py; aqui só entram cabeças e
adereços novos. Assim quem migra de um jogo pro outro reconhece a mesma mão.
"""
import feras_futuras                                    # noqa: F401  (põe a pasta 09 no caminho)
from pixel import tom
import gente
from gente import corpo, cauda, CABECAS

UVA = "#8a3a8e"


def cb_videira(s, p, c, q):
    s.el(7, c + 1, 17, c + 11, p["pele"]).pol([(4, c + 4), (6, c - 2), (12, c - 4), (18, c - 2), (20, c + 4), (15, c + 2), (12, c + 4), (8, c + 2)], "#5a8a4a")
    for x, y in ((7, 12), (9, 14), (8, 16), (18, 3), (19, 5)):
        s.el(x - 1, c + y - 1, x + 1, c + y + 1, UVA, False)
    s.luz("#ffe08a", (14, c + 6), (14, c + 7), (17, c + 6))


def cb_abelha(s, p, c, q):
    s.el(6, c, 18, c + 11, p["pele"]).el(12, c + 2, 18, c + 9, "#2a1a10").luz("#f8d8a0", (15, c + 4), (16, c + 4), (15, c + 5))
    s.lin([(10, c + 1), (8, c - 4), (11, c - 6)], "#2a1a10").lin([(14, c), (15, c - 5), (18, c - 6)], "#2a1a10").px("#f0c040", (11, c - 6), (18, c - 6)).px(tom(p["pele"], -.4), (7, c + 5), (8, c + 8), (9, c + 3))


def cb_taca(s, p, c, q):
    s.pol([(4, c - 3), (19, c - 3), (17, c + 7), (13, c + 10), (10, c + 10), (6, c + 7)], p["pele"]).pol([(6, c + 1), (17, c + 1), (16, c + 7), (12, c + 9), (8, c + 7)], "#7a2050", False)
    s.lin([(4, c - 3), (19, c - 3)], "#ffffff").luz("#ffffff", (7, c - 1), (7, c), (14, c + 3), (17, c + 3)).lin([(11, c + 10), (11, c + 13)], p["pele"], 2)


def cb_corvo(s, p, c, q):
    s.pol([(5, c + 12), (4, c + 3), (8, c - 1), (14, c - 1), (18, c + 4), (16, c + 11)], p["pele"]).pol([(16, c + 4), (23, c + 7), (16, c + 9)], "#c8b080").lin([(16, c + 7), (22, c + 7)], "#6a5a3a")
    s.pol([(8, c), (4, c - 5), (12, c - 1)], p["pele"]).luz("#d8ff90", (13, c + 4), (14, c + 4))


def cb_caveira(s, p, c, q):
    s.el(6, c, 18, c + 9, p["pele"]).ret(9, c + 8, 17, c + 12, p["pele"]).el(12, c + 3, 16, c + 7, "#1a1a20", False).luz("#ffc04a", (14, c + 5)).px("#1a1a20", (17, c + 7), (11, c + 10), (13, c + 10), (15, c + 10))
    for x, k in ((7, "#f4a8d8"), (10, "#f0d060"), (13, "#f4a8d8")):
        s.px(k, (x, c), (x + 1, c - 1), (x - 1, c - 1), (x, c - 2)).px("#4a8a4a", (x + 2, c))


def cb_costurado(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"]).pol([(12, c), (17, c + 3), (17, c + 9), (12, c + 11)], p["pele2"]).lin([(12, c), (11, c + 5), (12, c + 11)], "#2a1a1a").px("#2a1a1a", (10, c + 3), (13, c + 3), (10, c + 7), (13, c + 8))
    s.olho(14, c + 5, "#2a5a3a").px("#1a1a1a", (8, c + 5), (9, c + 6), (8, c + 6), (9, c + 5)).lin([(6, c + 1), (9, c - 2), (13, c - 1)], p.get("cabelo", "#3a2a2a"), 2)


def cb_portao(s, p, c, q):
    s.pol([(5, c + 11), (5, c + 2), (11, c - 4), (18, c + 2), (18, c + 11)], p["pele"]).pol([(8, c + 10), (8, c + 3), (11, c), (15, c + 3), (15, c + 10)], "#12161a", False)
    for x in (8, 11, 15):
        s.lin([(x, c), (x, c + 10)], p["pele"])
    s.lin([(7, c + 7), (16, c + 7)], p["pele"]).luz("#ffc04a", (13, c + 4), (13, c + 5), (10, c + 4))


def cb_apagada(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"]).pol([(7, c + 6), (2, c + 3), (7, c + 9)], p["pele"]).olho(14, c + 5, "#4a5a6a", "#c8d0d4")
    s.pol([(5, c + 9), (5, c + 1), (10, c - 1), (15, c - 1), (18, c + 4), (12, c + 3), (8, c + 9)], p["cabelo"]).lin([(11, c - 1), (11, c - 5)], "#f0e8d0", 2).luz("#ffc04a", (11, c - 6), (12, c - 7 - q % 2))


def cb_chifre(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"]).olho(14, c + 5, p.get("olho", "#301010"), "#ffe9b0")
    s.pol([(6, c + 5), (6, c + 1), (10, c - 1), (15, c - 1), (17, c + 3), (10, c + 3), (8, c + 6)], p["cabelo"])
    s.pol([(8, c + 1), (3, c), (1, c - 5), (5, c - 3), (10, c - 1)], "#e8dcc0").pol([(14, c), (19, c - 1), (21, c - 6), (17, c - 4), (13, c - 2)], "#e8dcc0")


def cb_raiz(s, p, c, q):
    s.el(6, c + 1, 17, c + 12, p["pele"])
    for a, b in ((7, 4), (10, 7), (13, 6), (16, 4)):
        s.lin([(a, c + 2), (a - 2 + a % 3, c - b + 3), (a + 1, c - b)], tom(p["pele"], -.2), 1)
    s.luz("#ff9a4a", (13, c + 5), (16, c + 5), (14, c + 8), (9, c + 7)).lin([(11, c + 10), (16, c + 10)], "#3a2018")


def cb_salamandra(s, p, c, q):
    s.pol([(6, c + 12), (5, c + 4), (9, c), (14, c), (21, c + 5), (21, c + 8), (13, c + 11), (12, c + 12)], p["pele"]).luz("#ffb040", (8, c + 3), (7, c + 6), (10, c + 8), (8, c + 10), (12, c + 2)).luz("#ffffff", (14, c + 4), (15, c + 4))
    for i, x in enumerate((5, 7, 9)):
        s.pol([(x + 1, c + 2 - i), (x - 2, c - 3 - i - q % 2), (x + 4, c - i)], "#ff7a2a")


def cb_semrosto(s, p, c, q):
    s.el(6, c, 17, c + 11, p["pele"]).lin([(12, c + 5), (16, c + 5)], tom(p["pele"], -.25)).lin([(13, c + 8), (16, c + 8)], tom(p["pele"], -.25)).pol([(5, c + 10), (5, c + 1), (10, c - 2), (16, c - 1), (18, c + 3), (11, c + 2), (8, c + 11)], p["cabelo"])


def cb_cadeado(s, p, c, q):
    s.ret(5, c + 2, 18, c + 12, p["pele"]).lin([(8, c + 2), (8, c - 3), (15, c - 3), (15, c)], "#8d969e", 2).el(12, c + 5, 15, c + 8, "#12161a", False).ret(13, c + 7, 14, c + 10, "#12161a", False).luz("#ff9a4a", (13, c + 6), (14, c + 6)).px("#e4ecf0", (6, c + 3), (17, c + 3), (6, c + 11), (17, c + 11))


def cb_sangue(s, p, c, q):
    s.pol([(6, c + 3), (0, c - 5), (3, c + 6), (7, c + 8)], tom(p["pele"], -.15)).el(6, c, 17, c + 11, p["pele"]).el(12, c + 4, 20, c + 11, "#4a1020").px("#f4ecd8", (13, c + 6), (15, c + 5), (17, c + 5), (19, c + 7), (18, c + 9), (16, c + 10), (14, c + 9)).px("#2a0810", (16, c + 7), (15, c + 8))
    s.lin([(10, c + 3), (13, c + 3)], tom(p["pele"], -.4))                 # onde ficariam os olhos


CABECAS.update({k[3:]: v for k, v in globals().items() if k.startswith("cb_")})


def _flores(s, y, c, q):
    s.lin([(9, y + 1), (12, y + 4), (9, y + 7)], "#4f8a4c").px("#f4a8d8", (9, y + 2), (12, y + 4), (10, y + 7)).px("#ffffff", (11, y + 2))


def _mordida(s, y, c, q):
    s.px("#7ac85a", (7, c + 8), (8, c + 9), (9, c + 7), (7, c + 6), (10, y + 9), (11, y + 8)).px("#f4f0e0", (16, c + 10), (14, c + 10))


def _ferrao(s, y, c, q):
    for i in (2, 5, 8):
        s.lin([(8, y + i), (15, y + i)], "#2a1a10")
    s.pol([(8, y + 7), (3, y + 9), (8, y + 10)], "#2a1a10")


def _toco(s, y, c, q):
    s.pol([(8, y + 1), (3, y - 1), (4, y + 4), (8, y + 5)], "#f09ab8").lin([(3, y - 1), (4, y + 4)], "#c0182a", 1)


def _corrente(s, y, c, q):
    for i in range(5):
        s.px("#c8ccd4", (8 + i * 2, y + 2 + i), (9 + i * 2, y + 2 + i)).px("#5a5e68", (8 + i * 2, y + 3 + i))


def _pa(s, y, c, q):
    s.lin([(18, y - 4), (18, y + 14)], "#6a4a30", 2).pol([(16, y + 14), (20, y + 14), (20, y + 18), (18, y + 19), (16, y + 18)], "#9aa4ac")


ROXO = {
    "purpuro": dict(pele="#c08ac8", cabelo="#3a1a4a", penteado="longo", roupa="#6a2a72", calca="#3a1c40", asas="#e0b0f0", asas2="#f0d060", olho="#4a1060", cinto="#d8b45a"),
    "espinhado": dict(cabeca="lobo", pele="#8a7a9a", juba="#4a7a4a", roupa="#4a3a5a", calca="#2e2a3a", olho="#f0a0e0", extra=gente.dois(cauda("#7a6a8a", 3), _flores)),
    "juramentado": dict(cabeca="ferrenho", pele="#b07a5a", cabelo="#5a4a40", roupa="#5a5660", calca="#3a3440", larg=1, baixo=3, cinto="#8a3a8e"),
    "enxertado": dict(pele="#c89070", cabelo="#2a1a14", penteado="curto", roupa="#e0d4bc", calca="#4a5a40", olho="#3a2a1a", extra=_flores),
    "parreiral": dict(cabeca="videira", pele="#7a5a48", roupa="#5a7a4a", calca="#5a4238", bota="#4a3428"),
    "vinagre": dict(pele="#d8d0a8", cabelo="#f0ecd8", penteado="franja", roupa="#7a7a3a", calca="#4a4a2a", asas="#c8c088", asas2="#8a7a30", olho="#7a6a10"),
    "abelhudo": dict(cabeca="abelha", baixo=2, pele="#e0a83a", roupa="#e8b84a", calca="#2a1a10", asas="#e8f0f4", asas2="#b8c8d0", extra=_ferrao),
    "taceiro": dict(cabeca="taca", baixo=2, pele="#cfe4ee", roupa="#a8c8d8", calca="#88a8bc", bota="#d8b45a", cinto="#d8b45a"),
}
CEMITERIO = {
    "restante": dict(pele="#b08468", cabelo="#3a2c24", penteado="tranca", roupa="#5a5a48", calca="#3a3a34", capa="#4a4038", olho="#1a1a1a"),
    "meiomordido": dict(pele="#9aa888", cabelo="#2a2a24", penteado="curto", roupa="#6a5a4a", calca="#3a3630", olho="#5a8a2a", extra=_mordida),
    "coveiro": dict(cabeca="toupo", pele="#6a5a5a", roupa="#3a4a4a", calca="#2a3434", larg=1, baixo=4, extra=_pa),
    "apagado": dict(cabeca="apagada", pele="#a8b0b8", cabelo="#5a5e6a", roupa="#4a4e5a", calca="#2e323a"),
    "corvejo": dict(cabeca="corvo", pele="#2c343c", roupa="#4a4048", calca="#2a2630", asas="#1c2228", asas2="#4a5a68"),
    "costurado": dict(cabeca="costurado", pele="#a89078", pele2="#8aa090", roupa="#7a4a3a", calca="#4a4a5a", cabelo="#4a2a1a"),
    "guardaportao": dict(cabeca="portao", baixo=2, pele="#4a545c", roupa="#3a444c", calca="#2a3238", larg=1),
    "lembrado": dict(cabeca="caveira", baixo=2, pele="#e4dcc4", roupa="#5a3a4a", calca="#3a2a38"),
}
INFERNO = {
    "cinzento": dict(pele="#b0a098", cabelo="#6a6260", penteado="curto", roupa="#6a5a54", calca="#3a3230", capa="#8a2a22", olho="#2a1a14"),
    "chifrudo": dict(cabeca="chifre", baixo=2, pele="#c0584a", cabelo="#2a1418", roupa="#4a2a34", calca="#2a1a20", extra=cauda("#c0584a", 2)),
    "desasado": dict(pele="#f0c8c8", cabelo="#f4e8d8", penteado="longo", roupa="#e8dcd0", calca="#8a6a70", olho="#a02a5a", extra=_toco),
    "raizeiro": dict(cabeca="raiz", baixo=2, pele="#8a6a50", roupa="#5a4030", calca="#3a2a20", bota="#4a3424"),
    "salamandro": dict(cabeca="salamandra", baixo=2, pele="#3a3038", roupa="#7a3a22", calca="#2a2026", extra=cauda("#3a3038", 3)),
    "semnome": dict(cabeca="semrosto", pele="#d8d4d8", cabelo="#a8a4b0", roupa="#8a8894", calca="#6a6874"),
    "ferrolho": dict(cabeca="cadeado", baixo=2, pele="#8a6a4a", roupa="#5a5e68", calca="#3a3e48", larg=1, extra=_corrente),
    "sanguino": dict(cabeca="sangue", baixo=2, pele="#8a5a6a", roupa="#3a2030", calca="#2a1824", asas="#5a2a3a", asas2="#a04a5a"),
}
