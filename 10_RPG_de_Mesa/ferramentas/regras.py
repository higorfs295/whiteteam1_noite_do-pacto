"""
regras.py — as contas do sistema Pacto & Brecha, num lugar só.

Os livros, as fichas, o bestiário e a simulação importam daqui. Se um número
mudar, muda em todos.
"""
import json
import math
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RPG = AQUI.parent
UNI = RPG.parent / "09_Universo_Expandido"


def ler(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


OFICIOS = {o["id"]: o for o in ler(RPG / "dados/oficios.json")}
CLAUSULAS = ler(RPG / "dados/clausulas.json")
EQUIP = ler(RPG / "dados/equipamento.json")
PRONTOS = ler(RPG / "dados/personagens.json")
PERICIAS = ler(RPG / "dados/pericias.json")
ANTECEDENTES = {a[0]: a for a in ler(RPG / "dados/antecedentes.json")}
TALENTOS = ler(RPG / "dados/talentos.json")
IMPLANTES = ler(RPG / "dados/implantes.json")
LINHAGENS = ler(UNI / "dados/linhagens.json")
HIBRIDOS = ler(UNI / "dados/hibridos.json")
TERRAS = {t["id"]: t for t in ler(UNI / "dados/terras.json")}
POVOS = {p["id"]: p for p in ler(UNI / "dados/povos.json")}
MONSTROS = ler(UNI / "dados/monstros.json")
SECRETOS = ler(UNI / "dados/monstros_secretos.json")   # só no livro Portas Fechadas
GRIMORIO = ler(RPG / "dados/grimorio.json")
REGIOES = {r["id"]: r for r in ler(UNI / "dados/regioes.json")}
ATRIBUTOS = list(PERICIAS)
ATR_DE = {p[0]: a for a, ps in PERICIAS.items() for p in ps}


# ---------------------------------------------------------------- personagens
def dominio(nivel):
    return 2 + (nivel >= 4) + (nivel >= 7) + (nivel >= 10)


def vida(of, corpo, nivel):
    return of["vida"] + corpo + (nivel - 1) * max(1, of["ganho"] + corpo)


def tinta(of, nivel):
    base, resto = of["tinta"].split(" + ")
    return int(base) + (nivel if resto == "nível" else nivel // 2)


def treinos(nivel, defeitos):
    """4 no começo, +1 por defeito além do primeiro, +1 nos níveis 3, 6 e 9."""
    return 4 + (defeitos - 1) + (nivel >= 3) + (nivel >= 6) + (nivel >= 9)


def pericia(p, nome):
    b = p["atr"][ATR_DE[nome]]
    b += 4 if nome in p["mestre"] else 2 if nome in p["treino"] else 0
    return b - (2 if nome in p["defeito"] else 0)


def bonus_canon(valor):
    """Nota de 1 a 20 da história original -> bônus do RPG (mesma conta do D&D)."""
    return math.floor((valor - 10) / 2)


def tipo_hibrido(a, b):
    """A mistura que tem nome, em qualquer ordem dos pais, ou None."""
    return next((h for h in HIBRIDOS["tipos"] if {h[2], h[3]} == {a, b}), None)


def nome_povo(p):
    h = p.get("hibrido")
    if not h:
        return POVOS[p["povo"]]["singular"]
    t = tipo_hibrido(p["povo"], h["com"])
    return t[1] if t else f"{POVOS[p['povo']]['singular']} e {POVOS[h['com']]['singular'].lower()}"


def tracos(p):
    """Traços na ficha. Híbrido: uma vantagem de cada lado (ou a do tipo) e o peso de um dos dois."""
    h = p.get("hibrido")
    if not h:
        return POVOS[p["povo"]]["traco"]
    t = tipo_hibrido(p["povo"], h["com"])
    um = lambda k, povo: [t[5], t[6]] if k == "t" else POVOS[povo]["traco"][k]
    return [um(h["a"], p["povo"]), um(h["b"], h["com"]), POVOS[h["peso"]]["traco"][2]]


def linhagem(p):
    ids = [p["povo"]] + ([p["hibrido"]["com"]] if p.get("hibrido") else [])
    return next(l for i in ids for l in LINHAGENS[i] if l[0] == p["linhagem"])


def do_caminho(p, nivel):
    c = next(c for c in OFICIOS[p["oficio"]]["caminhos"] if c[0] == p["caminho"])
    return [h for h in c[2] if h[0] <= nivel]


# ------------------------------------------------------------------- monstros
DANO = {1: "1d6+1", 2: "1d8+2", 3: "2d6+1", 4: "2d6+3", 5: "2d8+3", 6: "3d6+3", 7: "3d6+5", 8: "3d8+4", 9: "4d6+5", 10: "4d8+3", 11: "4d8+5", 12: "5d8+4",
        13: "6d8+4", 14: "6d8+7"}   # 13 e 14 só existem nos eventos secretos
PAPEL = {  # vida x, defesa +, ataque +, degrau de dano, deslocamento, resumo
    "bruto": (1.25, -1, 0, 1, 9, "Aguenta muito e bate forte. Fácil de acertar."),
    "agil": (.8, 2, 1, 0, 15, "Difícil de acertar, cai rápido."),
    "atirador": (.8, 0, 1, 0, 9, "Ataca de longe, a até 18 m."),
    "conjurador": (.75, 0, 1, 0, 9, "Atrapalha mais do que machuca. Vem primeiro na lista de alvos."),
    "enxame": (.8, 1, 0, 0, 9, "Com metade da Vida, causa metade do dano."),
    "guardiao": (1.1, 2, 0, -1, 6, "Protege os outros e ocupa espaço."),
    "chefe": (2.7, 1, 1, 0, 9, "Age duas vezes por rodada: no próprio turno e no fim da rodada."),
}


def media(d):
    n, r = d.split("d")
    f, b = (r.split("+") + ["0"])[:2]
    return int(n) * (int(f) + 1) / 2 + int(b)


def ficha_monstro(nd, papel):
    mv, md, ma, mg, desl, _ = PAPEL[papel]
    return dict(vida=round((6 + 8 * nd) * mv), defesa=11 + math.ceil(nd / 2) + md, ataque=2 + math.ceil(nd / 2) + ma,
                dano=DANO[min(14 if nd > 12 else 12, max(1, nd + mg))], desl=desl, cd=12 + nd // 2)
