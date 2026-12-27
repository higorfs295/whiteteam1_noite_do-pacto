"""
As contas dos três jogos. Uso: python3 contas.py

dados(jogo)  tabela de chance por rolagem, calculada exata (sem sorteio)
luta(jogo)   simulação: os quatro primeiros personagens prontos, que só batem e só se defendem

A simulação não conhece dom, talento, fraqueza, plano, fuga nem conversa. Serve pra
comparar uma criatura com a outra, não pra prever a sua mesa. Semente fixa.
"""
import json
import random
from itertools import product
from math import comb
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
N = 4000
pc = lambda x: "menos de 1%" if 0 < x < .005 else "mais de 99%" if .995 < x < 1 else f"{x * 100:.0f}%"
ler = lambda j: json.loads((RAIZ / j / "dados.json").read_text(encoding="utf-8"))


def tab(cab, linhas):
    return "\n".join(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + ["| " + " | ".join(map(str, l)) + " |" for l in linhas])


# ------------------------------------------------------------------ chances exatas
def cachos_ou_mais(n, k):
    return sum(comb(n, i) * (1 / 3) ** i * (2 / 3) ** (n - i) for i in range(k, n + 1))


def azeda(n, ruins=1):
    """Mais borra do que cachos. ruins = quantas faces são borra (1, ou 2 com Embriaguez)."""
    c, b = 2 / 6, ruins / 6
    return sum(comb(n, i) * comb(n - i, j) * c ** i * b ** j * (1 - c - b) ** (n - i - j) for i in range(n + 1) for j in range(i + 1, n - i + 1))


def maior(*faces):
    """(3 ou menos, 4 a 6, 7 ou mais) quando vale o maior dado."""
    ate = lambda v: __import__("math").prod(min(v, f) / f for f in faces)
    return ate(3), ate(6) - ate(3), 1 - ate(6)


def soma2d10(alvo, mod):
    return sum(a + b + mod >= alvo for a, b in product(range(1, 11), repeat=2)) / 100


def dados(jogo):
    if jogo.startswith("roxo"):
        return tab(["Dados", "1 cacho", "2 cachos", "3 cachos", "Azedar", "Azedar com Embriaguez 3 ou mais"],
                   [[n] + [pc(cachos_ou_mais(n, k)) if n >= k else "não dá" for k in (1, 2, 3)] + [pc(azeda(n)), pc(azeda(n, 2))] for n in range(1, 9)])
    if jogo.startswith("cemiterio"):
        nome = lambda f: " + ".join(f"d{x}" for x in f)
        return tab(["Você rola", "Piora", "Dá, com custo", "Dá certo"], [[nome(f)] + [pc(x) for x in maior(*f)] for f in ((6,), (6, 6), (8, 6), (8, 8), (10, 6), (10, 8), (10, 8, 6), (12, 8))])
    return tab(["Some aos dados", "Alvo 11", "Alvo 14", "Alvo 17", "Alvo 20"], [[f"+{m}"] + [pc(soma2d10(a, m)) for a in (11, 14, 17, 20)] for m in (0, 1, 2, 3, 4, 5, 6)])


# ------------------------------------------------------------------ simulação
def achata(monstros, campos):
    r = {}
    for m in monstros:
        r[m["id"]] = m
        for v in m.get("var", []):
            r[v["id"]] = {**m, **{k: v[k] for k in campos + ("nome", "id") if k in v}}
    return r


def luta_roxo(m, qtd, prontos, rnd):
    """Lâmina + Duelo ao atacar; o melhor entre Lâmina e Raiz + Fôlego ou Sangue-frio ao defender."""
    art = lambda p, a: next((int(x.split()[-1]) for x in p["artes"].split(", ") if x.startswith(a)), 0)
    pcs = [dict(atq=p["atr"][0] + art(p, "Duelo"), dfs=max(p["atr"][0] + art(p, "Acrobacia"), p["atr"][3] + max(art(p, "Fôlego"), art(p, "Sangue-frio"))), v=5 + (p["especie"] == "Juramentado") - (p["especie"] == "Taceiro")) for p in prontos]
    rola = lambda n: sum(rnd.random() < 1 / 3 for _ in range(n))
    inim = [m["corpo"]] * qtd
    for rod in range(1, 41):
        for p in pcs:
            if p["v"] > 0 and any(x > 0 for x in inim):
                i = next(k for k, x in enumerate(inim) if x > 0)
                c = rola(p["atq"])
                if c >= m["guarda"]:
                    inim[i] -= 1 + c - m["guarda"]
        if all(x <= 0 for x in inim):
            return True, rod, sum(p["v"] <= 0 for p in pcs)
        for x in inim:
            for _ in range((3 if m["papel"] == "chefe" else 1) if x > 0 else 0):
                vivos = [p for p in pcs if p["v"] > 0]
                if vivos:
                    a = rnd.choice(vivos)
                    a["v"] -= max(0, m["dano"] - rola(a["dfs"]))
        if all(p["v"] <= 0 for p in pcs):
            return False, rod, 4
    return False, 40, sum(p["v"] <= 0 for p in pcs)


def luta_cemiterio(m, qtd, prontos, rnd):
    """Força + arma d6 (Tatu usa pá); Pés + nada pra escapar. Garra no peito conta como baixa grave."""
    d = lambda *f: max(rnd.randint(1, x) for x in f)
    pcs = [dict(f=int(p["dados"][0][1:]), pe=int(p["dados"][1][1:]), v=6, preso=False) for p in prontos]
    inim, garra = [m["carne"]] * qtd, 0
    for rod in range(1, 41):
        atacou = set()
        for p in pcs:
            vivos = [k for k, x in enumerate(inim) if x > 0]
            if p["v"] <= 0 or not vivos:
                continue
            baixa = 2 if p["v"] <= 2 else 0
            r = d(p["f"] - baixa, 6)
            if p["preso"]:
                p["preso"] = r <= 3
                continue
            i = vivos[0]
            if r >= 4:
                inim[i] -= (1 if m["id"].startswith("salgado") else 2) if r >= 7 else 0 if m["id"] in ("conviva_bigorna", "salgado", "salgado_estatua") else 1
            if r < 7 and inim[i] > 0 and i not in atacou:
                atacou.add(i)
                golpe_cemiterio(m, p, d, baixa)
        if all(x <= 0 for x in inim):
            return True, rod, sum(p["v"] <= 0 for p in pcs) + garra
        for i, x in enumerate(inim):
            for _ in range(2 if m["papel"] == "chefe" or m["id"] == "nogente_praca" else 1):
                vivos = [p for p in pcs if p["v"] > 0]
                if x > 0 and i not in atacou and vivos:
                    golpe_cemiterio(m, rnd.choice(vivos), d, 0)
        for p in pcs:
            if p["preso"] and p["v"] > 0:
                p["segue"] = p.get("segue", 0) + 1
                if p["segue"] == 2:
                    garra += 1
            else:
                p["segue"] = 0
        if all(p["v"] <= 0 for p in pcs):
            return False, rod, 4
    return False, 40, 4


def golpe_cemiterio(m, p, d, baixa):
    r = d(p["pe"] - baixa)
    if r <= 6:
        p["v"] -= m["golpe"] if r <= 3 else max(1, m["golpe"] // 2)
        p["preso"] = p["preso"] or r <= 3


VIDA = {"Ferrolho": 6}      # povos que mudam a Vida inicial


def luta_inferno(m, qtd, prontos, rnd, grau=1, letras=0):
    d10 = lambda n=1: sum(rnd.randint(1, 10) for _ in range(n))
    def dano(t):
        a, _, b = t.partition("+")
        return d10(int(a.split("d")[0])) + int(b or 0)
    extra = (grau >= 2) + (grau >= 5)
    luta = {o["nome"]: 2 * (o["atr"] in ("Punho", "Asa")) for o in ler("inferno_abissal")["oficios"]}     # +2 de ofício só ajuda a bater se o ofício for de bater
    pcs = [dict(a=max(p["atr"][:3]) + extra + luta[p["oficio"]], d=max(p["atr"][1], p["atr"][3]) + extra, v=20 + 4 * p["atr"][3] + 4 * grau + VIDA.get(p["especie"], 0), fogo=0, letra=6) for p in prontos]
    alvo, vida = m["alvo"] - letras // 3, m["vida"] - 90 * (letras // 3)
    cheia = [p["v"] for p in pcs]
    inim, caidas = [max(20, vida)] * qtd, 0
    if qtd >= 3 and m["id"] == "querubim":
        alvo += 2

    def rola(p, mod):
        b, c = rnd.randint(1, 10), rnd.randint(1, 10)
        p["fogo"] = min(5, p["fogo"] + 1) if b > c else max(0, p["fogo"] - 1) if c > b else p["fogo"]
        t = b + c + mod
        if alvo - 3 <= t < alvo and p["fogo"]:
            p["fogo"] -= 1
            t += 3
        return t >= alvo
    for rod in range(1, 41):
        for p in pcs:
            vivos = [k for k, x in enumerate(inim) if x > 0]
            if p["v"] > 0 and vivos and rola(p, p["a"]):
                n = 1 + (grau >= 3) + (grau >= 5)
                if p["fogo"] >= 3:
                    p["fogo"] -= 1
                    n += 1
                inim[vivos[0]] -= d10(n)
        if all(x <= 0 for x in inim):
            return True, rod, caidas
        for x in inim:
            for _ in range({"chefe": 3, "regente": 2}.get(m["papel"], 1) if x > 0 else 0):
                vivos = [k for k, p in enumerate(pcs) if p["v"] > 0]
                if vivos:
                    k = rnd.choice(vivos)
                    if not rola(pcs[k], pcs[k]["d"]):
                        pcs[k]["v"] -= dano(m["dano"])
                        if pcs[k]["v"] <= 0:
                            caidas += 1
                            pcs[k]["letra"] -= 2 if m["id"] == "icarus" else 1
                            if pcs[k]["letra"] > 0:
                                pcs[k]["v"] = cheia[k] // 2
        if all(p["v"] <= 0 for p in pcs):
            return False, rod, caidas
    return False, 40, caidas


def roda(f, *a, **k):
    rnd = random.Random(7)
    a = [*a[:2], a[2][:4]]                       # sempre quatro, pra dar pra comparar
    r = [f(*a, rnd, **k) for _ in range(N)]
    return sum(x[0] for x in r) / N, sum(x[1] for x in r) / N, sum(x[2] for x in r) / N


def luta(jogo):
    D = ler(jogo)
    nota = f"\n\nQuatro personagens prontos contra a criatura, {N} vezes. **Eles só batem**: sem dom, talento, fraqueza nem fuga. Serve pra comparar."
    if jogo.startswith("roxo"):
        M = achata(D["monstros"] + D["secretos"], ("corpo", "guarda", "dano"))
        cenas = [("vindimador", 1), ("vindimador", 2), ("podador", 1), ("mastim", 2), ("cisne", 1), ("javali", 1), ("cortina", 1), ("raposa", 1), ("barril", 1), ("pretendente", 1), ("ponteira", 1), ("pretendente_primeiro", 1), ("saturnal", 1), ("videira", 1), ("kooka_colcha", 6), ("kooka_papao", 1), ("kooka", 1)]
        L = [[(f"{q} × " if q > 1 else "") + M[i]["nome"], *(lambda r: (pc(r[0]), f"{r[1]:.0f}", f"{r[2]:.1f}".replace(".", ",")))(roda(luta_roxo, M[i], q, D["prontos"]))] for i, q in cenas]
        return tab(["Contra", "Vencem", "Rodadas", "Caem, em média"], L) + nota
    if jogo.startswith("cemiterio"):
        M = achata(D["monstros"] + D["secretos"], ("carne", "golpe"))
        cenas = [("conviva_resto", 4), ("conviva", 1), ("conviva", 2), ("conviva", 4), ("conviva_farda", 2), ("conviva_bigorna", 1), ("aprendiz", 1), ("espiamuro", 1), ("gaioleiro", 1), ("matilha", 1), ("encharcado", 1), ("salgado", 1), ("nogente", 1), ("carroca", 1), ("sentinela", 1), ("sineiro", 1), ("nogente_praca", 1), ("banquete", 1), ("geminado", 1), ("geminado_acordo", 1), ("uivado", 3), ("lupercio", 1)]
        L = [[(f"{q} × " if q > 1 else "") + M[i]["nome"], *(lambda r: (pc(r[0]), f"{r[1]:.0f}", f"{r[2]:.1f}".replace(".", ",")))(roda(luta_cemiterio, M[i], q, D["prontos"]))] for i, q in cenas]
        return tab(["Contra", "Vencem", "Rodadas", "Baixas (caídos ou contagiados)"], L) + nota + " O Ruído de cada rodada, que chamaria mais deles, também ficou de fora."
    M = achata(D["monstros"] + D["regentes"], ("alvo", "vida", "dano"))
    cenas = [("querubim", 2, 1, 0), ("querubim", 4, 1, 0), ("papatripas", 1, 1, 0), ("papatripas", 2, 1, 0), ("harpia", 1, 2, 0), ("quimera", 1, 2, 0), ("engolechoro", 1, 2, 0), ("tigrelava_filhote", 1, 1, 0), ("tigrelava", 1, 2, 0), ("listraviva", 1, 2, 0), ("figueira", 1, 3, 0), ("dragaocarvao", 1, 4, 0), ("dentevulcao", 1, 5, 0), ("dentevulcao_extinto", 1, 4, 0), ("arauto", 1, 1, 0), ("cobrador", 1, 2, 0), ("serafim", 1, 2, 0), ("tourofornalha", 1, 3, 0), ("bocarra", 1, 3, 0),
             *((r["id"], 1, 4, 0) for r in D["regentes"]), ("icarus", 1, 6, 0), ("icarus", 1, 6, 6), ("icarus", 1, 6, 9), ("icarus", 1, 6, 12), ("icarus", 1, 6, 15)]
    L = [[(f"{q} × " if q > 1 else "") + M[i]["nome"] + (f", {l} letras riscadas" if i == "icarus" else ""), g, *(lambda r: (pc(r[0]), f"{r[1]:.0f}", f"{r[2]:.1f}".replace(".", ",")))(roda(luta_inferno, M[i], q, D["prontos"], grau=g, letras=l))] for i, q, g, l in cenas]
    return tab(["Contra", "Grau", "Vencem", "Rodadas", "Quedas (letras perdidas)"], L) + nota + " Usam Fogo quando falta pouco."


if __name__ == "__main__":
    for j in ("roxo_como_o_vinho", "cemiterio_das_fadas", "inferno_abissal"):
        print(f"\n## {j}\n\n{dados(j)}\n\n{luta(j)}")
