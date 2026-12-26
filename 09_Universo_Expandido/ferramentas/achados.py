"""
achados.py — figuras que não são monstro nem povo: itens especiais, a panda, a chave
de sete cores, o grimório e as pessoas dos eventos secretos.

ICONE[forma](cor1, cor2) desenha um item de 24x24. As formas se repetem; as cores vêm
de equipamento.json, então item novo não precisa de desenho novo.
"""
from pixel import Sprite, tom
from feras_secretas import ARCO

T = 24


def _s():
    return Sprite(T, T)


def faca(a, b): return _s().pol([(8, 15), (18, 2), (21, 3), (19, 9), (11, 18)], a).lin([(7, 13), (12, 18)], tom(b, .3), 2).lin([(8, 17), (3, 22)], b, 3, True).fim()
def espada(a, b): return _s().pol([(8, 13), (18, 2), (22, 1), (21, 5), (11, 16)], a).lin([(12, 12), (19, 4)], tom(a, .5)).lin([(5, 11), (13, 19)], b, 3, True).lin([(7, 17), (2, 22)], "#6a4a30", 3, True).px(tom(b, .5), (2, 21), (3, 22)).fim()
def martelo(a, b): return _s().lin([(4, 21), (15, 9)], b, 3, True).pol([(9, 5), (14, 1), (22, 9), (18, 15)], a).px(tom(a, .6), (13, 4), (14, 5)).fim()
def arco(a, b): return _s().lin([(5, 3), (14, 4), (19, 10), (20, 19)], a, 3, True).lin([(5, 3), (20, 19)], b).lin([(3, 20), (17, 7)], "#c8b080").pol([(15, 6), (20, 3), (18, 9)], "#d8e0e8").px("#d04a4a", (3, 21), (4, 20), (2, 19)).fim()
def pena(a, b): return _s().pol([(6, 17), (9, 8), (17, 1), (22, 2), (19, 9), (11, 16)], a).lin([(20, 4), (6, 18)], tom(a, -.4)).lin([(6, 18), (2, 22)], b, 2).px(tom(a, -.3), (12, 8), (15, 12), (16, 5)).fim()
def revolver(a, b): return _s().ret(8, 6, 21, 10, a).el(8, 6, 14, 13, tom(a, -.1)).pol([(5, 9), (10, 11), (8, 20), (3, 19)], b).lin([(11, 12), (13, 15), (10, 16)], "#c8c8d0").ret(20, 5, 22, 11, "#c89a6a").fim()
def lanca(a, b): return _s().lin([(3, 21), (17, 7)], a, 2, True).pol([(15, 6), (22, 1), (18, 9)], "#d0dae0").el(9, 8, 13, 12, b).el(5, 11, 9, 15, tom(b, .1)).el(12, 13, 16, 17, tom(b, -.1)).fim()
def chicote(a, b): return _s().lin([(3, 21), (8, 16)], "#7a5a34", 3, True).lin([(8, 16), (12, 9), (18, 9), (19, 14), (14, 16), (13, 20), (20, 21)], a, 2, True).luz(b, (12, 10), (18, 10), (14, 17), (19, 21), (16, 9)).fim()
def luva(a, b): return _s().pol([(6, 21), (6, 11), (4, 8), (6, 6), (9, 9), (9, 3), (18, 3), (19, 13), (16, 21)], a).lin([(12, 3), (12, 9)], tom(a, -.4)).lin([(15, 3), (15, 9)], tom(a, -.4)).ret(6, 18, 17, 21, b).fim()
def funda(a, b): return _s().lin([(12, 22), (12, 14), (6, 5)], a, 3, True).lin([(12, 14), (18, 5)], a, 3, True).lin([(6, 5), (12, 9), (18, 5)], "#d8c8a8").el(9, 5, 15, 11, b).luz("#fff0a0", (11, 7), (12, 7)).fim()
def capa(a, b): return _s().pol([(8, 3), (16, 3), (21, 21), (15, 19), (12, 22), (9, 19), (3, 21)], a).pol([(9, 5), (12, 9), (15, 5), (14, 3), (10, 3)], b).px(tom(b, .2), (8, 13), (15, 15), (11, 17), (17, 19), (6, 18)).fim()
def bota(a, b): return _s().pol([(7, 3), (14, 3), (14, 13), (21, 16), (21, 20), (6, 20)], a).ret(6, 20, 21, 22, tom(a, -.5)).ret(7, 3, 14, 5, b).px("#f0e8d0", (12, 9), (13, 11), (15, 13)).fim()
def chapeu(a, b): return _s().el(1, 13, 22, 20, a).pol([(6, 16), (7, 5), (16, 5), (17, 16)], tom(a, .08)).ret(6, 12, 17, 15, b).fim()
def colete(a, b): return _s().pol([(5, 3), (9, 3), (12, 8), (15, 3), (19, 3), (20, 21), (4, 21)], a).ret(5, 11, 19, 13, b, False).ret(5, 17, 19, 18, b, False).lin([(12, 8), (12, 21)], tom(a, -.5)).fim()
def anel(a, b): return _s().el(4, 8, 19, 22, a).fura(8, 12, 15, 19).pol([(8, 7), (12, 2), (16, 7), (12, 11)], b).luz("#ffffff", (11, 5)).fim()
def porta(a, b): return _s().ret(5, 1, 19, 22, a).ret(8, 4, 16, 9, tom(a, -.3)).ret(8, 13, 16, 19, tom(a, -.3)).px(b, (17, 11), (17, 12), (18, 12)).luz("#e8f4ff", (12, 11)).fim()
def chave(a, b): return _s().lin([(4, 20), (15, 9)], a, 4, True).el(11, 2, 21, 12, a).fura(16, -1, 24, 7).luz(b, (14, 7), (17, 9)).fim()
def panela(a, b): return _s().el(3, 9, 19, 21, a).ret(3, 8, 19, 13, a).ret(2, 7, 20, 9, tom(a, .3)).lin([(19, 11), (23, 10)], "#6a4a30", 2).luz(b, (8, 4), (9, 3), (13, 5), (12, 4), (15, 3)).fim()
def lampiao(a, b): return _s().lin([(8, 5), (12, 1), (16, 5)], "#93a0ad").ret(7, 5, 17, 7, a).ret(8, 8, 16, 17, tom(b, -.2)).el(10, 9, 14, 16, "#fff0a0").luz("#ffffff", (12, 12), (12, 13)).ret(6, 18, 18, 21, a).fim()
def novelo(a, b): return _s().el(4, 3, 19, 18, a).lin([(6, 7), (16, 15)], b).lin([(5, 11), (12, 17)], b).lin([(10, 4), (18, 11)], b).lin([(15, 17), (19, 20), (12, 22), (3, 21)], a, 1).fim()
def relogio(a, b): return _s().el(3, 5, 20, 22, a).el(6, 8, 17, 19, "#f8f4e8", False).lin([(12, 13), (12, 9)], b).lin([(12, 13), (15, 15)], b).ret(10, 1, 13, 4, a).px("#c03a3a", (12, 13), (16, 9)).fim()
def frasco(a, b): return _s().pol([(9, 8), (14, 8), (19, 16), (18, 21), (5, 21), (4, 16)], a).ret(9, 3, 14, 8, tom(a, .4)).ret(8, 1, 15, 3, "#9a6a40").px(b, (8, 14), (9, 17), (14, 16), (12, 19)).luz("#ffffff", (7, 16)).fim()
def giz(a, b): return _s().pol([(3, 17), (13, 6), (17, 10), (7, 21)], a).lin([(14, 4), (20, 4), (20, 14)], b).lin([(12, 2), (22, 2)], b).px(b, (18, 9), (4, 22), (9, 22)).fim()
def lata(a, b): return _s().ret(6, 4, 17, 21, b).el(6, 2, 17, 6, tom(b, .3)).pol([(13, 7), (8, 14), (11, 14), (9, 20), (16, 12), (12, 12)], a, False).fim()
def semente(a, b): return _s().el(5, 7, 18, 22, a).pol([(11, 8), (12, 3), (18, 1), (16, 6)], b).ret(9, 13, 14, 18, "#ffe08a").lin([(11, 13), (11, 18)], tom(a, -.4)).lin([(9, 15), (14, 15)], tom(a, -.4)).fim()


ICONE = {k: v for k, v in list(globals().items()) if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_")}


# ---------------------------------------------------------------- eventos secretos
def panda():
    s = Sprite(46, 40)
    s.el(6, 12, 34, 37, "#f4f2ec").el(4, 27, 15, 38, "#22222a").el(23, 28, 35, 39, "#22222a").pol([(14, 17), (24, 14), (27, 29), (15, 31)], "#22222a")
    s.el(18, 3, 41, 24, "#f8f6f0").el(16, 1, 23, 8, "#22222a").el(34, 0, 41, 7, "#22222a")
    s.el(23, 10, 28, 17, "#22222a").el(33, 10, 38, 17, "#22222a").luz("#ffffff", (26, 12), (35, 12)).px("#8ad0ff", (26, 13), (35, 13))
    s.el(29, 16, 32, 18, "#22222a").lin([(28, 20), (30, 21), (33, 20)], "#5a3a3a").px("#f0a0a0", (23, 19), (24, 19), (37, 19), (38, 19))
    s.lin([(33, 30), (43, 17)], "#5aa04a", 2, True).pol([(42, 18), (45, 12), (44, 20)], "#7ac85a").pol([(38, 23), (44, 24), (39, 26)], "#7ac85a").el(25, 25, 34, 32, "#22222a")
    s.lin([(20, 23), (36, 23)], "#d04a4a", 2).el(27, 23, 31, 27, "#f0c040")
    return s.fim()


def chave_arco():
    s = Sprite(30, 58)
    cores = list(ARCO.values())
    for i, c in enumerate(cores):
        s.ret(12, 18 + i * 5, 17, 22 + i * 5, c)
    s.el(3, 1, 26, 21, "#8a8e98").fura(8, 6, 21, 16)
    for i, c in enumerate(cores):
        import math
        a = math.radians(-180 + i * 30)
        s.luz(c, (round(14.5 + math.cos(a) * 9.5), round(11 + math.sin(a) * 8)), (round(15.5 + math.cos(a) * 9.5), round(11 + math.sin(a) * 8)))
    s.ret(17, 41, 25, 44, cores[4]).ret(17, 47, 22, 50, cores[5]).ret(17, 53, 27, 55, cores[6])
    return s.fim()


def berco_de_garras():
    s = Sprite(40, 90)
    s.lin([(12, 86), (14, 66)], "#4a2a24", 5, True).el(8, 82, 15, 89, "#8a4a2a").lin([(4, 62), (28, 66)], "#c8b898", 5, True).pol([(2, 60), (0, 52), (7, 60)], "#e0d4b8").pol([(28, 62), (34, 56), (32, 67)], "#e0d4b8")
    s.pol([(9, 62), (12, 34), (28, 2), (32, 0), (31, 26), (24, 63)], "#e0d4b8").lin([(16, 60), (20, 36), (29, 6)], "#a89878", 2)
    for i in range(7):
        x, y = 10.5 + i * 2.2, 56 - i * 7
        s.pol([(x, y), (x - 9, y - 8), (x + 2, y - 6)], "#3a2c34")
    for i in range(4):
        x, y = 25 + i * 1.6, 54 - i * 12
        s.pol([(x, y), (x + 8, y - 5), (x + 1, y - 6)], "#3a2c34")
    s.luz("#ff3a4a", (17, 54), (18, 47), (20, 40), (22, 32), (25, 23), (28, 13), (15, 65))
    return s.fim()


def grimorio():
    """Herbário das Coisas Vivas: um tomo de casca e bronze que a floresta não terminou de soltar."""
    s = Sprite(96, 104)
    casca, bronze, raiz, folha = "#33261f", "#a8803a", "#6a4a2e", "#4a7a3a"
    # sombra viva que escorre de trás do livro
    for pts in (((14, 40), (2, 28), (8, 48), (0, 62), (12, 66)), ((82, 36), (95, 24), (90, 46), (95, 60), (82, 64)), ((20, 90), (8, 98), (28, 101), (40, 96)), ((60, 94), (76, 102), (88, 94), (80, 84))):
        s.pol(pts, "#1e1230")
    # galhada: a capa ainda lembra que foi bicho
    for d, x in ((-1, 34), (1, 58)):
        s.lin([(x, 24), (x + d * 6, 14), (x + d * 15, 9), (x + d * 19, 1)], "#cdbb94", 3, True).lin([(x + d * 7, 14), (x + d * 6, 4)], "#cdbb94", 2, True).lin([(x + d * 14, 10), (x + d * 24, 12)], "#cdbb94", 2, True)
    # miolo grosso, de folhas de verdade
    s.pol([(70, 20), (83, 27), (84, 88), (72, 94)], "#c8b48a").pol([(16, 91), (72, 88), (84, 88), (72, 96), (24, 98)], "#b09a70")
    for k in range(6):
        s.lin([(72 + k * 2, 22 + k), (74 + k * 2, 92 - k)], "#8a7450" if k % 2 else "#e8dab4")
    s.px("#5a8a3a", (84, 40), (85, 41), (85, 42), (84, 60), (85, 61), (85, 73), (84, 74)).px("#a03a3a", (85, 50), (85, 51), (84, 52))
    # lombada com nervuras
    s.pol([(8, 27), (16, 21), (18, 93), (10, 96)], tom(casca, -.25))
    for y in (32, 46, 60, 74, 87):
        s.pol([(7, y), (17, y - 4), (17, y), (7, y + 4)], bronze)
    # capa dura de casca
    s.pol([(15, 21), (70, 16), (73, 90), (18, 95)], casca)
    for x, a, b in ((21, 26, 44), (25, 60, 88), (31, 24, 34), (36, 74, 91), (44, 22, 28), (50, 76, 90), (57, 21, 32), (62, 58, 72), (66, 26, 46), (67, 74, 86), (22, 50, 58)):
        s.lin([(x, a), (x + 1, (a + b) / 2), (x, b)], tom(casca, -.45)).lin([(x + 1, a), (x + 2, (a + b) / 2), (x + 1, b)], tom(casca, .16))
    # cantoneiras de bronze, com rebite
    for pts, r in ((((15, 21), (30, 19), (24, 28), (16, 36)), (19, 25)), (((70, 16), (55, 18), (62, 26), (70, 32)), (66, 21)), (((18, 95), (17, 79), (25, 86), (33, 94)), (21, 90)), (((73, 90), (72, 75), (65, 83), (58, 91)), (68, 87))):
        s.pol(pts, bronze).px("#f0d890", r, (r[0] + 1, r[1]))
    # medalhão: noite dentro de um anel de runas acesas
    s.el(22, 33, 66, 77, bronze).el(25, 36, 63, 74, "#4a3a22").el(28, 39, 60, 71, "#0b1420", False)
    import math
    for k in range(14):
        a = k * math.tau / 14
        x, y = round(44 + 17.5 * math.cos(a)), round(55 + 17.5 * math.sin(a))
        s.luz("#a8ff8a", (x, y), (x + (k % 3 == 0), y + 1), (x - (k % 2), y - (k % 3 == 1)))
    s.el(45, 41, 57, 53, "#e8ecd0", False).el(42, 40, 53, 51, "#0b1420", False).luz("#ffffff", (33, 46), (37, 42), (56, 57), (34, 57))
    # a árvore, com um olho no tronco
    s.pol([(41, 70), (42, 56), (39, 50), (44, 53), (49, 49), (46, 56), (48, 70)], "#1f1512", False).lin([(42, 60), (42, 69)], "#6a4a2e")
    for x0, y0, x1, y1, c in ((33, 44, 43, 53, folha), (44, 45, 55, 54, tom(folha, -.2)), (37, 41, 50, 51, tom(folha, .12))):
        s.el(x0, y0, x1, y1, c)
    s.luz("#c8ff9a", (38, 46), (42, 43), (47, 45), (51, 49), (36, 50), (45, 49)).el(42, 59, 47, 64, "#1a0c08", False).luz("#ffc04a", (43, 61), (44, 60), (45, 60), (46, 61), (44, 62), (45, 62)).luz("#2a0c04", (44, 61), (45, 61))
    # raízes que saem do medalhão e abraçam o livro inteiro
    for pts, e in (([(43, 70), (38, 77), (28, 78), (22, 85), (14, 86), (9, 92)], 4), ([(46, 70), (52, 78), (62, 77), (69, 82), (80, 80), (86, 84)], 4), ([(44, 71), (45, 82), (41, 90), (44, 98)], 4),
                   ([(24, 56), (18, 52), (11, 54), (6, 49)], 3), ([(64, 48), (70, 43), (79, 45), (86, 39)], 3), ([(30, 38), (26, 30), (30, 22), (27, 17)], 3), ([(57, 38), (62, 30), (59, 22), (64, 14)], 3)):
        s.lin(pts, raiz, e, True).px(tom(raiz, .45), *[(int((a + c) / 2), int((b + d) / 2) - 1) for (a, b), (c, d) in zip(pts, pts[1:])])
    s.lin([(28, 78), (24, 73), (19, 74)], raiz, 2, True).lin([(62, 77), (66, 71), (72, 70)], raiz, 2, True)
    # fecho: uma pata de bronze que só abre pra quem ela quer
    s.pol([(68, 53), (87, 55), (87, 63), (68, 62)], tom(casca, -.1)).el(72, 53, 84, 65, bronze).el(75, 59, 81, 64, "#1a120a", False).px("#1a120a", (74, 57), (74, 58), (77, 55), (77, 56), (79, 55), (79, 56), (82, 57), (82, 58)).luz("#a8ff8a", (77, 61), (78, 61), (79, 61), (78, 62))
    # musgo, cogumelos acesos e flores
    s.pol([(16, 21), (40, 17), (46, 20), (36, 23), (30, 21), (22, 27), (17, 26)], "#5a8a3a").px("#a8d86a", (20, 21), (26, 20), (33, 19), (39, 18))
    for x, y, h in ((22, 92, 7), (29, 95, 5), (15, 95, 4)):
        s.ret(x, y - h + 2, x + 1, y, "#e8e4d0", False).pol([(x - 3, y - h + 3), (x, y - h - 1), (x + 2, y - h - 1), (x + 5, y - h + 3)], "#3a9a9a").luz("#b0fff0", (x, y - h), (x + 3, y - h + 2))
    for x, y, c in ((66, 34, "#f0c8e0"), (72, 77, "#f4ecd0"), (17, 66, "#c8a0f0"), (58, 93, "#f0c8e0")):
        s.px(c, (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)).px("#e0a030", (x, y))
    for x, y in ((68, 40), (76, 42), (12, 51), (34, 80), (57, 80), (83, 82), (26, 26), (63, 25)):
        s.pol([(x, y), (x + 3, y - 3), (x + 5, y), (x + 2, y + 2)], "#7ab84a")
    s.luz("#e8ffb0", (6, 36), (91, 34), (88, 72), (4, 74), (48, 8), (43, 3), (52, 13), (92, 52), (10, 14), (84, 14)).luz("#8a5ae0", (3, 44), (92, 44), (12, 99), (84, 98))
    return s.fim()


FIGURAS = {"panda": panda, "chave_arco": chave_arco, "berco_de_garras": berco_de_garras, "grimorio": grimorio}
