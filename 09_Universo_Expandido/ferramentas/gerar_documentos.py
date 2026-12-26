"""
Monta os documentos do cânone a partir de ../dados. Uso: python3 gerar_documentos.py

Gera: 02_Povos.md (povos, linhagens e híbridos), 03_Bestiario.md, 04_Lugares.md
(as oito terras), 05_Segredos.md e a cronologia
no fim de 01_Historia_do_Mundo.md. Não edite esses arquivos à mão: edite o JSON
(ou dados/segredos.md) e rode de novo.
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (R / "dados").glob("*.json")}
LUGAR = {r["id"]: r["nome"] for r in D["regioes"]}
POVO = {p["id"]: p["nome"] for p in D["povos"]} | {"hibrido": "Híbridos"}
SING = {p["id"]: p["singular"] for p in D["povos"]}
LINHAGEM_ARTE = {"feral": [(f"feral_{k}", n) for k, n in (("onca", "Onça"), ("urso", "Urso"), ("queixada", "Queixada"), ("hiena", "Hiena"), ("morcego", "Morcego"), ("sucuri", "Sucuri"))],
                 "goblin": [("hobgoblin", "Hobgoblin"), ("bichopapao", "Bicho-papão"), ("gremlin", "Gremlin")]}
AVISO = "<!-- Gerado por ferramentas/gerar_documentos.py a partir de dados/. Edite o JSON, não este arquivo. -->\n\n"


def grava(nome, txt):
    (R / nome).write_text(txt.rstrip() + "\n", encoding="utf-8")


def figura(i, alt, altura):
    return f'<img src="Arte/grandes/{i}.png" alt="{alt}" align="right" height="{altura}">'


def galeria(figs, por_linha=7):
    """Figuras com o nome embaixo. Tabela em HTML porque é o que o GitHub e o PDF mostram igual."""
    s = '<table class="galeria">\n'
    for k in range(0, len(figs), por_linha):
        s += "<tr>" + "".join(f'<td align="center" valign="bottom"><img src="Arte/grandes/{i}.png" alt="" height="80"><br><b>{n}</b></td>' for i, n in figs[k:k + por_linha]) + "<td></td>" * (por_linha - len(figs[k:k + por_linha])) + "</tr>\n"
    return s + "</table>\n"


def povos():
    nl, ht = sum(map(len, D["linhagens"].values())), D["hibridos"]["tipos"]
    t = AVISO + "# Os povos de Arrebol\n\n"
    novos = sum(p["origem"] == "novo" for p in D["povos"])
    t += (f"São {len(D['povos'])} povos inteligentes com {nl} linhagens, mais os híbridos, que podem nascer de qualquer par. Feéricos, humanos e o meio-fada já existiam na história original; "
          f"os outros {novos} povos são novos. Nenhum é \"do mal\": monstro, em Arrebol, é promessa quebrada, e povo é gente.\n\n")
    t += "| Povo | Onde vive | Linhagens |\n|---|---|---|\n"
    for p in D["povos"]:
        t += f"| [{p['nome']}](#{p['nome'].lower()}) | {p['terra']} | {', '.join(l[0] for l in D['linhagens'][p['id']])} |\n"
    t += f"| [Híbridos](#híbridos) | Em toda parte | {len(ht)} tipos com nome, e o resto |\n"
    t += "\n### Quem é quem\n\nOs povos, na ordem em que aparecem neste texto.\n\n" + galeria([(p["id"], p["nome"]) for p in D["povos"]])
    for p in D["povos"]:
        t += (f"\n<div class=\"entrada povo\">\n\n## {p['nome']}\n\n{figura(p['id'], p['singular'] + ' em pixel art', 170)}\n\n"
              f"<div class=\"dupla\">\n<div>\n\n*{p['resumo']}*\n\n**Corpo.** {p['corpo']}\n\n**Costumes.** {p['cultura']}\n\n</div>\n<div>\n\n**Linhagens**\n\n"
              + "\n".join(f"- **{n}.** {d}" for n, d, _ in D["linhagens"][p["id"]])
              + f"\n\n**Quanto vive.** {p['vive']}\n\n**Atrito.** {p['atrito']}\n\n</div>\n</div>\n")
        figs = LINHAGEM_ARTE.get(p["id"], [])
        if figs:
            t += "\n" + galeria(figs)
        t += "\n</div>\n"
    t += ("\n## Híbridos\n\n*Filhos de dois povos. É a coisa mais comum do mundo, e cada terra tem um nome bonito e um feio pra isso.*\n\n"
          "**Híbrido não é o mesmo que trocado.** Híbrido é uma ascendência: a pessoa tem dois povos no sangue. Trocado é uma história: alguém foi tirado do berço e outra criança ficou no lugar. "
          "Há trocado que é humano dos pés à cabeça e só foi criado por fada, e a maioria dos híbridos cresceu na casa em que nasceu, com os dois pais discutindo de quem ele puxou o nariz. "
          "Lírio Maré é as duas coisas, e muita gente nas Cortes confunde por causa de casos como o dela.\n\n### De onde vem um híbrido\n\n")
    t += "\n".join(f"- **{n}.** {x}" for n, x in D["hibridos"]["origens"]) + f"\n\n### {len(ht)} misturas que têm nome\n\nQualquer par é possível. Estas são só as que aparecem tanto que alguém batizou. Embaixo de cada nome vêm os dois povos da mistura.\n\n<div class=\"grade\">\n"
    for i, nome, x, y, desc, tn, tt in ht:
        t += f"\n<div class=\"item\">\n\n#### {nome}\n\n{figura(i, nome, 110)}\n\n**{SING[x]} + {SING[y].lower()}.** {desc}\n\n</div>\n"
    t += "\n</div>\n"
    grava("02_Povos.md", t)


def bestiario():
    ms = D["monstros"]
    nv = sum(len(m["var"]) for m in ms)
    t = AVISO + "# Bestiário de Arrebol\n\n"
    t += (f"{len(ms)} espécies e {nv} variantes e mutantes. Cada espécie nasceu de um tipo de promessa quebrada, e a frase vem "
          "em itálico no começo da ficha. Os mutantes são espécies que beberam néon demais.\n\n"
          "**ND** é o nível de desafio, de 1 a 12. As fichas de jogo com números ficam em [`10_RPG_de_Mesa`](../10_RPG_de_Mesa/).\n\n"
          "![Todas as figuras do universo](Arte/catalogo.png)\n\n| Espécie | ND | Onde aparece | Variantes |\n|---|---|---|---|\n")
    for m in ms:
        t += f"| {'**' + m['nome'] + '** (chefe)' if m.get('chefe') else m['nome']} | {m['nd']} | {', '.join(LUGAR[b] for b in m['bioma'])} | {', '.join(v['nome'] for v in m['var']) or '·'} |\n"
    for m in ms:
        t += (f"\n## {m['nome']}\n\n<img src=\"Arte/grandes/{m['id']}.png\" alt=\"{m['nome']}\" height=\"130\">\n\n*{m['promessa']}*\n\n{m['desc']}\n\n"
              f"- **Onde:** {', '.join(LUGAR[b] for b in m['bioma'])}{' (só à noite)' if m.get('noite') else ''}\n"
              f"- **Fraqueza:** {m['fraq']}\n- **O que deixa:** {m['saque']}\n")
        for v in m["var"]:
            t += f"\n### {v['nome']} · ND {v['nd']}\n\n<img src=\"Arte/grandes/{v['id']}.png\" alt=\"{v['nome']}\" height=\"130\">\n\n{v['muda']}\n"
    grava("03_Bestiario.md", t)


def lugares():
    t = AVISO + "# Os lugares de Arrebol\n\n![As oito terras de Arrebol](Mapas/Mapa_do_Mundo.png)\n\n"
    t += ("Arrebol tem oito terras conhecidas. As Cortes, onde fica Nova Aurora, são uma das menores: o mapa delas cabe cem vezes neste. "
          "O que muda de uma terra pra outra não é só a paisagem. **Cada uma tem o seu jeito de segurar a palavra dada**, e é isso que decide o que é crime, o que é casamento e o que vira monstro.\n\n"
          "| Terra | O que segura a palavra | Moeda | Que história combina |\n|---|---|---|---|\n")
    for x in D["terras"]:
        t += f"| [{x['nome']}](#{x['nome'].lower().replace(' ', '-')}) | {x['segura']} | {x['moeda']} | {x['historias']} |\n"
    t += "\nEscala do mapa-múndi: a barra vale 1.000 km. No mapa das Cortes, 100 km, uns quatro dias a pé. As ilhas sem nome ninguém mediu direito: são suas.\n"
    for x in D["terras"]:
        t += (f"\n## {x['nome']}\n\n*{x['sub']}. O que segura a palavra: {x['segura'][0].lower() + x['segura'][1:]}.*\n\n{x['texto']}\n\n"
              f"- **Quem manda:** {x['governo']}\n- **Moeda:** {x['moeda']}.\n- **Costume:** {x['costume']}\n- **Briga do momento:** {x['conflito']}\n- **Como chegar:** {x['chegar']}\n"
              f"- **Quem se encontra:** {', '.join(POVO[p].lower() for p in x['povos'])}.\n")
        if x["id"] == "cortes":
            t += "\n![Mapa das Cortes](Mapas/Mapa_das_Cortes.png)\n"
        if x["id"] == "fundura":
            t += "\n![Corte da Fundura](Mapas/Mapa_da_Fundura.png)\n"
        for r in D["regioes"]:
            if r.get("terra", "cortes") == x["id"]:
                t += f"\n### {r['nome']}\n\n*{r['tipo'].capitalize()}. {r['clima']}.*\n\n{r['texto']}\n\n**Quem vive aqui:** {', '.join(POVO[p].lower() for p in r['povos'])}.\n"
        if x["id"] == "cortes":
            t += "\n### Os onze bairros de Nova Aurora\n\n![Mapa de Nova Aurora](Mapas/Mapa_de_Nova_Aurora.png)\n"
            for n, nome, txt, gente in D["bairros"]:
                t += f"\n**{n}. {nome}.** {txt} {gente}\n"
    grava("04_Lugares.md", t)


def segredos():
    t = AVISO + (R / "dados/segredos.md").read_text(encoding="utf-8")
    for x in D["terras"]:
        t += f"\n### {x['nome']}\n\n**O segredo da terra.** {x['segredo']}\n\n"
        if x["id"] == "cortes":
            t += "![Mapa do mestre](Mapas/Mapa_das_Cortes_Mestre.png)\n\n"
        for r in D["regioes"]:
            if r.get("terra", "cortes") == x["id"]:
                t += f"- **{r['nome']}:** {r['segredo']}\n"
    grava("05_Segredos.md", t)


def cronologia():
    p = R / "01_Historia_do_Mundo.md"
    marca = "## Linha do tempo"
    base = p.read_text(encoding="utf-8").split(marca)[0].rstrip()
    t = base + f"\n\n{marca}\n\nOs anos contam a partir da Quebra.\n\n| Ano | O quê | |\n|---|---|---|\n"
    for ano, nome, txt in D["cronologia"]:
        t += f"| {ano} | **{nome}** | {txt} |\n"
    t += "\n---\n\n*Personagens, empresas e lugares são fictícios.*"
    grava("01_Historia_do_Mundo.md", t)


if __name__ == "__main__":
    povos(), bestiario(), lugares(), segredos(), cronologia()
    print("documentos gerados em", R)
