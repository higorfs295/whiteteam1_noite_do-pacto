"""
Simula combates pra calibrar o orçamento de encontro. Uso: python3 simular.py [--secreto]

É um modelo simples: ninguém usa cláusula, posição ou plano; o grupo concentra
os golpes e os monstros batem em alguém ao acaso. Serve pra comparar encontros
entre si, não pra prever uma mesa de verdade.
"""
import random
import re
import sys
from regras import OFICIOS, dominio, vida, tinta, ficha_monstro

GRUPO = [("bombas", 1, 1, 3, 8), ("lamina", 2, 1, 3, 8), ("quebra", -1, 2, 1, 6), ("escriba", 0, 0, 1, 6)]   # ofício, Corpo, Passo, armadura, dado


def rola(d, rnd):
    n, f, b = re.match(r"(\d+)d(\d+)\+?(\d+)?", d).groups()
    return sum(rnd.randint(1, int(f)) for _ in range(int(n))) + int(b or 0)


def combate(nivel, nds, rnd, ritmo=0):
    """ritmo > 0: os monstros entram um a um, a cada `ritmo` rodadas ou quando um cai (as gárgulas do Arco)."""
    g = []
    for of, corpo, passo, arm, dado in GRUPO:
        o = OFICIOS[of]
        atr = 2 + (nivel >= 4) + (nivel >= 8)
        g.append(dict(v=vida(o, corpo, nivel), m=vida(o, corpo, nivel), d=10 + passo + arm, a=atr + dominio(nivel), dado=dado, b=atr,
                      n=1 + (nivel >= 5) + (nivel >= 9), cura=tinta(o, nivel) if of == "escriba" else 0, of=of, fresta=(1 + (nivel >= 5) + (nivel >= 9)) if of == "quebra" else 0))
    ms = [dict(ficha_monstro(nd, "chefe" if p == "dono" or p.startswith("irado") else p), nd=nd, p=p) for nd, p in nds]
    for m in ms:
        if m["p"] == "irado ferido":                         # estava com um quarto; a vida do Cromo devolve metade
            m["p"], m["vida"] = "irado", m["vida"] * 3 // 4
        if m["p"] == "irado":                                # Quebranto depois da morte do Cromo
            m["defesa"] -= 2
    fila = []
    if ritmo:
        ms, fila = ms[:1], ms[1:]
    for r in range(1, 60):
        if fila and (r > 1 and (r - 1) % ritmo == 0 or not any(m["vida"] > 0 for m in ms)):
            ms.append(fila.pop(0))
        for p in g:
            vivos = [m for m in ms if m["vida"] > 0]
            if not vivos:
                break
            if p["v"] <= 0:
                continue
            if p["cura"]:                                  # Palavra certa em quem está pior
                pior = min(g, key=lambda q: q["v"] / q["m"])
                if pior["v"] < pior["m"] * .4:
                    pior["v"] = max(0, pior["v"]) + sum(rnd.randint(1, 8) for _ in range(p["n"])) + p["b"]
                    p["cura"] -= 1
            alvo = min(vivos, key=lambda m: m["vida"])
            d = rnd.randint(1, 20)
            boa = 3 if rnd.random() < .4 else 0            # Jogada Boa em 40% dos ataques
            if d == 20 or (d > 1 and d + p["a"] + boa >= alvo["defesa"]):
                dano = sum(rnd.randint(1, p["dado"]) for _ in range(p["n"] * (2 if d == 20 else 1))) + p["b"]
                if boa:
                    dano += sum(rnd.randint(1, 6) for _ in range(p["fresta"]))
                alvo["vida"] -= dano
        vivos = [m for m in ms if m["vida"] > 0]
        if not vivos and not fila:
            return True, r, sum(max(0, p["v"]) for p in g) / sum(p["m"] for p in g), sum(p["v"] <= 0 for p in g)
        for m in vivos:
            if m["p"] == "dono" and len(vivos) < len(ms):    # Quebranto vê o Cromo morrer: metade da Vida volta
                cheia = ficha_monstro(m["nd"], "chefe")["vida"]
                m["p"], m["vida"], m["defesa"] = "irado", min(cheia, m["vida"] + cheia // 2), m["defesa"] - 2
            for _ in range({"chefe": 2, "dono": 2, "irado": 3}.get(m["p"], 1)):
                de_pe = [p for p in g if p["v"] > 0]
                if not de_pe:
                    return False, r, 0, 4
                p = rnd.choice(de_pe)
                d = rnd.randint(1, 20)
                if d == 20 or (d > 1 and d + m["ataque"] >= p["d"]):
                    p["v"] -= rola(m["dano"], rnd)
            if m["p"] == "irado":
                m["vida"] -= 15                                 # o sangue dele ferve
    return False, 40, 0, 4


def relatorio(n=2000):
    rnd = random.Random(412)
    print("| Nível | Encontro | Soma de ND | Vitória | Rodadas | Vida que sobra | Caídos |\n|---|---|---|---|---|---|---|")
    casos = []
    for nv in (1, 3, 5, 7, 9):
        for f, nome in ((2, "leve"), (3, "justo"), (4, "duro"), (5, "cruel")):
            alvo, nds = nv * f, []
            while alvo > 0:                                # monstros de ND perto do nível
                x = min(alvo, max(1, nv))
                nds.append((x, rnd.choice(("agil", "bruto", "atirador"))))
                alvo -= x
            casos.append((nv, nome, nds))
    casos += [(3, "chefe: Bomba", [(4, "chefe")]), (6, "chefe: Mãe-Espinho", [(7, "chefe")]), (8, "chefe: Leviatã", [(9, "chefe")]), (10, "chefe: Tabelião", [(12, "chefe")])]
    for nv, nome, nds in casos:
        rs = [combate(nv, nds, rnd) for _ in range(n)]
        md = lambda i: sum(r[i] for r in rs) / n
        print(f"| {nv} | {nome} | {sum(x for x, _ in nds)} ({len(nds)}) | {md(0):.0%} | {md(1):.1f} | {md(2):.0%} | {md(3):.1f} |")


# Os três eventos do livro Portas Fechadas, na ordem em que aparecem
SECRETO = [
    ("Panda: corredor", 5, [(4, "agil")] * 2, 0), ("Panda: ala de ouro", 5, [(6, "guardiao"), (4, "agil")], 0),
    ("Panda: Cirurgião e Residente", 5, [(6, "bruto"), (5, "conjurador")], 0), ("Panda: o Diretor Clínico", 5, [(7, "chefe")], 0),
    ("Sete gárgulas, uma por rodada", 10, [(7, "bruto"), (7, "guardiao"), (7, "conjurador"), (7, "bruto"), (7, "atirador"), (7, "conjurador"), (8, "agil")], 1),
    ("Sete gárgulas, todas de uma vez", 10, [(7, "guardiao")] * 7, 0),
    ("Viveiro: primeira onda", 10, [(5, "enxame")] * 3 + [(6, "conjurador"), (6, "agil")], 0),
    ("Viveiro: segunda onda", 10, [(7, "guardiao"), (6, "bruto"), (6, "agil"), (6, "agil")], 0),
    ("Viveiro: terceira onda", 10, [(8, "bruto"), (8, "bruto"), (6, "conjurador"), (5, "enxame")], 0),
    ("O Forno", 10, [(8, "bruto")] * 2 + [(9, "guardiao"), (5, "enxame")], 0),
    ("A Garganta", 10, [(9, "agil")] * 2 + [(8, "bruto"), (6, "enxame")], 0),
    ("O Cemitério Aceso", 10, [(9, "conjurador")] * 2 + [(11, "guardiao"), (9, "agil"), (8, "bruto")], 0),
    ("Quebranto e Cromo, só no braço", 10, [(14, "dono"), (8, "agil")], 0), ("Quebranto sozinho, com o Cromo fora da luta", 10, [(14, "chefe")], 0),
    ("Quebranto irado, com a Vida cheia", 10, [(14, "irado")], 0), ("Quebranto irado, se estava com um quarto da Vida", 10, [(14, "irado ferido")], 0), ("Quebranto com nome e sem Cromo (como ND 12)", 10, [(12, "chefe")], 0),
]


def secreto(n=2000):
    rnd = random.Random(413)
    print("| Combate | Nível | Soma de ND | Vitória | Rodadas | Vida que sobra | Caídos |\n|---|---|---|---|---|---|---|")
    for nome, nv, nds, ritmo in SECRETO:
        rs = [combate(nv, nds, rnd, ritmo) for _ in range(n)]
        md = lambda i: sum(r[i] for r in rs) / n
        print(f"| {nome} | {nv} | {sum(x for x, _ in nds)} | {md(0):.0%} | {md(1):.1f} | {md(2):.0%} | {md(3):.1f} |")


if __name__ == "__main__":
    if "--secreto" in sys.argv:
        sys.exit(secreto())
    relatorio(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
