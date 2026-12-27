"""
feras_futuras.py — as criaturas dos três jogos alternativos.

Mesmo contrato de 09_Universo_Expandido/ferramentas/feras.py: fn(q, v), com q = quadro
(0 ou 1) e v = id da variante, ou "". A biblioteca de desenho é a da pasta 09.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "09_Universo_Expandido/ferramentas"))
from pixel import Sprite, tom
from feras_secretas import quebranto, _gato, _poe

VINHO, PARRA, UVA = "#5a2a5e", "#5a7a4a", "#8a3a8e"


def quebrantopleno(q, v):
    return quebranto(q, "quebranto_pleno")


# ------------------------------------------------------------ Inferno Abissal
def _pena(s, x, y, d, q, rosa="#f09ab8"):
    """Asa de anjo, cor-de-rosa: três fileiras de pena, da ponta pro ombro."""
    for fila, (n, comp, larg, k) in enumerate(((9, 96, 7, -.22), (8, 70, 7, -.06), (6, 44, 7, .14))):
        for i in range(n):
            a = math.radians(-68 + i * (118 / n) + fila * 5 + (q * 3 if i < n / 2 else q))
            c = comp * (1 - .052 * i)
            px, py = x + d * math.cos(a) * c, y + math.sin(a) * c
            nx, ny = -math.sin(a) * larg, math.cos(a) * larg
            s.pol([(x, y), (x + d * (math.cos(a) * c * .62) + nx * d, y + math.sin(a) * c * .62 + ny), (px, py), (x + d * (math.cos(a) * c * .62) - nx * d, y + math.sin(a) * c * .62 - ny)], tom(rosa, k))
    s.lin([(x, y), (x + d * 14, y - 36), (x + d * 34, y - 82)], tom(rosa, .45), 6, True)


def _camada(w, h):
    return Sprite(w, h)


def _sobe(base, camada, dx=0, dy=0):
    """Contorna a camada antes de colar: é o que separa asa, cauda, corpo e arma numa figura grande."""
    camada.fim()
    return _poe(base, camada, dx, dy)


def _curva(pts, n=14):
    """Catmull-Rom: passa por todos os pontos, sem quina."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    r = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            r.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return r + [pts[-1]]


def _cauda_cromo(w, h, pts, lado, bulbo=None, r0=10, r1=5.5):
    """Um tentáculo que já foi o Cromo: pelo branco por fora, escama de serpente por dentro, costura vermelha e, na ponta, o ferrão."""
    s = _camada(w, h)
    pelo, esc, rubro = "#f2f0ec", "#7f929f", "#c0182a"
    c = _curva(pts)
    n = len(c)
    norm = []
    for i, (x, y) in enumerate(c):
        ax, ay = c[max(0, i - 1)]
        bx, by = c[min(n - 1, i + 1)]
        m = math.hypot(bx - ax, by - ay) or 1
        norm.append((-(by - ay) / m * lado, (bx - ax) / m * lado))
    raio = lambda i: r0 + (r1 - r0) * i / n
    pele = [(x + nx * raio(i), y + ny * raio(i)) for i, ((x, y), (nx, ny)) in enumerate(zip(c, norm))]
    dentro = [(x - nx * raio(i), y - ny * raio(i)) for i, ((x, y), (nx, ny)) in enumerate(zip(c, norm))]
    meio = [(x - nx * raio(i) * .15, y - ny * raio(i) * .15) for i, ((x, y), (nx, ny)) in enumerate(zip(c, norm))]
    s.pol(pele + dentro[::-1], pelo).pol(meio + dentro[::-1], esc)
    for i in range(3, n - 2, 4):                        # placas da barriga
        s.lin([meio[i], dentro[i]], tom(esc, -.45))
    for i in range(2, n - 2, 5):                        # tufos de pelo, arrepiados pra trás
        (x, y), (nx, ny), r = c[i], norm[i], raio(i)
        a, b = c[max(0, i - 3)]
        s.pol([(x + nx * r * .8, y + ny * r * .8), (a + nx * (r + 6), b + ny * (r + 6)), (a + nx * r * .7, b + ny * r * .7)], pelo)
    for i in range(4, n - 3, 3):                        # a costura
        (x, y), (nx, ny), r = c[i], norm[i], raio(i)
        s.lin([(x + nx * r * .12, y + ny * r * .12), (x + nx * r * .5, y + ny * r * .5)], rubro)
    s.lin([(x + nx * raio(i) * .3, y + ny * raio(i) * .3) for i, ((x, y), (nx, ny)) in enumerate(zip(c, norm))][3:-2], rubro)
    if bulbo:                                           # ferrão de escorpião, nas mesmas três cores das caudas da fera
        x, y = c[-1]
        dx, dy = x - c[-4][0], y - c[-4][1]
        m = math.hypot(dx, dy) or 1
        dx, dy = dx / m, dy / m
        s.el(x - 9, y - 9, x + 9, y + 9, bulbo).lin([(x - 5, y - 4), (x + 1, y - 6)], tom(bulbo, .5), 2)
        gx, gy = dx * .55 - (-dy) * lado * .85, dy * .55 - dx * lado * .85
        s.pol([(x - dy * 7 * lado, y + dx * 7 * lado), (x + dx * 13 - dy * 4 * lado, y + dy * 13 + dx * 4 * lado), (x + dx * 12 + gx * 18, y + dy * 12 + gy * 18), (x + dy * 6 * lado, y - dx * 6 * lado)], "#241a28")
        s.luz("#ff2a3a", (round(x + dx * 12 + gx * 15), round(y + dy * 12 + gy * 15)), (round(x + dx * 12 + gx * 12), round(y + dy * 12 + gy * 12)))
    return s


def _ceifacetro(k=1.0, q=0):
    """Cova-de-Garras: cetro embaixo, foice em cima. Preta, laranja e roxa, mais alta que o dono. O eixo do cabo passa em x = 62*k."""
    s = _camada(round(200 * k), round(214 * k))
    P = lambda *pts: [(a * k, b * k) for a, b in pts]
    e = lambda n: max(1, round(n * k))
    preto, lar, bra, roxo = "#16101c", "#e8661a", "#ffb03a", "#6a2a9a"
    # cabo: osso preto, torcido, com espinhos e a trepadeira roxa apertando
    s.lin(P((58, 206), (64, 160), (58, 118), (64, 66)), preto, e(10), True)
    for y in range(80, 204, 15):
        s.lin(P((53, y + 5), (69, y - 3)), roxo, e(4), True)
        d = 1 if (y // 15) % 2 else -1
        s.pol(P((61 + d * 4, y - 3), (61 + d * 15, y - 11), (61 + d * 4, y + 5)), preto)
    s.pol(P((50, 192), (72, 192), (66, 204), (61, 214), (55, 204)), lar).pol(P((46, 188), (76, 188), (70, 196), (52, 196)), preto)
    # lâmina: larga na raiz, dentada por dentro, quebrada nas costas
    costas = [(48, 60), (42, 34), (60, 40), (66, 14), (84, 26), (98, 4), (112, 20), (130, 8), (140, 26), (160, 22), (164, 42), (184, 50), (180, 68), (197, 104)]
    fio = [(180, 84), (172, 92), (164, 72), (152, 82), (144, 62), (130, 74), (122, 56), (106, 70), (98, 54), (84, 72), (74, 60)]
    s.pol(P(*costas, *fio), preto)
    s.pol(P((72, 46), (92, 34), (120, 32), (148, 42), (170, 62), (190, 94), (174, 76), (156, 62), (128, 52), (98, 48), (76, 56)), lar, False)
    s.pol(P((82, 45), (104, 39), (130, 42), (154, 54), (174, 74), (152, 60), (126, 49), (100, 45)), bra, False)
    for a, b in (((92, 34), (98, 50)), ((118, 32), (122, 52)), ((144, 40), (140, 58)), ((166, 58), (156, 66))):       # rachaduras
        s.lin(P(a, b), preto, e(3))
    s.lin(P((70, 62), (100, 56), (128, 60), (154, 72), (176, 90)), roxo, e(3))
    # contra-lâmina: três garras pra trás
    for a, b, c, d in ((46, 42, 6, 20), (44, 56, -2 + 2, 58), (50, 72, 26, 92)):
        s.pol(P((a + 6, b - 9), (c, d), (a + 8, b + 9)), preto).lin(P((a, b), (c + 5, d + (2 if d < 56 else -2))), lar, e(2))
    # o olho do cetro, numa boca de garras
    s.el(40 * k, 36 * k, 84 * k, 80 * k, preto).el(46 * k, 42 * k, 78 * k, 74 * k, roxo).el(50 * k, 46 * k, 74 * k, 70 * k, "#b04af0", False)
    s.pol(P((62, 43), (67, 58), (62, 73), (57, 58)), "#0c0612", False).lin(P((62, 47), (62, 69)), bra, e(2))
    for a in range(8):
        g = a * math.pi / 4 + .2
        s.pol(P((62 + math.cos(g - .22) * 23, 58 + math.sin(g - .22) * 23), (62 + math.cos(g) * 11, 58 + math.sin(g) * 11), (62 + math.cos(g + .22) * 23, 58 + math.sin(g + .22) * 23)), "#2c2036")
    s.luz("#fff0c0", *[(round(a * k), round(b * k)) for a, b in ((108, 41), (132, 45), (156, 57), (172, 74), (66, 50))])
    s.luz("#e0a0ff", *[(round(a * k), round(b * k)) for a, b in ((52, 56), (72, 62), (55, 100), (66, 145), (56, 175))])
    # pingos: o que ela cortou ainda não sabe
    for x, y in ((164, 100 + q * 4), (128, 86 + q * 6), (96, 82 + q * 3)):
        s.luz(lar, (round(x * k), round(y * k)), (round(x * k), round((y + 3) * k)))
    return s


def icarus_sentado():
    """Só a figura, pra cena do trono: 180x160, com o punho no queixo."""
    s = _corpo_icarus(0, True)
    s.lin([(40, 94), (48, 76), (63, 53)], "#9a5230", 11, True)
    s.el(58, 44, 73, 58, "#2a1018")
    for x, y in ((61, 45), (64, 43), (67, 43), (70, 44)):
        s.el(x - 2, y - 2, x + 2, y + 5, "#1c0c14")
    return s.fim()


def icarus(q, v):
    """Icarus Quebranto, duas vezes chamado: quase três metros, pele vermelha, chifre de touro, asa de anjo e as três caudas do Cromo."""
    W, H, X, Y = 356, 232, 62, 72                    # o corpo, desenhado em 180x160, entra neste ponto
    base = Sprite(W, H)
    for d, x in ((-1, X + 78), (1, X + 102)):
        a = _camada(W, H)
        _pena(a, x, Y + 64, d, q)
        _sobe(base, a)
    g = q * 3
    ax, ay = X + 90, Y + 100
    _sobe(base, _cauda_cromo(W, H, [(ax - 4, ay), (ax - 44, ay + 34), (ax - 86, ay + 20), (ax - 118, ay - 20), (ax - 120 + g, ay - 66), (ax - 98 + g, ay - 98)], 1, "#9a5230"))
    _sobe(base, _cauda_cromo(W, H, [(ax + 8, ay), (ax + 34, ay + 40), (ax + 70, ay + 48), (ax + 112, ay + 28), (ax + 138, ay - 6 - g), (ax + 132, ay - 42 - g)], -1, "#c8ccd8"))
    _sobe(base, _cauda_cromo(W, H, [(ax - 8, ay + 6), (ax - 34, ay + 46), (ax - 76, ay + 50), (ax - 112, ay + 36), (ax - 132 , ay + 8 - g)], 1, "#b02a3a", 9, 5.5))
    _sobe(base, _corpo_icarus(q), X, Y)
    f = _ceifacetro(1.0, q)
    _sobe(base, f, X + 88, 4 - q)
    m = _camada(24, 20)                              # a mão fecha por cima do cabo
    m.el(2, 2, 20, 17, "#dce0ec")
    for i in range(4):
        m.lin([(4 + i * 4, 6), (3 + i * 4, 15)], "#8a92a8")
    _sobe(base, m, X + 139, Y + 74 - q)
    return base.img


def _corpo_icarus(q, sentado=False):
    """sentado: no trono, perna cruzada, queixo no punho e a cara de quem já ganhou."""
    s = _camada(180, 160)
    pele, barba, noite, ouro = "#b8282e", "#4a2a5a", "#2a1a30", "#e8a030"
    fe, pr, rubro = "#9a5230", "#dce0ec", "#ff4a5a"
    if sentado:
        s.pol([(60, 92), (120, 92), (134, 148), (122, 140), (112, 152), (98, 138), (84, 152), (70, 140), (56, 150), (48, 146)], noite).lin([(64, 96), (54, 142)], "#7a3aa8").lin([(116, 96), (128, 142)], "#7a3aa8")
        s.pol([(66, 94), (92, 94), (88, 112), (70, 114)], tom(pele, -.1)).pol([(66, 106), (84, 106), (80, 146), (66, 146)], tom(pele, -.2)).pol([(62, 144), (82, 144), (85, 154), (58, 154)], "#1a1218").lin([(72, 146), (72, 154)], ouro)
        s.pol([(88, 92), (114, 92), (118, 106), (96, 118), (74, 118), (72, 106)], pele).pol([(74, 106), (62, 108), (44, 120), (46, 130), (58, 126), (76, 118)], tom(pele, -.16)).pol([(46, 117), (36, 122), (34, 134), (44, 136), (52, 128)], "#1a1218").lin([(40, 124), (42, 134)], ouro)
        s.pol([(64, 58), (74, 50), (106, 50), (118, 58), (113, 96), (67, 96)], pele)
    else:
        # pernas: coxa de touro, casco rachado
        s.pol([(66, 146), (68, 122), (74, 100), (90, 100), (87, 124), (84, 146)], tom(pele, -.2)).pol([(94, 100), (108, 100), (113, 122), (114, 146), (96, 146), (94, 124)], tom(pele, -.2))
        for x in (64, 95):
            s.pol([(x, 144), (x + 20, 144), (x + 23, 153), (x - 3, 153)], "#1a1218").lin([(x + 10, 146), (x + 10, 153)], ouro)
    # manto em farrapo, tronco
    if not sentado:
        s.pol([(68, 92), (112, 92), (122, 132), (112, 122), (106, 138), (98, 120), (90, 140), (82, 120), (74, 138), (69, 122), (58, 132)], noite).lin([(70, 95), (62, 128)], "#7a3aa8").lin([(110, 95), (118, 128)], "#7a3aa8")
    s.pol([(56, 56), (72, 48), (108, 48), (124, 56), (113, 94), (67, 94)], pele)
    s.pol([(74, 60), (89, 62), (88, 74), (74, 71)], tom(pele, .08)).pol([(91, 62), (106, 60), (106, 71), (92, 74)], tom(pele, .08))
    for y in (78, 84, 90):
        s.lin([(80, y), (88, y + 1)], tom(pele, -.4)).lin([(92, y + 1), (100, y)], tom(pele, -.4))
    s.lin([(90, 50), (89, 60), (91, 70), (89, 80), (90, 92)], "#ffb060", 2).luz("#fff0c0", (90, 54), (89, 62), (91, 71), (89, 81), (90, 89))
    s.ret(66, 91, 114, 97, ouro).el(83, 87, 97, 101, "#8d969e").lin([(86, 94), (93, 94)], "#9a5230", 2).luz("#fff4c0", (90, 98))   # fivela: a coleira do Cromo
    # braços
    if sentado:
        s.lin([(118, 62), (138, 78), (161, 87)], pele, 13, True).lin([(146, 81), (161, 87)], pr, 12, True)
        s.lin([(62, 62), (46, 80), (40, 94)], pele, 13, True)                 # cotovelo no braço do trono; o punho é desenhado por cima do rosto
    else:
        s.lin([(62, 60), (46, 74), (42, 90 + q)], pele, 13, True).lin([(118, 60), (134, 70), (148, 82 - q)], pele, 13, True)
        s.lin([(45, 80), (42, 91 + q)], fe, 12, True).lin([(136, 72), (148, 82 - q)], pr, 12, True)
        s.el(34, 88 + q, 50, 102 + q, "#2a1018")
        for a, b, c in ((36, 24, 108), (39, 31, 118), (43, 41, 122), (47, 50, 118), (50, 56, 107)):
            s.pol([(a - 2, 97 + q), (a + 3, 98 + q), (b, c + q)], "#1c0c14").luz(rubro, (b, c + q))
    s.el(52, 48, 72, 66, "#8d969e").el(108, 48, 128, 66, "#8d969e")
    for x in (56, 63, 68, 112, 118, 124):
        s.px("#e4ecf0", (x, 53))
    for x, d in ((58, -1), (122, 1)):
        s.pol([(x - 4, 52), (x + d * 9, 34), (x + 5, 52)], "#3a2c40")
    # cabeça: a mesma orelha, a mesma barba em trança, a mecha branca; a máscara fundiu com a pele
    s.pol([(74, 32), (60, 24), (73, 42)], pele).pol([(106, 32), (120, 24), (107, 42)], pele)
    for d, x in ((-1, 77), (1, 103)):                               # chifre de touro
        s.pol([(x - d * 3, 24), (x + d * 13, 21), (x + d * 25, 11), (x + d * 27, -2 + 2), (x + d * 33, 12), (x + d * 24, 27), (x + d * 8, 33), (x - d * 2, 33)], "#2c2028")
        s.lin([(x + d * 4, 28), (x + d * 18, 24), (x + d * 28, 12)], "#6a5058", 1).luz("#ffb060", (x + d * 27, 1), (x + d * 28, 4))
    s.ret(74, 20, 106, 44, pele)
    s.pol([(73, 38), (107, 38), (109, 50), (101, 58), (98, 70), (93, 60), (90, 75), (87, 60), (82, 70), (79, 58), (71, 50)], barba)
    s.ret(81, 63, 83, 64, ouro, False).ret(97, 63, 99, 64, ouro, False).ret(89, 68, 91, 69, ouro, False)
    s.pol([(104, 22), (110, 24), (112, 40), (109, 54), (113, 68), (105, 56), (103, 40)], "#f0f0f8")
    s.pol([(76, 22), (90, 21), (89, 40), (78, 36)], tom(fe, -.08)).pol([(90, 21), (104, 22), (102, 36), (89, 40)], tom(pr, -.08))
    if sentado:                                                     # pálpebra a meio, sobrancelha em pé, um canto só da boca
        s.ret(78, 29, 87, 34, "#120608", False).ret(93, 29, 102, 34, "#120608", False).ret(78, 28, 87, 31, tom(fe, -.3), False).ret(93, 27, 102, 30, tom(pr, -.3), False)
        s.luz("#ffd84a", (83, 32), (84, 32), (83, 33), (84, 33), (98, 31), (99, 31), (98, 32), (99, 32), (98, 33)).lin([(77, 27), (86, 27)], "#2a0e10", 2).lin([(92, 25), (102, 22)], "#2a3044", 2)
        s.lin([(80, 44), (88, 46), (95, 44), (101, 39)], "#12060a", 2).pol([(94, 45), (97, 44), (96, 49)], "#f8f4e8", False).px("#e8b0a0", (102, 38), (103, 37))
    else:
        s.pol([(78, 28), (87, 32), (86, 35), (78, 32)], "#120608", False).pol([(102, 28), (93, 32), (94, 35), (102, 32)], "#120608", False)
        s.luz("#ffd84a", (82, 31), (83, 31), (84, 32), (83, 32), (96, 32), (97, 31), (98, 31), (97, 32)).luz("#ffffff", (83, 31), (97, 31))
        s.pol([(80, 41), (100, 41), (97, 48), (90, 50), (83, 48)], "#2a0810", False)
        for x in (81, 85, 89, 93, 97):
            s.pol([(x, 41), (x + 3, 41), (x + 1, 46)], "#f8f4e8", False)
    s.lin([(90, 20), (89, 28), (91, 34), (89, 40)], rubro).luz("#ffd0c0", (90, 24), (90, 32))
    # a coroa das duas casas, agora inteira
    s.pol([(72, 18), (70, 5), (78, 13), (83, 1), (90, 12), (97, 1), (102, 13), (110, 5), (108, 18)], ouro).ret(72, 16, 108, 22, "#8d969e").px("#e4ecf0", (76, 19), (83, 19), (97, 19), (104, 19)).el(87, 15, 93, 22, "#a04ae0").luz("#f0d0ff", (89, 17), (90, 17))
    return s


def querubim(q, v):
    """O que bate à porta em Inferno Abissal. Alguém já foi bonito aqui dentro."""
    s = Sprite(74, 66)
    serafim = v == "serafim"
    pele, asa = ("#d86a5a", "#f09ab8") if not serafim else ("#8a2030", "#c85a8a")
    for d, x in ((-1, 32), (1, 42)):
        for k, (a, b, c, e) in enumerate(((30, 2, 24, 14), (34, 14, 25, 22), (30, 26, 19, 30))[:3]):
            s.pol([(x, 26), (x + d * a, b + q * 4), (x + d * c, e + q * 3), (x + d * 4, 34)], tom(asa, -.1 * k))
        if serafim:
            s.pol([(x, 34), (x + d * 24, 48 - q * 3), (x + d * 12, 52), (x, 42)], tom(asa, -.35))
    s.pol([(28, 26), (46, 26), (49, 46), (42, 56), (32, 56), (25, 46)], pele).lin([(37, 28), (37, 52)], tom(pele, -.45), 2)
    s.px("#f0e4d0", *[(33 + (i % 2) * 7, 30 + i * 3) for i in range(8)])
    s.lin([(28, 30), (18, 40), (20, 50 + q)], pele, 5, True).lin([(46, 30), (56, 38), (58, 28 - q)], pele, 5, True)
    s.lin([(59, 44 - q), (57, 6 - q)], "#2a1c34", 2, True).pol([(53, 10 - q), (57, 0), (62, 10 - q), (57, 13 - q)], "#e8762a")
    s.lin([(33, 54), (31, 63)], pele, 4, True).lin([(41, 54), (43, 63)], pele, 4, True)
    s.el(26, 6, 48, 28, pele).el(26, 4, 48, 14, "#e8c860").lin([(29, 11), (45, 11)], tom("#e8c860", -.4))
    for x in ((30, 40) if not serafim else (28, 35, 42)):
        s.el(x, 14, x + 5, 19, "#fff4e8", False).px("#c0182a", (x + 2, 16), (x + 3, 16), (x + 2, 17), (x + 3, 17))
    s.lin([(31, 23), (34, 25), (40, 25), (43, 23)], "#3a0810", 2).px("#fff8ec", (33, 24), (36, 25), (39, 25), (41, 24))
    s.luz("#ffd84a", *[(round(37 + math.cos(i * .7) * 13), round(3 + math.sin(i * .7) * 2.4)) for i in range(9)])
    return s.fim()


def arauto(q, v):
    """Arauto do Nome: um cobrador de impostos com um livro no lugar do peito e muitas bocas pra ler."""
    s = Sprite(58, 78)
    m = "#3a1c30"
    s.pol([(18, 24), (40, 24), (52, 74), (6, 74)], m).pol([(24, 26), (34, 26), (38, 74), (20, 74)], tom(m, -.3), False)
    for x in (8, 18, 30, 42):
        s.pol([(x, 72), (x + 8, 72), (x + 4, 77)], m)
    s.pol([(12, 38), (29, 42), (46, 38), (46, 58), (29, 62), (12, 58)], "#7a2430").pol([(14, 37), (29, 41), (29, 59), (14, 55)], "#f0e4c8").pol([(29, 41), (44, 37), (44, 55), (29, 59)], "#e0d2b0")
    for i in range(5):
        s.lin([(17, 42 + i * 3), (26, 44 + i * 3)], "#8a3a3a" if i % 2 else "#5a4a4a").lin([(32, 44 + i * 3), (41, 42 + i * 3)], "#5a4a4a")
    s.lin([(17, 28), (6, 40), (12, 50 + q)], m, 5, True).lin([(41, 28), (52, 38), (46, 48 - q)], m, 5, True)
    s.el(9, 47 + q, 15, 53 + q, "#c8584a").el(43, 45 - q, 49, 51 - q, "#c8584a").lin([(46, 46 - q), (54, 26 - q)], "#f4f0e8", 2).pol([(52, 28 - q), (57, 18 - q), (55, 30 - q)], "#f09ab8")
    s.el(17, 6, 41, 30, "#c8584a").pol([(15, 12), (12, 0), (22, 7)], "#2c2028").pol([(43, 12), (46, 0), (36, 7)], "#2c2028")
    for x, y, w in ((20, 11, 8), (30, 14, 8), (22, 20, 14)):
        s.el(x, y, x + w, y + 5 + q, "#2a0810", False).px("#fff8ec", *[(x + 1 + i * 2, y + 1) for i in range(w // 2)])
    s.luz("#ffb060", (20, 45), (24, 52), (36, 47), (40, 50))
    return s.fim()


def bocarra(q, v):
    """Portão-Boca: uma porta da Raiz que ficou aberta e aprendeu a mastigar."""
    s = Sprite(92, 82)
    p = "#4a3a44"
    s.pol([(4, 80), (8, 30), (24, 8), (46, 2), (68, 8), (84, 30), (88, 80)], p)
    s.pol([(18, 80), (20, 38), (32, 20), (46, 16), (60, 20), (72, 38), (74, 80)], "#1a0a12", False).pol([(28, 80), (32, 50), (46, 40), (60, 50), (64, 80)], "#a8241e", False).pol([(35, 80), (39, 62), (46, 56), (53, 62), (57, 80)], "#f0a03a", False)
    for i, (x, y) in enumerate(((21, 40), (26, 29), (34, 21), (43, 17), (52, 18), (60, 23), (67, 32))):
        s.pol([(x, y), (x + 6, y - 1), (x + 3 + (3 - i) * .6, y + 14 + q * 2)], "#ece0c8")
    for x in (22, 32, 44, 56, 65):
        s.pol([(x, 80), (x + 6, 80), (x + 3, 67 - q * 2)], "#ece0c8")
    for x, y in ((11, 40), (14, 56), (78, 36), (80, 54), (30, 9), (60, 8), (45, 7)):
        s.el(x - 3, y - 3, x + 3, y + 3, "#fff0c0", False).px("#c0182a", (x, y), (x + 1, y), (x, y + 1))
    s.lin([(44, 74), (38, 80), (24, 79)], "#d86a7a", 5, True)
    s.lin([(6, 60), (0, 66)], "#5a4030", 3).lin([(86, 62), (91, 70)], "#5a4030", 3).lin([(10, 30), (2, 20)], "#5a4030", 3)
    return s.fim()


# ------------------------------------------------------- Cemitério das Fadas
def conviva(q, v):
    """Conviva: cinza-esverdeado, forte demais, com presa e garra. Ainda usa a roupa do dia em que foi convidado."""
    grande = v in ("conviva_bigorna",)
    s = Sprite(72 if v != "conviva_bigorna" else 80, 70)
    c = {"conviva_alado": "#8aa08e", "conviva_bigorna": "#7a8478", "conviva_resto": "#a8a890"}.get(v, "#84987a")
    roupa = {"conviva_alado": "#5a3a6a", "conviva_bigorna": "#6a4a3a", "conviva_resto": "#6a6458"}.get(v, "#3a4a6a")
    dx = 4 if grande else 0
    if v == "conviva_alado":
        for d, x in ((-1, 30), (1, 42)):
            s.pol([(x, 26), (x + d * 24, 2 + q * 4), (x + d * 29, 14 + q * 4), (x + d * 20, 20 + q * 3), (x + d * 26, 30 + q * 2), (x + d * 12, 34)], "#a89ab0").lin([(x, 26), (x + d * 24, 4 + q * 4)], "#5a4a60").lin([(x, 27), (x + d * 25, 28 + q * 2)], "#5a4a60")
    s.pol([(24 + dx, 46), (34 + dx, 46), (30 + dx, 66), (21 + dx, 66)], tom(roupa, -.25)).pol([(37 + dx, 46), (47 + dx, 46), (52 + dx, 64 - q), (43 + dx, 66 - q)], tom(roupa, -.25))
    s.pol([(19 + dx, 64), (31 + dx, 64), (31 + dx, 69), (16 + dx, 69)], c).pol([(42 + dx, 63 - q), (53 + dx, 63 - q), (57 + dx, 68 - q), (42 + dx, 68 - q)], c)
    k = 5 if grande else 0
    s.pol([(17 + dx - k, 24), (54 + dx + k, 24), (48 + dx, 48), (23 + dx, 48)], c)
    s.pol([(17 + dx - k, 24), (27 + dx, 24), (32 + dx, 38), (28 + dx, 50), (22 + dx, 48)], roupa).pol([(54 + dx + k, 24), (45 + dx, 24), (40 + dx, 36), (44 + dx, 50), (49 + dx, 48)], roupa)
    for y in (34, 39, 44):
        s.lin([(31 + dx, y), (35 + dx, y + 1)], tom(c, -.4)).lin([(37 + dx, y + 1), (41 + dx, y)], tom(c, -.4))
    s.pol([(32 + dx, 27), (39 + dx, 26), (41 + dx, 32), (36 + dx, 35), (31 + dx, 32)], "#2a1014", False).luz("#c0182a", (35 + dx, 30), (36 + dx, 31), (37 + dx, 29))     # os dois furos no peito viraram um
    e = 11 if grande else 8
    s.lin([(19 + dx - k, 28), (9 + dx - k, 38), (10 + dx - k, 50 + q)], c, e, True).lin([(52 + dx + k, 28), (62 + dx + k, 36), (63 + dx + k, 24 - q)], c, e, True)
    for x, y, d in ((9 + dx - k, 53 + q, 1), (63 + dx + k, 20 - q, -1)):
        s.el(x - 5, y - 4, x + 5, y + 4, c)
        for a in (-4, 0, 4):
            s.pol([(x + a - 1, y + d * 2), (x + a + 2, y + d * 2), (x + a * 1.5, y + d * 12)], "#2a2a22")
    s.el(23 + dx, 4, 49 + dx, 28, c)
    s.pol([(27 + dx, 18), (47 + dx, 18), (45 + dx, 28), (37 + dx, 31), (29 + dx, 28)], "#3a0c14", False)
    for x in (28, 32, 36, 40, 44):
        s.pol([(x + dx, 18), (x + 3 + dx, 18), (x + 1 + dx, 23 + (x in (28, 44)) * 3)], "#f0ead0", False)
    for x in (31, 37, 42):
        s.pol([(x + dx, 29), (x + 3 + dx, 29), (x + 1 + dx, 25)], "#f0ead0", False)
    s.el(28 + dx, 9, 34 + dx, 15, "#1a1a14", False).el(39 + dx, 9, 45 + dx, 15, "#1a1a14", False)
    olho = "#e8ffb0" if v != "conviva_resto" else "#8a8a7a"
    s.luz(olho, (31 + dx, 12), (32 + dx, 12), (31 + dx, 11), (41 + dx, 12), (42 + dx, 12), (42 + dx, 11))
    if v == "conviva_alado":
        s.pol([(24, 14), (14, 9), (23, 20)], c).pol([(48, 14), (58, 9), (49, 20)], c).lin([(26, 5), (30, 2), (36, 4), (42, 1), (47, 5)], "#d8d8e8", 3, True)
    elif v == "conviva_bigorna":
        s.ret(25 + dx, 4, 47 + dx, 8, "#8d969e").px("#e4ecf0", (29 + dx, 6), (36 + dx, 6), (43 + dx, 6)).pol([(27 + dx, 27), (45 + dx, 27), (42 + dx, 40), (36 + dx, 34), (30 + dx, 40)], "#4a3a52")
        s.el(8, 20, 24, 32, "#8a5a3a").el(56, 20, 72, 32, "#8a5a3a")
    elif v == "conviva_resto":
        s.px("#e8e4d0", (26, 6), (27, 7), (45, 24), (24, 22), (20, 40), (50, 42), (12, 40), (60, 34)).lin([(24, 8), (31, 5)], "#e8e4d0", 2)
    else:
        s.pol([(24, 9), (27, 3), (36, 2), (45, 3), (48, 10), (42, 7), (30, 7)], "#3a2c24").pol([(33, 30), (39, 30), (38, 34), (34, 34)], "#c0182a").pol([(28, 31), (34, 33), (28, 36)], "#c0182a").pol([(44, 31), (38, 33), (44, 36)], "#c0182a")   # gravata de festa
    return s.fim()


def sineiro(q, v):
    """Sineiro: carrega o sino da torre nas costas. Onde ele toca, os outros vêm comer."""
    s = Sprite(74, 82)
    c = "#7e9074"
    s.pol([(12, 38), (16, 14), (26, 4), (44, 4), (54, 14), (58, 38), (64, 44), (6, 44)], "#a8803a").ret(6, 40, 64, 45, "#c89a4a").lin([(18, 18), (52, 18)], tom("#a8803a", -.4), 2).lin([(35, 6), (33, 16), (38, 24), (34, 34)], "#4a3414", 1)
    s.el(30, 40, 41, 51 + q * 2, "#5a4a3a").luz("#fff0b0", (20, 12), (21, 11), (18, 26), (17, 30))
    s.pol([(24, 50), (48, 50), (52, 68), (20, 68)], c).pol([(20, 66), (32, 66), (31, 80), (17, 80)], "#4a4450").pol([(40, 66), (52, 66), (55, 80), (41, 80)], "#4a4450")
    s.lin([(24, 54), (10, 50), (8, 40)], c, 6, True).lin([(48, 54), (62, 50), (64, 40)], c, 6, True)
    for x in (4, 8, 12, 60, 64, 68):
        s.pol([(x - 1, 40), (x + 2, 40), (x, 30)], "#2a2a22")
    s.el(26, 44, 47, 63, c).pol([(29, 55), (44, 55), (42, 63), (31, 63)], "#3a0c14", False)
    for x in (30, 34, 38, 41):
        s.pol([(x, 55), (x + 3, 55), (x + 1, 60)], "#f0ead0", False)
    s.lin([(28, 50), (34, 50)], "#1a1a14", 2).lin([(39, 50), (45, 50)], "#1a1a14", 2)       # olhos costurados
    s.px("#c0182a", (29, 52), (32, 52), (41, 52), (44, 52))
    for r in (3, 8):
        s.luz("#ffe08a", (2 + r // 3 - q, 22 - r), (70 - r // 3 + q, 22 - r), (4 - q, 14 - r), (69 + q, 14 - r))
    return s.fim()


def banquete(q, v):
    """O Banquete: a mesa comprida do palácio, e tudo o que se sentou nela e não se levantou mais."""
    s = Sprite(150, 96)
    c = "#84987a"
    for i, (x, y, t) in enumerate(((22, 34, 11), (44, 24, 13), (70, 16, 16), (98, 23, 13), (122, 33, 11))):     # cabeças
        y += (q if i % 2 else -q)
        cor = tom(c, (-.12, .06, 0, -.06, .1)[i])
        s.pol([(x - t, 58), (x - t * .7, y + 8), (x + t * .7, y + 8), (x + t, 58)], cor).el(x - t, y - t, x + t, y + t, cor)
        s.pol([(x - t * .7, y + t * .15), (x + t * .7, y + t * .15), (x + t * .5, y + t * .9), (x - t * .5, y + t * .9)], "#3a0c14", False)
        for a in (-.6, -.2, .2):
            s.pol([(x + t * a, y + t * .15), (x + t * (a + .35), y + t * .15), (x + t * (a + .17), y + t * .6)], "#f0ead0", False)
        s.el(x - t * .6, y - t * .5, x - t * .15, y - t * .05, "#1a1a14", False).el(x + t * .15, y - t * .5, x + t * .6, y - t * .05, "#1a1a14", False)
        s.luz("#e8ffb0", (round(x - t * .35), round(y - t * .28)), (round(x + t * .38), round(y - t * .28)))
    s.pol([(60, 6 - 2), (58, -2 + 2), (66, 4), (70, 0), (75, 4), (82, 0), (80, 7)], "#c8b060")
    s.pol([(6, 52), (144, 52), (149, 68), (1, 68)], "#6a4a34").pol([(8, 51), (142, 51), (146, 62), (4, 62)], "#e8e0d0").px("#8a2030", *[(14 + i * 11 % 130, 54 + i % 3 * 2) for i in range(22)])
    s.pol([(4, 61), (30, 61), (24, 74), (14, 68)], "#e8e0d0").pol([(118, 61), (146, 61), (138, 76), (128, 68)], "#e8e0d0")
    for x, k in ((20, 0), (48, 1), (76, 0), (104, 1), (130, 0)):             # as pernas da mesa são pernas
        g = q * 2 if k else 0
        s.lin([(x, 68), (x - 5, 80), (x - 1, 92 - g)], c, 7, True).pol([(x - 8, 90 - g), (x + 5, 90 - g), (x + 7, 95 - g), (x - 10, 95 - g)], c)
    for x, y, d in ((2, 58, -1), (147, 58, 1)):
        s.lin([(x + -d * 6, 58), (x, 40), (x - d * 6, 26 + q * 2)], c, 6, True)
        for a in (-4, 0, 4):
            s.pol([(x - d * 6 + a - 1, 27 + q * 2), (x - d * 6 + a + 2, 27 + q * 2), (x - d * 6 + a * 1.6, 14 + q * 2)], "#2a2a22")
    for x in (34, 60, 88, 112):
        s.el(x - 6, 52, x + 6, 58, "#c8ccd4").el(x - 3, 53, x + 3, 56, "#8a2030", False)
    s.ret(73, 44, 75, 53, "#f4f0e4").luz("#ffd84a", (74, 41), (74, 42), (73, 42 + q)).ret(98, 45, 100, 53, "#f4f0e4").luz("#ffd84a", (99, 42), (99, 43))
    return s.fim()


# ------------------------------------------------------ Roxo como o Vinho
def vindimador(q, v):
    """Vindimador: guarda do palácio, trançado de videira. Só abre passagem pra quem está na lista."""
    s = Sprite(60, 74)
    mut = v == "podador"
    ram, fol, uva = "#6a4a3a", "#5a7a4a" if not mut else "#7a8a3a", "#8a3a8e" if not mut else "#c84a7a"
    for x, k in ((22, 0), (36, q)):
        s.lin([(x, 46), (x - 2, 58), (x, 70 - k)], ram, 6, True).lin([(x, 70 - k), (x - 6, 73 - k)], ram, 3).lin([(x, 70 - k), (x + 6, 73 - k)], ram, 3)
    s.pol([(15, 22), (44, 22), (41, 50), (18, 50)], ram)
    for i in range(5):
        s.lin([(16 + i, 26 + i * 5), (28, 23 + i * 5), (43 - i, 28 + i * 5)], tom(ram, (-.3, .2)[i % 2]), 2)
    for x, y, r in ((18, 24, 7), (41, 24, 7), (29, 30, 5), (22, 48, 5), (38, 47, 5)):
        s.pol([(x - r, y), (x - r * .4, y - r * .6), (x, y - r), (x + r * .5, y - r * .5), (x + r, y), (x + r * .4, y + r * .6), (x, y + r), (x - r * .5, y + r * .5)], fol)
    s.lin([(16, 27), (7, 38), (9, 50 + q)], ram, 5, True).lin([(43, 27), (52, 36), (50, 46 - q)], ram, 5, True)
    if mut:
        s.pol([(48, 46 - q), (59, 18 - q), (56, 44 - q)], "#c8ccd8").pol([(50, 46 - q), (43, 16 - q), (54, 42 - q)], "#dce0ec").el(4, 48 + q, 14, 58 + q, ram).pol([(5, 56 + q), (2, 70 + q), (9, 58 + q)], "#dce0ec").pol([(10, 56 + q), (13, 70 + q), (14, 56 + q)], "#dce0ec")
    else:
        s.lin([(51, 70), (51, 8)], "#4a3428", 3, True).pol([(47, 12), (51, 0), (55, 12), (51, 16)], "#d8b45a").luz("#fff0b0", (50, 6))
    for x, y in ((28, 36), (31, 36), (34, 36), (29, 39), (33, 39), (31, 42)):
        s.el(x - 2, y - 2, x + 2, y + 2, uva)
    s.el(18, 3, 41, 25, ram).pol([(16, 9), (22, 2), (30, 0), (38, 2), (44, 9), (37, 8), (30, 11), (23, 8)], fol)
    for x, y in ((20, 7), (39, 7), (30, 4)):
        s.el(x - 2, y - 2, x + 2, y + 2, uva)
    s.luz("#ffe08a" if not mut else "#ff5a6a", (24, 14), (25, 14), (24, 15), (25, 15), (34, 14), (35, 14), (34, 15), (35, 15)).lin([(25, 20), (34, 20)], "#1c1010")
    return s.fim()


def barril(q, v):
    """Barril de Safra Ruim: o vinho lembra de alguém e quer sair."""
    s = Sprite(56, 58)
    m = "#7a4a34"
    s.el(6, 6, 50, 56, m).ret(9, 14, 47, 48, m).el(8, 6, 48, 18, tom(m, .15))
    for x in (17, 28, 39):
        s.lin([(x, 14), (x, 52)], tom(m, -.35))
    s.lin([(6, 21), (50, 21)], "#8d969e", 3).lin([(6, 45), (50, 45)], "#8d969e", 3)
    s.el(12, 6 - q, 44, 16, VINHO, False).el(20, 0 - q, 37, 13 - q, UVA).luz("#f0a0e8", (24, 4 - q), (25, 3 - q)).el(24, 5 - q, 27, 9 - q, "#1a0818", False).el(31, 5 - q, 34, 9 - q, "#1a0818", False)
    s.pol([(12, 27), (44, 27), (40, 41), (28, 44), (16, 41)], "#2a0c1c", False)
    for x in (13, 19, 25, 31, 37):
        s.pol([(x, 27), (x + 6, 27), (x + 3, 34)], "#d8b890", False)
    s.lin([(28, 38), (32, 48), (29, 57)], UVA, 5, True).lin([(12, 10), (4, 16 + q), (2, 26 + q)], UVA, 4, True).lin([(44, 10), (52, 17 - q), (54, 28 - q)], UVA, 4, True)
    s.px("#c87ac8", (3, 30), (54, 32), (29, 52), (9, 24))
    return s.fim()


def videira(q, v):
    """A Videira-Mãe: cresceu onde ele caiu. No tronco ainda dá pra ver o rosto, com as duas metades em paz."""
    s = Sprite(140, 124)
    tr, fol = "#5a4238", "#4a6a44"
    for pts in (((70, 116), (46, 112), (26, 118), (8, 114)), ((70, 116), (94, 113), (116, 119), (134, 115)), ((66, 112), (50, 120), (36, 122)), ((76, 112), (90, 121), (106, 122))):
        s.lin(pts, tr, 7, True)
    s.pol([(52, 118), (58, 88), (54, 62), (62, 44), (80, 44), (87, 62), (83, 88), (90, 118)], tr)
    for pts in (((64, 52), (44, 36), (24, 34), (12, 46 + q)), ((78, 52), (98, 34), (118, 34), (130, 48 - q)), ((68, 48), (58, 26), (44, 14)), ((74, 48), (84, 24), (100, 13)), ((70, 46), (71, 16))):
        s.lin(pts, tr, 6, True)
    for i, (x, y, r) in enumerate(((14, 38, 12), (30, 27, 14), (47, 15, 14), (70, 11, 15), (94, 14, 14), (112, 27, 14), (127, 40, 12), (58, 28, 11), (84, 28, 11), (40, 38, 9), (102, 40, 9))):
        s.pol([(x + math.cos(a * math.pi / 5) * r * (1 if a % 2 else .72), y + (q if i % 2 else 0) + math.sin(a * math.pi / 5) * r * (1 if a % 2 else .72)) for a in range(10)], tom(fol, (.0, .1, -.12)[i % 3]))
    for x, y in ((18, 52), (36, 46), (54, 42), (88, 43), (106, 49), (124, 55)):
        g = q if x % 4 else -q
        for a, b in ((-4, 0), (0, 0), (4, 0), (-2, 4), (2, 4), (0, 8)):
            s.el(x + a - 3, y + b - 3 + g, x + a + 3, y + b + 3 + g, UVA)
        s.luz("#f0b0f0", (x - 1, y - 1 + g))
    # o rosto que ficou
    s.el(56, 58, 85, 92, tom(tr, .12)).pol([(57, 66), (70, 60), (70, 90), (60, 86)], "#8a5a3c", False).pol([(70, 60), (84, 66), (81, 86), (70, 90)], "#a8a4a8", False).lin([(70, 58), (70, 91)], "#8a3a8e", 2)
    s.lin([(61, 72), (64, 74), (67, 72)], "#2a1810", 2).lin([(73, 72), (76, 74), (80, 72)], "#2a1a20", 2).lin([(64, 82), (70, 84), (77, 82)], "#2a1810", 1)
    s.pol([(56, 60), (54, 50), (61, 56), (66, 47), (70, 55), (75, 47), (80, 56), (87, 50), (85, 60)], "#8d969e")
    s.luz("#ffd8a0", (62, 78), (62, 80), (79, 78), (79, 80))
    s.pol([(98, 118), (100, 104), (102, 118)], "#e0d4b8").lin([(96, 108), (105, 108)], "#c8b898", 2)       # a espada, enterrada até o punho
    return s.fim()


def _flor(s, x, y, c):
    s.px(c, (x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)).px("#f0c040", (x, y))


def amaro(sentado=False):
    """Amaro Espinheiro, treze anos. Um menino humano: orelha, olho, mão e proporção de gente.

    O quarto de fada é a pele levemente roxa e as vinhas em flor; o quarto de feral, as presas e a cauda de lobo.
    """
    s = Sprite(96, 132)
    pele, pelo, cab, manto, vinha = "#d0a6b8", "#5c4a54", "#2e1c26", "#54205e", "#3f7a3e"
    # cauda de lobo, inteira à vista
    s.pol([(56, 86), (66, 90), (76, 84), (82, 72), (83, 58), (89, 66), (93, 80), (89, 96), (78, 106), (64, 106), (56, 98)], pelo).pol([(82, 72), (83, 58), (89, 66), (92, 78), (86, 80)], "#e8e0dc")
    for pts in (((62, 98), (74, 98), (84, 88)), ((60, 93), (72, 93), (80, 82))):
        s.lin(pts, tom(pelo, .3))
    for x, y in ((76, 106), (86, 99), (68, 107)):
        s.pol([(x - 3, y - 3), (x + 1, y + 4), (x + 4, y - 4)], pelo)
    if sentado:
        s.pol([(30, 46), (62, 46), (72, 96), (76, 118), (16, 118), (22, 96)], manto).pol([(17, 113), (75, 113), (77, 119), (15, 119)], "#eadfce").px("#2a1a2a", *[(19 + i * 6, 115 + i % 2) for i in range(9)])
        s.pol([(35, 82), (46, 82), (45, 98), (32, 98)], tom("#2e2a3a", .1)).pol([(46, 82), (57, 82), (62, 98), (48, 98)], tom("#2e2a3a", .1))
        s.pol([(33, 95), (44, 95), (43, 124), (34, 124)], "#2e2a3a").pol([(50, 95), (61, 95), (60, 124), (51, 124)], "#2e2a3a")
        s.pol([(33, 108), (44, 108), (44, 129), (28, 129), (30, 124)], "#46302a").pol([(50, 108), (61, 108), (64, 124), (66, 129), (50, 129)], "#46302a").lin([(33, 109), (44, 109)], "#d8b45a").lin([(50, 109), (61, 109)], "#d8b45a")
    else:
        # manto jogado nas costas
        s.pol([(30, 46), (62, 46), (70, 122), (22, 122)], manto).pol([(22, 118), (70, 118), (71, 124), (21, 124)], "#eadfce").px("#2a1a2a", *[(25 + i * 6, 120 + i % 2) for i in range(8)])
        # pernas e botas
        s.pol([(36, 82), (45, 82), (44, 122), (36, 122)], "#2e2a3a").pol([(47, 82), (56, 82), (56, 122), (48, 122)], "#2e2a3a")
        s.pol([(35, 106), (45, 106), (45, 127), (31, 127), (32, 122)], "#46302a").pol([(47, 106), (57, 106), (60, 122), (61, 127), (47, 127)], "#46302a").lin([(35, 107), (45, 107)], "#d8b45a").lin([(47, 107), (57, 107)], "#d8b45a")
    # tronco de menino: camisa sem manga, colete
    s.pol([(33, 47), (59, 47), (57, 68), (57, 86), (35, 86), (35, 68)], "#f0e8da").pol([(33, 47), (41, 47), (42, 86), (35, 86), (35, 68)], "#3a5444").pol([(59, 47), (51, 47), (50, 86), (57, 86), (57, 68)], "#3a5444").ret(35, 79, 57, 82, "#d8b45a").ret(44, 78, 48, 83, "#a88434")
    # braços nus
    s.lin([(32, 51), (27, 65), (28, 80)], pele, 7, True).lin([(60, 51), (65, 65), (64, 80)], pele, 7, True).el(24, 78, 32, 87, pele).el(60, 78, 68, 87, pele)
    s.el(28, 46, 37, 55, "#3a5444").el(55, 46, 64, 55, "#3a5444")
    for x in (25, 27, 29, 62, 64, 66):
        s.px(tom(pele, -.4), (x, 85), (x, 86))
    # pescoço e cabeça
    s.pol([(42, 38), (50, 38), (52, 48), (40, 48)], tom(pele, -.1)).el(30, 24, 35, 32, pele).el(57, 24, 62, 32, pele)
    s.pol([(33, 16), (59, 16), (59, 31), (55, 39), (49, 43), (43, 43), (37, 39), (33, 31)], pele)
    s.pol([(31, 28), (30, 16), (36, 8), (46, 6), (56, 8), (62, 16), (61, 28), (58, 20), (53, 17), (49, 21), (44, 16), (39, 21), (35, 20)], cab)
    s.ret(37, 25, 42, 28, "#f8f4ea", False).ret(50, 25, 55, 28, "#f8f4ea", False).ret(39, 25, 41, 28, "#4a2c1a", False).ret(51, 25, 53, 28, "#4a2c1a", False).px("#ffffff", (39, 25), (51, 25)).lin([(36, 24), (42, 24)], "#2e1c26").lin([(50, 24), (56, 24)], "#2e1c26")
    s.lin([(36, 21), (42, 22)], cab).lin([(50, 22), (56, 21)], cab).px(tom(pele, -.32), (46, 31), (47, 32), (45, 32)).px("#d88098", (37, 32), (38, 32), (54, 32), (55, 32))
    s.lin([(41, 36), (51, 36)], "#6a2436").px("#ffffff", (42, 37), (42, 38), (43, 37), (50, 37), (50, 38), (49, 37))      # presas
    # vinhas floridas subindo pelo corpo
    for pts in (((28, 84), (31, 78), (24, 72), (30, 66), (25, 60), (31, 54), (34, 49), (40, 47)), ((66, 82), (61, 76), (67, 70), (62, 63), (66, 57), (60, 51)), ((52, 47), (55, 41), (53, 38), (58, 34), (57, 28), (60, 24)), ((40, 86), (39, 94), (43, 101), (38, 108))):
        s.lin(pts, vinha, 1).px("#7ac06a", *[(round((a + c) / 2) + 1, round((b + d) / 2)) for (a, b), (c, d) in zip(pts, pts[1:])])
    for x, y, c in ((25, 72, "#f4a0d4"), (30, 65, "#ffffff"), (31, 53, "#f4a0d4"), (66, 70, "#ffffff"), (62, 62, "#f4a0d4"), (61, 77, "#f4a0d4"), (54, 41, "#f4a0d4"), (59, 30, "#ffffff"), (42, 100, "#f4a0d4"), (39, 48, "#ffffff")):
        _flor(s, x, y, c)
    # as armas divinas: o Toque do Delírio na mão esquerda dele (à direita de quem olha) e a Bênção de Baco no cinto
    s.lin([(64, 66), (64, 80)], "#7a4a78", 9, True).lin([(60, 66), (69, 65)], "#d8b45a", 2).lin([(60, 72), (69, 71)], "#d8b45a").el(59, 76, 70, 88, "#7a4a78").el(62, 79, 67, 84, "#d8b45a").px("#a02a5a", (64, 81), (65, 81), (64, 82), (65, 82))
    for i in range(4):
        s.lin([(60 + i * 3, 86), (60 + i * 3, 90)], "#5a3460", 2).px("#d8b45a", (60 + i * 3, 92), (60 + i * 3, 91)).luz("#d88af0", (60 + i * 3, 86))
    s.pol([(36, 82), (42, 82), (41, 98), (38, 104), (36, 98)], "#4a2a4e").lin([(36, 86), (42, 86)], "#d8b45a").lin([(34, 81), (44, 81)], "#8a6a3e", 3, True).lin([(39, 80), (40, 73)], "#6a4a2e", 3, True).el(37, 69, 43, 75, "#d8b45a").luz("#f0c0ff", (38, 70), (42, 71)).px("#5a7a4a", (33, 79), (45, 79))
    # coroa, um número maior que a cabeça
    s.pol([(31, 14), (29, 2), (37, 7), (41, 0), (46, 6), (51, 0), (55, 7), (63, 2), (61, 14)], "#d8b45a").lin([(31, 14), (40, 12), (52, 12), (61, 14)], vinha, 2, True)
    for x, y in ((35, 11), (46, 10), (57, 11)):
        s.el(x - 2, y - 2, x + 2, y + 2, UVA)
    if not sentado:                                      # na cena, o Cromo tem lugar próprio
        _poe(s, _gato(0), 0, 105)
    return s.fim()


# ------------------------------------------------------------ mais do Jardim
def mastim(q, v):
    """Mastim-de-Parra: arbusto podado em forma de cachorro. Fareja quem mentiu o próprio sobrenome."""
    s = Sprite(66, 46)
    f, g = "#4a6a3a", "#6a4a3a"
    for x, k in ((14, 0), (22, q), (40, q), (48, 0)):
        s.lin([(x, 28), (x - 1 + k, 36), (x + k, 43)], g, 4, True).ret(x - 1 + k, 41, x + 4 + k, 44, g)
    s.lin([(10, 22), (4, 14 - q), (6, 6 - q)], f, 4, True)
    for x, y, r in ((14, 23, 9), (24, 21, 9), (34, 22, 9), (43, 21, 9), (50, 14, 9)):
        s.pol([(x + math.cos(a * math.pi / 6) * r * (1 if a % 2 else .76), y + math.sin(a * math.pi / 6) * r * (1 if a % 2 else .76)) for a in range(12)], tom(f, .08 * (x % 3)))
    s.pol([(46, 8), (45, -1 + 2), (51, 6)], f).pol([(53, 13), (64, 16), (63, 24), (52, 23)], g).pol([(54, 20), (64, 20), (62, 23), (55, 23)], "#2a0c1c", False)
    for x in (55, 58, 61):
        s.pol([(x, 19), (x + 2, 19), (x + 1, 23)], "#e8dcc0", False)
    s.luz("#e060e0", (55, 13), (56, 13)).px(UVA, (12, 20), (20, 17), (29, 24), (38, 18), (46, 24), (24, 25)).px("#f4a8d8", (16, 27), (33, 17), (42, 26))
    return s.fim()


def mariposa(q, v):
    """Mariposa-Mexerico: cada asa repete, com a sua voz, a última coisa que você disse em particular."""
    s = Sprite(66, 54)
    k = q * 5
    for d, x in ((-1, 31), (1, 35)):
        s.pol([(x, 22), (x + d * 28, 4 + k), (x + d * 31, 20 + k), (x + d * 18, 30)], "#8a4a8e").pol([(x, 28), (x + d * 20, 32), (x + d * 22, 48 - k), (x + d * 6, 42)], "#6a3a7a")
        s.el(x + d * 20 - 5, 11 + k * .7, x + d * 20 + 5, 23 + k * .7, "#f0d8c0", False).pol([(x + d * 20 - 4, 15 + k * .7), (x + d * 20 + 4, 15 + k * .7), (x + d * 20, 21 + k * .7)], "#a02a4a", False)   # os ocelos são bocas
        s.px("#f4c8f0", (x + d * 12, 38), (x + d * 15, 41), (x + d * 9, 35))
    s.el(29, 16, 37, 46, "#c8a8b8").el(27, 9, 39, 21, "#d8bcc8").luz("#ffe08a", (30, 14), (31, 14), (35, 14), (36, 14))
    s.lin([(30, 10), (23, 2), (18, 4)], "#e8d0d8", 1).lin([(36, 10), (43, 2), (48, 4)], "#e8d0d8", 1)
    return s.fim()


def pretendente(q, v):
    """Pretendente de Mármore: estátua que jura ser o herdeiro verdadeiro. Tem trinta e uma, todas do mesmo pai."""
    s = Sprite(56, 76)
    m, h = "#d8d4dc", "#5a7a4a"
    s.ret(10, 66, 46, 75, "#a8a4b0").pol([(18, 30), (38, 30), (44, 68), (12, 68)], m).lin([(22, 40), (20, 66)], tom(m, -.3)).lin([(33, 40), (35, 66)], tom(m, -.3))
    s.lin([(20, 33), (12, 42), (16, 52)], m, 6, True).lin([(37, 33), (46, 26 - q), (47, 14 - q)], m, 6, True).pol([(45, 12 - q), (48, 0), (51, 12 - q)], "#d8b45a").lin([(44, 13 - q), (52, 13 - q)], "#d8b45a", 2)
    s.el(17, 8, 39, 32, m).pol([(17, 11), (18, 2), (23, 7), (28, 1), (33, 7), (38, 2), (39, 11)], "#d8b45a")
    s.lin([(22, 18), (26, 18)], "#6a6474", 2).lin([(31, 18), (35, 18)], "#6a6474", 2).lin([(25, 26), (32, 26)], "#6a6474").lin([(33, 9), (30, 15), (34, 21), (31, 27)], "#7a2a7e")
    s.lin([(13, 66), (18, 56), (15, 48), (22, 42)], h, 2).px("#f4a8d8", (18, 55), (15, 48), (21, 43)).luz("#e060e0", (24, 19), (33, 19))
    return s.fim()


# ----------------------------------------------------------- mais do Cemitério
def revoada(q, v):
    """Revoada de Dentes: cem corvos que comeram convivas e agora só querem o resto."""
    s = Sprite(76, 60)
    for i, (x, y, t) in enumerate(((14, 14, 8), (34, 8, 7), (56, 13, 8), (24, 28, 10), (48, 29, 11), (66, 33, 7), (12, 42, 7), (34, 46, 9), (57, 50, 7))):
        k = (q if i % 2 else 1 - q) * 5
        s.pol([(x, y), (x - t * 1.3, y - 6 + k), (x - t * .6, y + 2)], "#242a30").pol([(x, y), (x + t * 1.3, y - 6 + k), (x + t * .6, y + 2)], "#242a30").el(x - t * .4, y - t * .35, x + t * .4, y + t * .45, "#343c42")
        s.pol([(x - 2, y + 1), (x + 3, y + 1), (x + 1, y + 6)], "#f0ead0").luz("#d8ff90", (x - 1, y - 1), (x + 2, y - 1))
    return s.fim()


def noivapoco(q, v):
    """A Moça do Poço: mora na água do abrigo. Quem bebe sonha com ela, e quem sonha abre a porta."""
    s = Sprite(56, 84)
    s.el(3, 60, 53, 82, "#7a7a72").el(9, 62, 47, 74, "#16241f", False)
    for x in (4, 14, 26, 38, 47):
        s.lin([(x, 72), (x + 2, 80)], "#5a5a54")
    s.pol([(20, 34), (36, 34), (42, 70), (14, 70)], "#c8d0c0").lin([(24, 40), (21, 68)], "#9aa694").lin([(33, 40), (35, 68)], "#9aa694")
    s.lin([(21, 38), (10, 50), (7, 64 - q)], "#8aa08e", 4, True).lin([(35, 38), (46, 50), (49, 64 - q)], "#8aa08e", 4, True)
    s.el(17, 10, 39, 36, "#9ab09e").pol([(15, 46), (14, 16), (20, 6), (28, 4), (36, 6), (42, 16), (41, 46), (35, 30), (33, 14), (24, 14), (21, 30)], "#1c2624")
    s.el(23, 19, 27, 24, "#0c1210", False).el(30, 19, 34, 24, "#0c1210", False).luz("#9affc0", (25, 21), (32, 21)).pol([(25, 28), (32, 28), (30, 34), (27, 34)], "#2a1014", False)
    s.luz("#9ad8c8", (18, 74 - q), (38, 76 - q), (28, 78), (12, 70), (44, 71))
    return s.fim()


def carroca(q, v):
    """Carroça de Buscar: puxada por ninguém. Recolhe os caídos e devolve em pé."""
    s = Sprite(92, 60)
    m = "#5a4a3c"
    s.pol([(12, 26), (74, 26), (70, 44), (16, 44)], m).lin([(14, 32), (72, 32)], tom(m, -.4)).lin([(15, 38), (71, 38)], tom(m, -.4)).lin([(74, 38), (90, 30)], m, 3, True)
    for x, y, c in ((22, 24, "#84987a"), (36, 20, "#8aa08e"), (50, 23, "#7a8478"), (62, 21, "#84987a")):
        s.lin([(x, y + 6), (x - 4, y - 8 - q * 2)], c, 4, True).pol([(x - 8, y - 8 - q * 2), (x - 1, y - 8 - q * 2), (x - 5, y - 15 - q * 2)], "#2a2a22")
    s.el(28, 14, 42, 28, "#84987a").el(31, 19, 34, 23, "#1a1a14", False).el(37, 19, 40, 23, "#1a1a14", False).luz("#e8ffb0", (32, 21), (38, 21))
    for x in (24, 62):
        s.el(x - 13, 32, x + 13, 58, "#4a3a30").fura(x - 9, 36, x + 9, 54)
        for a in range(4):
            g = a * math.pi / 4 + q * .4
            s.lin([(x - math.cos(g) * 11, 45 - math.sin(g) * 11), (x + math.cos(g) * 11, 45 + math.sin(g) * 11)], "#4a3a30", 2)
    s.lin([(80, 34), (80, 12)], "#4a3a30", 2).el(76, 12, 84, 22, "#a8803a").luz("#d8ff90", (80, 17), (79, 16), (81, 18))
    return s.fim()


# ------------------------------------------------------------- mais do Inferno
def tourofornalha(q, v):
    """Touro-Fornalha: máquina de cerco com ventre de brasa e o hino do império no mugido."""
    s = Sprite(94, 68)
    f = "#4a3a44"
    for x, k in ((18, 0), (30, q * 2), (54, q * 2), (66, 0)):
        s.lin([(x, 40), (x - 2 + k, 52), (x + k, 64)], f, 8, True).ret(x - 5 + k, 61, x + 6 + k, 66, "#1a1218")
    s.pol([(8, 24), (24, 14), (58, 10), (76, 20), (74, 46), (12, 48)], f).pol([(24, 26), (52, 24), (50, 44), (26, 45)], "#c83a1e", False).pol([(30, 34), (46, 33), (45, 44), (31, 45)], "#ffb040", False)
    for x in (29, 35, 41, 47):
        s.lin([(x, 25), (x, 45)], "#241820", 2)
    s.el(60, 12, 86, 40, f).pol([(66, 16), (58, 4), (60, -2 + 2), (72, 12)], "#e8d8b8").pol([(80, 15), (90, 4), (92, 12), (84, 22)], "#e8d8b8").pol([(76, 26), (92, 30), (90, 40), (74, 40)], tom(f, .15))
    s.luz("#ffd84a", (75, 22), (76, 22), (76, 23)).luz("#ff7a3a", (88, 34), (89, 35)).lin([(8, 28), (2, 38), (5, 48 + q)], f, 2)
    for x in (18, 60):
        s.ret(x - 3, 4, x + 3, 16, "#2a1c24").luz("#ff9a4a", (x, 2 - 0), (x - 1, 3))
    return s.fim()


def cobrador(q, v):
    """Pescador de Nomes: tem um anzol pra cada letra."""
    s = Sprite(66, 80)
    m = "#6a2030"
    s.pol([(20, 26), (42, 26), (50, 74), (12, 74)], m).pol([(26, 28), (36, 28), (38, 74), (24, 74)], tom(m, -.4), False)
    s.lin([(41, 30), (52, 34), (58, 20 - q)], m, 5, True).lin([(56, 34 - q), (60, 0)], "#e8d8b8", 2).lin([(60, 1), (64, 20), (63, 44 + q)], "#e8a030").lin([(63, 44 + q), (61, 48 + q), (58, 46 + q)], "#c8ccd4", 2)
    s.lin([(21, 30), (10, 42), (12, 54)], m, 5, True).el(5, 52, 19, 66, "#8a6a4a")
    for x, y in ((8, 56), (12, 59), (15, 55)):
        s.luz("#ffe9b0", (x, y), (x + 1, y), (x, y + 1))
    s.pol([(16, 28), (18, 8), (31, 0), (44, 8), (46, 28), (31, 32)], tom(m, -.15)).pol([(22, 26), (24, 12), (31, 8), (38, 12), (40, 26), (31, 28)], "#0c060a", False).luz("#ff5a3a", (27, 17), (28, 17), (34, 17), (35, 17))
    for i, x in enumerate((18, 25, 32, 39)):
        s.lin([(x, 58), (x, 62)], "#c8ccd4").px("#c8ccd4", (x + 1, 63), (x + 2, 62))
    return s.fim()


# ------------------------------------------------------------------ os sete regentes de Icarus
# Cada um era alguém do próprio povo. Icarus deu o que pediram, e a marca dele é a
# mesma em todos: o aro de ferro e prata na testa e a costura vermelha no peito.
def _aro(s, x, y, w):
    s.ret(x, y, x + w, y + 4, "#8d969e").ret(x, y, x + w // 2, y + 4, "#9a5230", False).luz("#ff4a5a", (x + w // 2, y + 1), (x + w // 2, y + 2), (x + w // 2, y + 3))


def _costura(s, x, y0, y1):
    for y in range(y0, y1):
        s.px("#e02a3a", (x + (y // 3) % 2, y))
        if y % 5 == 0:
            s.px("#e02a3a", (x - 2, y), (x - 1, y), (x + 2, y), (x + 3, y))


def triluas(q, v):
    """Urrana. Uma loba que pediu pra matilha nunca mais se dividir. Tem três cabeças e uma lua presa nas costas."""
    s = Sprite(150, 122)
    p, j, e = "#5a4a5e", "#2e2436", "#c8a87e"
    s.el(38, 2, 112, 66, "#3a0c14").el(42, 6, 108, 62, "#8a1c22").el(50, 12, 74, 30, tom("#8a1c22", .18), False).el(80, 34, 98, 50, tom("#8a1c22", -.3), False)
    for a in range(0, 360, 30):
        r = math.radians(a)
        s.lin([(75 + math.cos(r) * 34, 34 + math.sin(r) * 30), (75 + math.cos(r) * 40, 34 + math.sin(r) * 36)], "#ff7a3a", 2)
    s.lin([(20, 86), (6, 66), (10, 44 + q)], j, 9, True).pol([(5, 48 + q), (12, 30 + q), (17, 48 + q)], "#e8e0d0")
    s.pol([(30, 66), (118, 60), (126, 86), (112, 100), (40, 102), (24, 88)], p).pol([(28, 70), (52, 58), (80, 54), (122, 60), (110, 76), (70, 74), (40, 84)], j)
    for x in (32, 50, 94, 112):
        s.lin([(x, 92), (x - 3, 106), (x + 1, 114)], p, 10, True).pol([(x - 8, 111), (x + 8, 111), (x + 10, 119), (x - 9, 119)], tom(p, -.25))
        for k in (-6, -1, 4):
            s.pol([(x + k, 117), (x + k + 3, 117), (x + k + 1, 121)], "#f0e8d8", False)
    cab = ((88, 46, -1), (114, 26, 0), (134, 56, 1))
    for x, y, _ in cab:
        s.lin([(106, 76), (x - 2, y + 10)], j, 17, True)
    for x, y, k in cab:
        s.pol([(x - 12, y - 2), (x - 13, y - 17), (x - 4, y - 8)], j).pol([(x + 10, y - 2), (x + 12, y - 17), (x + 3, y - 8)], j)
        s.el(x - 13, y - 9, x + 12, y + 13, p).pol([(x - 5, y + 2), (x + 11, y + 2), (x + 13, y + 11 + q), (x + 4, y + 17 + q), (x - 5, y + 13)], e if k else "#e8e0d0")
        s.ret(x + 5, y + 2, x + 10, y + 5, "#160c12", False).lin([(x - 3, y + 11), (x + 11, y + 10 + q)], "#2a0810", 2)
        s.px("#fff8ec", (x, y + 12), (x + 4, y + 12), (x + 8, y + 12), (x, y + 13), (x + 4, y + 13), (x + 8, y + 13))
        s.luz("#ffb03a", (x - 6, y), (x - 5, y), (x - 6, y + 1), (x + 5, y - 1), (x + 6, y - 1))
    _aro(s, 104, 15, 19)
    _costura(s, 74, 78, 101)
    return s.fim()


def ultimaversao(q, v):
    """Vértice. Uma androide que pediu pra nunca mais ser atualizada por ninguém. Ela é a torre."""
    s = Sprite(116, 150)
    b, m, l = "#e8e4ec", "#4a4458", "#ff3a4a"
    for i, x in enumerate((8, 22, 38, 74, 90, 104)):
        s.lin([(58, 96), (x, 122 + i % 2 * 6), (x + (-4 if x < 58 else 4), 147)], "#2a2634", 5, True)
    s.pol([(34, 78), (82, 78), (92, 146), (24, 146)], m)
    for y in range(84, 144, 8):
        for x in range(32, 84, 8):
            if 34 - (y - 78) * .14 < x < 80 + (y - 78) * .14:
                s.ret(x, y, x + 3, y + 4, ("#ffd070", "#ff6a5a", "#1c1824", "#1c1824")[(x * 3 + y * 5 + q * 8) // 8 % 4], False)
    s.pol([(36, 42), (80, 42), (84, 80), (32, 80)], b).pol([(46, 46), (70, 46), (66, 78), (50, 78)], "#2a2634").el(50, 52, 66, 68, "#5a0c18").el(54, 56, 62, 64, l, False).luz("#ffe0e0", (57, 59), (58, 59), (57, 60))
    for d, x in ((-1, 36), (1, 80)):
        s.el(x - 8, 38, x + 8, 54, b)
        s.lin([(x, 48), (x + d * 20, 34 - q), (x + d * 27, 12 + q)], b, 7, True).lin([(x, 60), (x + d * 20, 74), (x + d * 25, 96 + q)], b, 7, True)
        s.el(x + d * 20 - 3, 31 - q, x + d * 20 + 4, 38 - q, "#c0b8c8").el(x + d * 20 - 3, 71, x + d * 20 + 4, 78, "#c0b8c8")
        for k in (-5, 0, 5):
            s.lin([(x + d * 27, 12 + q), (x + d * 27 + k, 2 + q)], "#8a8496", 2).lin([(x + d * 25, 96 + q), (x + d * 25 + k, 106 + q)], "#8a8496", 2)
    s.lin([(58, 34), (58, 44)], "#8a8496", 9, True)
    s.pol([(40, 10), (76, 10), (78, 32), (66, 40), (50, 40), (38, 32)], b).ret(43, 14, 73, 32, "#14101c")
    s.lin([(47, 21), (54, 19)], l, 2).lin([(69, 21), (62, 19)], l, 2).lin([(50, 28), (66, 28)], l).px(l, *[(50 + i * 2, 27 - (i + q) % 3) for i in range(9)])
    for x, y in ((44, 1), (58, -3), (72, 1)):
        s.lin([(x, 10), (x, y + 4)], "#8a8496", 2).luz(l, (x, y + 4), (x, y + 5))
    _aro(s, 40, 8, 36)
    _costura(s, 58, 69, 80)
    return s.fim()


def milherancas(q, v):
    """O Areal. Um teiú inventariante que pediu pra herdar também. Herdou os dezenove reis."""
    s = Sprite(150, 118)
    o, a, f = "#d8a83a", "#4a7a8a", "#f0e4c4"
    s.lin([(34, 88), (16, 96), (6, 84), (14, 70 + q)], o, 12, True).lin([(14, 70 + q), (22, 62 + q)], o, 6, True)
    s.pol([(30, 62), (100, 48), (118, 70), (104, 98), (42, 102), (24, 86)], o)
    for i in range(7):
        x = 36 + i * 10
        s.pol([(x, 58 - i * 1.4), (x + 7, 40 - i * 3 - q), (x + 12, 56 - i * 1.4)], "#e8622a").pol([(x + 3, 56 - i * 1.4), (x + 7, 46 - i * 3), (x + 9, 55 - i * 1.4)], "#ffd070", False)
    for y, k in ((66, 0), (76, 3), (86, 1)):                       # faixas de múmia
        s.lin([(28 + k, y + 8), (60, y + 2), (110 - k, y - 6)], f, 4, True)
    for x, y in ((34, 98), (56, 100), (86, 98), (104, 92)):
        s.lin([(x, y - 8), (x - 4, y + 10)], tom(o, -.1), 11, True).pol([(x - 13, y + 8), (x + 5, y + 8), (x + 8, y + 16), (x - 14, y + 16)], tom(o, -.25))
    s.lin([(104, 66), (118, 42)], o, 22, True).pol([(100, 16), (136, 12), (146, 34), (140, 70), (128, 58), (110, 60), (98, 72), (94, 38)], a)      # capelo
    for i in range(5):
        s.lin([(96 + i, 30 + i * 9), (108 - i, 30 + i * 8)], "#e8c860", 2).lin([(134, 28 + i * 8), (144 - i, 30 + i * 8)], "#e8c860", 2)
    s.pol([(108, 20), (132, 18), (148, 38), (146, 46 + q), (122, 50 + q), (108, 42)], o).lin([(120, 42 + q), (146, 40 + q)], "#3a1c10", 2)
    s.px("#fff8ec", *[(124 + i * 4, 43 + q) for i in range(6)]).el(118, 24, 127, 32, "#1c1014", False).luz("#ff8a3a", (121, 27), (122, 27), (123, 27), (122, 28), (122, 26))
    s.lin([(146, 40), (149, 43 - q)], "#d83a4a", 2)
    _aro(s, 109, 15, 22)
    for i in range(6):                                               # as máscaras que sobraram dos reis
        x, y = 44 + i * 11, 74 - i * 2 + (i % 2) * 9
        s.el(x - 5, y - 6, x + 5, y + 7, ("#e8d090", "#c8b0a0", "#a8c0b8")[i % 3]).px("#1a1014", (x - 2, y - 1), (x - 1, y - 1), (x + 2, y - 1), (x + 3, y - 1), (x - 1, y + 4), (x, y + 4 - i % 2), (x + 1, y + 4))
    _costura(s, 104, 58, 82)
    return s.fim()


def catraca(q, v):
    """Os Tralhares. Um goblin que pediu pra ser dono de alguma coisa. Agora é dono de tudo, e não pode soltar."""
    s = Sprite(146, 128)
    g, f, e = "#6aa03a", "#7a5a4a", "#8a929a"
    for d, x in ((-1, 44), (1, 102)):                                # guindastes
        s.lin([(x, 56), (x + d * 22, 20), (x + d * 34, 40 + q)], e, 7, True)
        for k in range(4):
            s.lin([(x + d * (4 + k * 5), 48 - k * 8), (x + d * (8 + k * 5), 46 - k * 8)], tom(e, -.4), 2)
        s.lin([(x + d * 34, 40 + q), (x + d * 34, 58 + q)], "#3a3438", 2).lin([(x + d * 34, 58 + q), (x + d * 39, 64 + q), (x + d * 33, 70 + q), (x + d * 28, 65 + q)], "#c8a040", 3, True)
        s.lin([(x, 70), (x + d * 20, 86), (x + d * 18, 104)], f, 12, True).el(x + d * 18 - 9, 98, x + d * 18 + 9, 114, e)
    s.pol([(38, 50), (108, 50), (118, 96), (104, 114), (42, 114), (28, 96)], f)
    for x, y, w, h, c in ((36, 58, 20, 14, "#a85a40"), (84, 54, 22, 18, "#5a7a8a"), (40, 78, 16, 18, "#c8a040"), (90, 80, 18, 16, "#7a8a5a"), (60, 96, 26, 14, "#8a6a9a")):
        s.ret(x, y, x + w, y + h, c).px("#1c1820", (x + 2, y + 2), (x + w - 2, y + 2), (x + 2, y + h - 2), (x + w - 2, y + h - 2))
    s.el(58, 66, 88, 94, "#2a2024").el(62, 70, 84, 90, "#e8622a", False).el(67, 75, 79, 86, "#ffd070", False)
    for i in range(8):
        a = i * math.tau / 8 + q * .2
        s.ret(73 + math.cos(a) * 15 - 2, 80 + math.sin(a) * 14 - 2, 73 + math.cos(a) * 15 + 2, 80 + math.sin(a) * 14 + 2, e)
    s.ret(46, 112, 64, 126, tom(f, -.2)).ret(82, 112, 100, 126, tom(f, -.2)).ret(42, 121, 66, 127, e).ret(80, 121, 104, 127, e)
    s.pol([(50, 34), (22, 22), (30, 36), (50, 44)], g).pol([(96, 34), (124, 22), (116, 36), (96, 44)], g).pol([(48, 35), (30, 27), (48, 40)], "#c86a6a", False).pol([(98, 35), (116, 27), (98, 40)], "#c86a6a", False)
    s.el(48, 18, 98, 58, g).el(68, 34, 80, 46, tom(g, -.12))
    s.el(54, 28, 68, 40, "#ffe08a").el(78, 28, 92, 40, "#ffe08a").el(59, 31, 64, 37, "#1c1014", False).el(83, 31, 88, 37, "#1c1014", False)
    s.pol([(56, 46), (90, 46), (84, 55 + q), (62, 55 + q)], "#2a0810")
    for i in range(6):
        s.pol([(58 + i * 5, 46), (62 + i * 5, 46), (60 + i * 5, 51)], "#f0c040" if i % 2 else "#f8f4e8", False)
    s.pol([(50, 20), (46, 2), (58, 12), (64, -2), (73, 10), (82, -2), (88, 12), (100, 2), (96, 20)], "#8a6a4a").px("#c8a040", (47, 4), (64, 2), (82, 2), (99, 4))
    _aro(s, 50, 18, 46)
    return s.fim()


def maestrina(q, v):
    """As Varandas. Uma alísia que pediu pra ninguém mais desafinar. Costurou a boca de todos, a dela primeiro."""
    s = Sprite(158, 132)
    p, v1, v2 = "#a8b8e0", "#5a5a9a", "#c84a6a"
    for d in (-1, 1):
        for k, (a, b) in enumerate(((66, -44), (74, -14), (62, 18))):
            x, y = 79 + d * 8, 56 + k * 5
            s.pol([(x, y - 6), (x + d * a * .5, y + b * .9 - 12 + q * 3), (x + d * a, y + b + q * 4), (x + d * a * .72, y + b * .55 + 12 + q * 2), (x + d * a * .4, y + b * .3 + 14), (x, y + 10)], tom(p, -.12 * k) if k != 1 else "#f0f4ff")
            for f in (.35, .55, .75):
                s.lin([(x + d * a * f, y + b * f - 6 + q * 2), (x + d * a * (f - .08), y + b * f * .7 + 9 + q * 2)], v1)
    for i in range(6):                                                  # o corpo é um funil de vento
        w = 26 - i * 4
        s.el(79 - w + math.sin(i + q) * 3, 80 + i * 8, 79 + w + math.sin(i + q) * 3, 91 + i * 8, tom(v1, i * .06), i < 5)
        s.lin([(79 - w + 4, 86 + i * 8), (79, 89 + i * 8), (79 + w - 4, 86 + i * 8)], p)
    s.pol([(64, 46), (94, 46), (102, 88), (56, 88)], "#2a2044").pol([(74, 46), (84, 46), (86, 86), (72, 86)], v2)
    s.lin([(66, 52), (48, 62), (40, 44 - q * 2)], p, 6, True).lin([(92, 52), (112, 58), (120, 34 + q * 2)], p, 6, True).lin([(120, 34 + q * 2), (134, 14 + q * 2)], "#f8f0e0", 2).luz("#ff5a7a", (134, 14 + q * 2), (135, 13 + q * 2))
    s.el(64, 20, 94, 50, p)
    for x, h in ((62, 16), (68, 8), (76, 2), (84, 6), (92, 14)):
        s.pol([(x - 4, 28), (x + (x - 78) * .4, h - q), (x + 6, 26)], "#f0f8ff")
    s.lin([(69, 34), (76, 35)], "#1c1428", 2).lin([(82, 35), (89, 34)], "#1c1428", 2)
    s.lin([(71, 43), (87, 43)], "#4a1020", 2)
    for x in range(72, 88, 3):
        s.lin([(x, 41), (x + 1, 45)], "#e02a3a")
    _aro(s, 64, 23, 30)
    _costura(s, 79, 50, 84)
    return s.fim()


def fervura(q, v):
    """O Mar-sem-Dono. Um mareano que pediu um mar que obedecesse. O mar obedeceu, e ferve."""
    s = Sprite(154, 130)
    a, b, l = "#a83a4a", "#e87a5a", "#ffb03a"
    for i, (x, y, x2, y2, x3, y3) in enumerate(((58, 88, 24, 112, 8, 88), (62, 94, 36, 126, 14, 122), (74, 98, 66, 122, 48, 126), (88, 98, 96, 124, 116, 124), (96, 92, 124, 124, 146, 116), (100, 86, 134, 106, 146, 78))):
        c = _curva(((x, y), ((x + x2) / 2, y2 - 6), (x2, y2), (x3, y3 + q * 3)), 10)
        for k in range(len(c) - 1):
            r = 8 - 6 * k / len(c)
            s.el(c[k][0] - r, c[k][1] - r, c[k][0] + r, c[k][1] + r, a, k % 5 == 0)
        for px, py in c[3::5]:
            s.el(px - 2, py - 1, px + 1, py + 2, "#f8d0b0", False)
    s.pol([(48, 40), (110, 40), (104, 92), (90, 104), (68, 104), (54, 92)], "#1c2c4a").pol([(70, 40), (88, 40), (86, 100), (72, 100)], b)
    for y in range(48, 96, 11):
        s.el(52 + (y - 40) * .06, y, 58 + (y - 40) * .06, y + 6, "#e8c040").el(100 - (y - 40) * .06, y, 106 - (y - 40) * .06, y + 6, "#e8c040")
    s.pol([(36, 36), (62, 34), (60, 48), (38, 50)], "#e8c040").pol([(122, 36), (96, 34), (98, 48), (120, 50)], "#e8c040")
    for x in range(38, 62, 4):
        s.lin([(x, 49), (x, 55)], "#c89a2a", 2).lin([(x + 60, 49), (x + 60, 55)], "#c89a2a", 2)
    s.lin([(42, 48), (28, 62), (22, 44 - q)], a, 9, True).lin([(116, 48), (132, 58), (138, 36 + q)], a, 9, True)
    s.lin([(138, 66 + q), (138, 2 + q)], "#8a929a", 3, True).lin([(126, 14 + q), (138, 2 + q), (150, 14 + q)], "#8a929a", 3, True).lin([(138, 66 + q), (128, 60 + q)], "#8a929a", 3, True).lin([(138, 66 + q), (148, 60 + q)], "#8a929a", 3, True)
    s.el(14, 32 - q, 30, 48 - q, a).pol([(14, 38 - q), (8, 26 - q), (20, 32 - q)], a)
    for d, x in ((-1, 62), (1, 96)):
        s.pol([(x, 14), (x + d * 18, 8 - q), (x + d * 14, 20), (x + d * 20, 30 + q), (x, 30)], b)
    s.el(60, 8, 98, 44, a).el(65, 18, 77, 28, "#1c0c14", False).el(82, 18, 94, 28, "#1c0c14", False).luz(l, (70, 22), (71, 22), (71, 23), (87, 22), (88, 22), (88, 23))
    s.pol([(66, 34), (92, 34), (88, 40 + q), (70, 40 + q)], "#2a0810").px("#fff8ec", *[(68 + i * 4, 35) for i in range(6)], *[(68 + i * 4, 36) for i in range(6)])
    s.pol([(48, 12), (79, -4), (110, 12), (100, 16), (58, 16)], "#14203a").lin([(58, 15), (100, 15)], "#e8c040", 2)
    _aro(s, 62, 15, 34)
    for x, y in ((48, 28), (112, 22), (30, 80), (126, 88), (80, 116)):
        s.el(x - 3, y - 3 - q * 2, x + 3, y + 3 - q * 2, "#f8e0d0").px("#ffffff", (x - 1, y - 1 - q * 2))
    _costura(s, 79, 46, 98)
    return s.fim()


def rainhaoutra(q, v):
    """A Fundura. A última rainha, que tinha aberto mão do trono. Icarus o devolveu, com ela dentro."""
    s = Sprite(168, 128)
    c, d1, m = "#5a3a78", "#2c1c44", "#ff9a3a"
    for i in range(5):                                                  # abdome cheio de ovos acesos
        x, r = 24 + i * 15, 27 - abs(i - 1) * 3
        s.el(x - r, 78 - r + (i % 2) * q, x + r, 78 + r + (i % 2) * q, c if i % 2 else tom(c, -.15))
    for x, y in ((14, 72), (24, 88), (32, 66), (42, 84), (52, 70), (60, 88), (20, 58), (72, 78)):
        s.el(x - 5, y - 6, x + 5, y + 6, "#ffcf7a").el(x - 2, y - 3, x + 2, y + 3, m, False)
    for a, (x1, y1, x2, y2) in enumerate(((44, 104, 30, 124), (66, 104, 60, 125), (96, 96, 98, 124), (116, 90, 128, 122), (124, 82, 154, 112))):
        s.lin([(88 + a * 6, 82), (x1 + (a > 2) * 8, y1 - 18), (x2, y2 + (a % 2) * q)], d1, 5, True)
    for y, k in ((24, 0), (40, 12)):
        s.pol([(100, 54), (66 - k, y - 10 - q * 3), (28 - k, y - q * 4), (44, y + 18), (84, 60)], "#d8a0c0" if k else "#f0c0d8").lin([(98, 54), (60, y + 2), (36 - k, y + 3 - q * 3)], "#a85a8a").lin([(84, 50), (62, y + 12)], "#a85a8a")
    s.el(84, 44, 124, 92, d1).pol([(92, 52), (116, 52), (112, 86), (96, 86)], c)
    for x2, y2 in ((150, 44), (158, 66)):
        s.lin([(116, 60), (138, 52 + (y2 - 44) * .6), (x2, y2 + q)], c, 6, True).pol([(x2 - 3, y2 + q), (x2 + 8, y2 - 14 + q), (x2 + 4, y2 + 5 + q)], "#e8d8c0")
    s.el(100, 10, 138, 50, c).pol([(102, 16), (92, -2), (110, 10)], d1).pol([(134, 16), (146, -2), (126, 10)], d1).pol([(114, 12), (119, -6), (124, 12)], "#ffcf7a")
    for x, y, r in ((108, 24, 6), (128, 24, 6), (113, 34, 3), (124, 34, 3)):
        s.el(x - r, y - r, x + r, y + r, "#1a0c14", False).luz(m, (x - 1, y - 1), (x, y - 1), (x - 1, y))
    s.pol([(108, 42), (102, 56 + q), (114, 48)], "#e8d8c0").pol([(128, 42), (134, 56 + q), (122, 48)], "#e8d8c0")
    _aro(s, 103, 14, 32)
    _costura(s, 104, 54, 86)
    return s.fim()


def cova_de_garras():
    return _ceifacetro(1.0).fim()


FIGURAS = {"amaro": amaro, "cova_de_garras": cova_de_garras}
DESENHO = {k: v for k, v in globals().items() if callable(v) and getattr(v, "__module__", "") == __name__ and not k.startswith("_") and k not in (*FIGURAS, "icarus_sentado")}
