"""
Monta as duas telas que abrem com duplo clique, sem internet. Uso: python3 gerar_mesa.py

  mesa/Mesa_de_Dados.html        dados, iniciativa, relógio, tabelas e regras
  fichas/Ficha_de_Personagem.html  ficha que faz as contas, salva e imprime

Fontes e dados vão embutidos no próprio arquivo, pra poder mandar por mensagem.
"""
import base64
import json
from regras import GRIMORIO, SECRETOS, ANTECEDENTES, HIBRIDOS, IMPLANTES, LINHAGENS, TALENTOS, TERRAS, RPG, OFICIOS, CLAUSULAS, EQUIP, PERICIAS, POVOS, PRONTOS, MONSTROS, REGIOES, ficha_monstro, ler

MOD = RPG / "ferramentas/modelos"
T = ler(RPG / "dados/tabelas.json")
FONTES = RPG.parent / "08_Identidade_e_Creditos/Fontes"


def fonte(nome, arq, peso=400):
    tipo = "font/woff2" if arq.suffix == ".woff2" else "font/ttf"
    return f"@font-face{{font-family:{nome};font-weight:{peso};src:url(data:{tipo};base64,{base64.b64encode(arq.read_bytes()).decode()})}}"


def monta(modelo, fontes, dados, destino):
    h = (MOD / modelo).read_text(encoding="utf-8")
    js = (MOD / "dados.js").read_text(encoding="utf-8")
    j = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    for marca, valor in (("/*FONTES*/", "\n".join(fontes)), ("/*DADOSJS*/", js), ("/*JSON*/null", j)):
        assert marca in h, marca
        h = h.replace(marca, valor)
    destino.write_text(h, encoding="utf-8")
    print(destino.relative_to(RPG), f"{destino.stat().st_size / 1024:.0f} KB")


def tabela(cab, linhas):
    return "<table><tr>" + "".join(f"<th>{c}</th>" for c in cab) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas) + "</table>"


REGRAS = (
    "<h2>Dificuldades</h2>" + tabela(["CD", "É"], [(10, "Tranquila"), (13, "Média"), (16, "Difícil"), (19, "Muito difícil"), (22, "Absurda")]) +
    "<h2>Condições</h2>" + tabela(["Nome", "Efeito"], [("Abalado", "−3 em ataques e Vontade"), ("Caído", "+3 pra quem ataca de perto; levantar custa metade do movimento"), ("Envenenado", "−3 em Corpo e Passo"),
                                                         ("Exausto", "Sem reações, metade do deslocamento"), ("Marcado", "Não se esconde"), ("Ofuscado", "−3 em ataques; enxerga 3 m"), ("Preso", "Parado, −3 em Passo"), ("Indeferido", "−3 na próxima ação")]) +
    "<h2>Encontros, quatro personagens</h2>" + tabela(["Tipo", "Soma de ND"], [("Leve", "nível × 2"), ("Justo", "nível × 3"), ("Duro", "nível × 4"), ("Cruel", "nível × 5")]) +
    "<h2>Por um fio</h2><p>Com 0 de Vida, 1d20 sem bônus por turno. 10 ou mais é um sino a favor, 9 ou menos um contra. Três decidem. No terceiro contra, alguém pode oferecer um acordo.</p>"
    "<h2>A lei de cada terra</h2>" + tabela(["Terra", "Lei"], [(t["nome"], f"<b>{t['lei']}.</b> {t['falha']}") for t in TERRAS.values()]) +
    "<h2>Perseguição</h2><p>Sete casas, de 0 a 6; quem foge começa na 3. Cada lado diz o que faz e rola. Venceu, anda uma casa; por 5 ou mais, duas. Na 6 escapou, na 0 foi pego.</p>"
    "<h2>Disputa</h2><p>Firmeza: 3 + Vontade. Perdeu a rolagem, perde 1; se tocaram no que a pessoa quer de verdade, 2. Em 0 ela cede, menos no que disse que não abria mão.</p>"
    "<h2>Viagem</h2><p>Por etapa: Guia, Vigia, Provisão e Moral rolam contra CD 13 (16 se for hostil). Depois, 1d6 na tabela da terra.</p>"
    "<h2>Uma Brecha paga</h2><p>Rolar de novo, criar um detalhe plausível ou cortar pela metade o dano que acabou de sofrer.</p>")


def mesa():
    ms = []
    for m in MONSTROS + SECRETOS:
        for x in [m] + m["var"]:
            ms.append(dict(nome=x["nome"], nd=x["nd"], fraq=m["fraq"], **(dict(seg=1) if "evento" in m else {}), **ficha_monstro(x["nd"], x["papel"])))
    q = "Em qualquer lugar"
    tabs = [dict(grupo=q, nome="Uma aventura inteira", molde="# quer #. Porém, #. Em troca, #.", partes=list(T["gerador"].values())),
            dict(grupo=q, nome="Um lugar inteiro", molde="#, #. Dono: #. Só que #.", partes=list(T["lugar"].values()))]
    tabs += [dict(grupo=q, nome=n, itens=i) for n, i in (("Complicação", T["complicacoes"]), ("Letra miúda no contrato", T["clausulas"]), ("Relíquia", [f"{a}: {c}" for a, b, c in T["reliquias"]]),
             ("Maldição", [f"{m[0]} ({m[1]}). {m[3]} Saída: {m[4]}." for m in T["maldicoes"]]), ("Perigo do caminho", [f"{a} ({b}): {c}." for a, b, c in T["perigos"]]))]
    tabs += [dict(grupo="Nomes", nome=n, itens=[l[i] for l in T["nomes"]]) for i, n in enumerate(("Feérico", "Humano", "Ferrenho ou nomeado", "Mareano ou capivano", "Lugar das Cortes"))]
    tabs += [dict(grupo="Nomes", nome=n, itens=[l[i] for l in T["nomes2"]]) for i, n in enumerate(("Feral ou urranense", "Goblin", "Gente de Vértice", "Gente da Fundura", "Alísio", "Areal e mar"))]
    for k, terra in TERRAS.items():
        g = terra["nome"]
        tabs.append(dict(grupo=g, nome="Na viagem", itens=T["viagem"][k]))
        if k == "cortes":
            tabs += [dict(grupo=g, nome="Por que chamam vocês", itens=T["ganchos"]), dict(grupo=g, nome="Na rua de Nova Aurora", itens=T["rua"])]
        tabs += [dict(grupo=g, nome=f"Encontro: {REGIOES[r]['nome']}", itens=[f"{m['nome']} (ND {m['nd']})" for m in MONSTROS if r in m["bioma"] and not m.get("chefe")] + e) for r, e in T["encontros"].items() if REGIOES[r].get("terra", "cortes") == k]
        tabs.append(dict(grupo=g, nome="Facção que aparece", itens=[f"{a}. Quer: {b}. Oferece: {c}. Teme: {d}." for a, b, c, d in T["faccoes"][k]]))
    f = MOD / "fontes"
    monta("mesa.html", [fonte("Pixelify", f / "pixelify-sans-latin-400-normal.woff2"), fonte("Silkscreen", f / "silkscreen-latin-400-normal.woff2"),
                        fonte("Atkinson", f / "atkinson-hyperlegible-latin-400-normal.woff2"), fonte("Atkinson", f / "atkinson-hyperlegible-latin-700-normal.woff2", 700)],
          dict(monstros=sorted(ms, key=lambda m: (m["nd"], m["nome"])), tabelas=tabs, regras=REGRAS), RPG / "mesa/Mesa_de_Dados.html")


def ficha():
    monta("ficha.html", [fonte("Titillium", FONTES / "TitilliumWeb-Regular.ttf"), fonte("Titillium", FONTES / "TitilliumWeb-Bold.ttf", 700), fonte("Dosis", FONTES / "Dosis-Bold.ttf", 700)],
          dict(povos=[{k: p[k] for k in ("id", "singular", "traco")} | {"linhagens": [[a, c] for a, _, c in LINHAGENS[p["id"]]]} for p in POVOS.values()], tipos=[[h[1], h[2], h[3], h[5], h[6]] for h in HIBRIDOS["tipos"]],
               antecedentes=[[a[0], a[2], a[3], a[4]] for a in ANTECEDENTES.values()], talentos=TALENTOS, implantes=IMPLANTES, oficios=list(OFICIOS.values()), pericias=PERICIAS, clausulas=CLAUSULAS, herbario=GRIMORIO, armas=EQUIP["armas"], armaduras=EQUIP["armaduras"],
               prontos=[{k: v for k, v in p.items() if k != "canon"} for p in PRONTOS]), RPG / "fichas/Ficha_de_Personagem.html")


if __name__ == "__main__":
    mesa(), ficha()
