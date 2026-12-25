"""
Monta os documentos do cânone a partir de ../dados. Uso: python3 gerar_documentos.py

Gera: 02_Povos.md, 03_Bestiario.md, 04_Lugares.md, 05_Segredos.md e a cronologia
no fim de 01_Historia_do_Mundo.md. Não edite esses arquivos à mão: edite o JSON
(ou dados/segredos.md) e rode de novo.
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (R / "dados").glob("*.json")}
LUGAR = {r["id"]: r["nome"] for r in D["regioes"]}
POVO = {p["id"]: p["nome"] for p in D["povos"]}
AVISO = "<!-- Gerado por ferramentas/gerar_documentos.py a partir de dados/. Edite o JSON, não este arquivo. -->\n\n"


def grava(nome, txt):
    (R / nome).write_text(txt.rstrip() + "\n", encoding="utf-8")


def povos():
    t = AVISO + "# Os povos de Arrebol\n\n"
    novos = sum(p["origem"] == "novo" for p in D["povos"])
    t += (f"São {len(D['povos'])} povos inteligentes. Feéricos, humanos e trocados já existiam na história original; "
          f"os outros {novos} são novos. Nenhum é \"do mal\": monstro, em Arrebol, é promessa quebrada, e povo é gente.\n\n")
    t += "| Povo | Origem | Onde vive |\n|---|---|---|\n"
    for p in D["povos"]:
        t += f"| [{p['nome']}](#{p['nome'].lower()}) | {p['origem']} | {p['terra']} |\n"
    for p in D["povos"]:
        t += (f"\n## {p['nome']}\n\n<img src=\"Arte/grandes/{p['id']}.png\" alt=\"{p['singular']} em pixel art\" height=\"170\">\n\n"
              f"*{p['resumo']}*\n\n**Corpo.** {p['corpo']}\n\n**Costumes.** {p['cultura']}\n\n"
              f"**Quanto vive.** {p['vive']}\n\n**Atrito.** {p['atrito']}\n")
    grava("02_Povos.md", t)


def bestiario():
    ms = D["monstros"]
    nv = sum(len(m["var"]) for m in ms)
    t = AVISO + "# Bestiário de Arrebol\n\n"
    t += (f"{len(ms)} espécies e {nv} variantes e mutantes. Cada espécie nasceu de um tipo de promessa quebrada, e a frase vem "
          "em itálico no começo da ficha. Os mutantes são espécies que beberam néon demais.\n\n"
          "**ND** é o nível de desafio, de 1 a 12. As fichas de jogo com números ficam na branch `rpg-de-mesa`.\n\n"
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
    t = AVISO + "# Os lugares de Arrebol\n\n![Mapa de Arrebol](Mapas/Mapa_de_Arrebol.png)\n\n"
    t += "Escala: a barra do mapa vale 100 km, uns quatro dias a pé.\n"
    for r in D["regioes"]:
        t += f"\n## {r['nome']}\n\n*{r['tipo'].capitalize()}. {r['clima']}.*\n\n{r['texto']}\n\n**Quem vive aqui:** {', '.join(POVO[p].lower() for p in r['povos'])}.\n"
    t += "\n# Os onze bairros de Nova Aurora\n\n![Mapa de Nova Aurora](Mapas/Mapa_de_Nova_Aurora.png)\n"
    for n, nome, txt, gente in D["bairros"]:
        t += f"\n**{n}. {nome}.** {txt} {gente}\n"
    grava("04_Lugares.md", t)


def segredos():
    t = AVISO + (R / "dados/segredos.md").read_text(encoding="utf-8")
    t += "![Mapa do mestre](Mapas/Mapa_de_Arrebol_Mestre.png)\n\n"
    for r in D["regioes"]:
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
