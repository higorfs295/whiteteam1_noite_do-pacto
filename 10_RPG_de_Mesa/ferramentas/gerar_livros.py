"""
Monta os livros (.md) e os PDFs. Uso: python3 gerar_livros.py [--sem-pdf]

  livros/fonte/*.md   texto escrito à mão, com marcas {{ASSIM}}
  dados/*.json        tudo que é tabela
  livros/*.md         resultado, pra ler no GitHub (não edite aqui)
  pdf/*.pdf           resultado, pra imprimir

Precisa de pandoc, node e playwright só pros PDFs.
"""
import html
import json
import re
import subprocess
import sys
from regras import (ANTECEDENTES, HIBRIDOS, IMPLANTES, LINHAGENS, TALENTOS, TERRAS, RPG, UNI, OFICIOS, CLAUSULAS, EQUIP, PRONTOS, PERICIAS, POVOS, MONSTROS, REGIOES, PAPEL,
                    ficha_monstro, media, ler)

T = ler(RPG / "dados/tabelas.json")
FONTES = RPG.parent / "08_Identidade_e_Creditos/Fontes"
ARTE = "../../09_Universo_Expandido/Arte"
AVISO = "<!-- Gerado por ferramentas/gerar_livros.py. Edite livros/fonte/ ou dados/, não este arquivo. -->\n\n"


def tab(cab, linhas):
    return "\n".join(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas])


def num(lista, cab, dado):
    return tab([dado, cab], [(i + 1, x) for i, x in enumerate(lista)])


def virg(x):
    return f"{x:g}".replace(".", ",")


def bon(d):
    return ", ".join(f"+{v} em {k}" for k, v in d.items())


# ------------------------------------------------------------- marcas do texto
def pericias():
    return tab(["Atributo", "Perícia", "Serve pra"], [(f"**{a}**" if i == 0 else "", n + (f" *({c})*" if c else ""), t) for a, ps in PERICIAS.items() for i, (n, c, t) in enumerate(ps)])


def povos():
    s = []
    for p in POVOS.values():
        s.append(f"### {p['nome']}\n\n<img src=\"{ARTE}/grandes/{p['id']}.png\" alt=\"{p['singular']}\" align=\"right\" height=\"96\">\n\n*{p['resumo']}*\n\n"
                 f"**Atributo:** {bon(p['bonus'])}.\n\n" + "\n".join(f"- **{n}.** {t}" + (" *(peso)*" if i == 2 and p["id"] != "humano" else "") for i, (n, t) in enumerate(p["traco"]))
                 + "\n\n**Linhagens**\n\n" + "\n".join(f"- *{n}.* {x}" for n, _, x in LINHAGENS[p["id"]]))
    return "\n\n".join(s)


def oficios():
    s = [tab(["Ofício", "Atributo", "Vida", "Por nível", "Resistências", "Armadura até", "Tinta"],
             [(f"**{o['nome']}**", o["atr"], o["vida"], f"+{o['ganho']}", " e ".join(o["resist"]), o["armadura"], o["tinta"]) for o in OFICIOS.values()])]
    for o in OFICIOS.values():
        ex = f" *Exemplo: {o['exemplo']}.*" if o.get("exemplo") else ""
        s.append(f"### {o['nome']}\n\n*\"{o['lema']}\"*\n\n{o['desc']}{ex}\n\n**Perícias:** {', '.join(o['pericias'])}. **Arma inicial:** {o['arma'].lower()}.\n\n"
                 + "\n".join(f"- **Nível {n} · {nome}.** {t}" for n, nome, t in o["hab"])
                 + "".join(f"\n\n#### Caminho: {n}\n\n*{d}*\n\n" + "\n".join(f"- **Nível {k} · {a}.** {b}" for k, a, b in hs) for n, d, hs in o["caminhos"]))
    return "\n\n".join(s)


def clausulas():
    s = []
    for c in (1, 2, 3):
        s.append(f"### {c}º círculo · {c} de Tinta\n\n" + tab(["Cláusula", "Enunciado", "Efeito", "Brecha"], [(f"**{n}**", f"*{e}*", f, b) for k, n, e, f, b in CLAUSULAS if k == c]))
    return "\n\n".join(s)


def origens():
    return "\n".join(f"- **{n}.** {t}" for n, t in HIBRIDOS["origens"])


def hibridos():
    return "\n\n".join(f"**{n}** ({POVOS[a]['singular'].lower()} e {POVOS[b]['singular'].lower()}). *{tn}:* {tt}" for _, n, a, b, _, tn, tt in HIBRIDOS["tipos"])


def antecedentes():
    return "\n\n".join(f"**{n}.** *{d}* **{r}:** {x} Começa com {i[0].lower() + i[1:]}." for n, d, r, x, i in ANTECEDENTES.values())


def leis():
    return tab(["Terra", "O que segura a palavra", "Lei"], [(f"**{t['nome']}**", t["segura"], f"**{t['lei']}.** {t['falha']}") for t in TERRAS.values()])


def terras_mestre():
    return "\n\n".join(f"#### {t['nome']}\n\n- **Boa pra:** {t['historias'][0].lower() + t['historias'][1:]}\n- **Briga do momento:** {t['conflito']}\n- **O segredo:** {t['segredo']}\n"
                       + "\n".join(f"- **{r['nome']}.** {r['segredo']}" for r in REGIOES.values() if r.get("terra", "cortes") == t["id"]) for t in TERRAS.values())


def faccoes():
    return "\n\n".join(f"#### {TERRAS[k]['nome']}\n\n" + tab(["Facção", "Quer", "Oferece", "Teme"], v) for k, v in T["faccoes"].items())


def maldicoes():
    return "\n\n".join(f"### {n}\n\n*{f}*\n\n- **Pega-se:** {c[0].lower() + c[1:]}.\n- **Efeito:** {x}\n- **Saída:** {s[0].lower() + s[1:]}." for n, f, c, x, s in T["maldicoes"])


def colunas(d, nomes):
    n = len(next(iter(d.values())))
    return tab([f"1d{n}", *nomes], [(i + 1, *(v[i] for v in d.values())) for i in range(n)])


def viagem():
    return tab(["Terra", *"123456"], [(f"**{TERRAS[k]['nome']}**", *v) for k, v in T["viagem"].items()])


def equip():
    return ("### Armas\n\n" + tab(["Arma", "Dano", "Uso", "Nota", "g"], EQUIP["armas"]) +
            "\n\nArmas de corpo a corpo usam Corpo, a menos que a nota diga outra coisa ou que o seu ofício lute com o próprio atributo.\n\n### Armaduras\n\n" +
            tab(["Armadura", "Defesa", "Tipo", "Nota", "g"], EQUIP["armaduras"]) + "\n\n### Coisas úteis\n\n" + tab(["Item", "Pra que serve", "g"], EQUIP["itens"]) +
            "\n\n### Veículos e montarias\n\n" + tab(["O quê", "Lugares", "Por turno", "Vida", "Nota", "g"], EQUIP["veiculos"]) + "\n\n### Serviços\n\n" + tab(["O quê", "Medida", "g"], EQUIP["servicos"]))


def tabela_monstros():
    l = []
    for nd in range(1, 13):
        f = ficha_monstro(nd, "bruto")
        base = dict(vida=6 + 8 * nd, defesa=f["defesa"] + 1, ataque=f["ataque"], cd=f["cd"], dano=ficha_monstro(nd, "agil")["dano"])
        l.append((f"**{nd}**", base["vida"], base["defesa"], f"+{base['ataque']}", f"{base['dano']} ({virg(media(base['dano']))})", base["cd"]))
    p = [(f"**{k.capitalize().replace('Agil', 'Ágil').replace('Guardiao', 'Guardião')}**", f"×{m[0]:g}".replace(".", ","), f"{m[1]:+d}" if m[1] else "·", f"{m[2]:+d}" if m[2] else "·",
          {1: "um degrau acima", -1: "um degrau abaixo", 0: "·"}[m[3]], f"{m[4]} m", m[5]) for k, m in PAPEL.items()]
    return "**Números por ND**\n\n" + tab(["ND", "Vida", "Defesa", "Ataque", "Dano (média)", "CD"], l) + "\n\n**Ajuste pelo papel**\n\n" + tab(["Papel", "Vida", "Defesa", "Ataque", "Dano", "Anda", "Como joga"], p)


def elenco(grupo="cortes"):
    s = []
    for p in PRONTOS:
        if p["elenco"] != grupo:
            continue
        s.append(f"#### {p['nome']}\n\n<img src=\"{ARTE}/grandes/{p['id']}.png\" alt=\"{p['nome'].replace(chr(34), '')}\" align=\"right\" height=\"80\">\n\n{T['elenco'][p['id']]}\n\n"
                 f"- **Quer:** {p['querer']}\n- **Deve:** {p['divida']}\n- **Brecha:** {p['brecha']}")
    return "\n\n".join(s)


def encontros():
    s = []
    for rid, livres in T["encontros"].items():
        r = REGIOES[rid]
        ms = [m for m in MONSTROS if rid in m["bioma"] and not m.get("chefe")][:3]
        l = [(m["nome"] + f" (ND {m['nd']})") for m in ms]
        while len(l) < 3:
            l.append(ms[-1]["nome"] + (", em par" if len(l) == len(ms) else ", em bando"))
        s.append((f"**{r['nome']}**", *l, *livres))
    return tab(["Lugar", "1", "2", "3", "4", "5", "6"], s)


MARCAS = {
    "PERICIAS": pericias, "POVOS": povos, "OFICIOS": oficios, "CLAUSULAS": clausulas, "EQUIP": equip,
    "SIMULACAO": lambda: (RPG / "dados/simulacao.md").read_text(encoding="utf-8").strip(), "TABELA_MONSTROS": tabela_monstros, "ELENCO": elenco,
    "RELIQUIAS": lambda: tab(["Objeto", "O que é", "O que faz"], [(f"**{a}**", b, c) for a, b, c in T["reliquias"]]),
    "T_GANCHOS": lambda: num(T["ganchos"], "Gancho", "1d12"), "T_RUA": lambda: num(T["rua"], "Na rua", "1d20"), "T_ENCONTROS": encontros,
    "T_NOMES": lambda: tab(["1d10", "Feéricos", "Humanos", "Ferrenhos e nomeados", "Mareanos e capivanos", "Lugares"], [(i + 1, *l) for i, l in enumerate(T["nomes"])]) + "\n\n" + tab(["1d10", "Ferais e urranenses", "Goblins", "Gente de Vértice", "Gente da Fundura", "Alísios", "Areal e mar"], [(i + 1, *l) for i, l in enumerate(T["nomes2"])]),
    "ORIGENS": origens, "HIBRIDOS": hibridos, "ANTECEDENTES": antecedentes, "LEIS": leis, "TERRAS": terras_mestre, "FACCOES": faccoes, "MALDICOES": maldicoes, "T_VIAGEM": viagem,
    "TALENTOS": lambda: "\n".join(f"- **{n}.** " + (f"*Pede: {q[0].lower() + q[1:]}.* " if q else "") + x for n, x, q in TALENTOS),
    "IMPLANTES": lambda: tab(["Grau", "Implante", "O que faz", "Defeito", "g"], [(g, f"**{n}**", x, d, v) for g, n, x, d, v in IMPLANTES]),
    "LIVRE": lambda: tab(["Atividade", "Teste", "O que rende"], [(f"**{k}**", *v) for k, v in T["livre"].items()]),
    "PERIGOS": lambda: tab(["Perigo", "Onde", "Como funciona"], [(f"**{a}**", b, c) for a, b, c in T["perigos"]]),
    "GERADOR": lambda: colunas(T["gerador"], ["Quem", "Quer", "Porém", "Prêmio"]), "LUGAR": lambda: colunas(T["lugar"], ["Forma", "Feito", "De quem é", "O que está errado"]),
    "ELENCO2": lambda: elenco("terras"),
    "T_COMPLICACOES": lambda: num(T["complicacoes"], "Complicação", "1d10"), "T_CLAUSULAS": lambda: num(T["clausulas"], "Letra miúda", "1d8"),
}


# ------------------------------------------------------- livros que são montados
def mundo():
    """Livro do Mundo: junta história, povos e lugares da pasta 09, sem segredos."""
    def pega(n):
        t = re.sub(r"<!--.*?-->\s*", "", (UNI / n).read_text(encoding="utf-8"), flags=re.S)
        t = re.sub(r'src="(Arte|Mapas)/', r'src="../../09_Universo_Expandido/\1/', t)
        t = re.sub(r"\]\((Arte|Mapas)/", r"](../../09_Universo_Expandido/\1/", t)
        t = re.sub(r"\]\(\.\./06", "](../../06", t)
        return re.sub(r"\]\((0\d_[^)]*\.md)\)", r"](../../09_Universo_Expandido/\1)", t)
    his, pov, lug = pega("01_Historia_do_Mundo.md"), pega("02_Povos.md"), pega("04_Lugares.md")
    his = re.sub(r"^# .*\n", "", his, count=1)
    his = re.sub(r"> Este texto amplia.*\n", "", his).replace("\n---\n\n*Personagens, empresas e lugares são fictícios.*", "")
    desce = lambda t: re.sub(r"^(#+) ", r"#\1 ", t, flags=re.M)
    return ("# Livro do Mundo\n\n> A história, os povos e os lugares de Arrebol. Pode ser lido por qualquer pessoa da mesa: os segredos ficaram no Manual do Mestre e na Campanha.\n\n"
            "## Parte 1 · História\n\n" + re.sub(r"^## ", "### ", his.strip(), flags=re.M) + "\n\n" + desce(pov) + "\n\n" + desce(lug) + "\n\n---\n\n*Personagens, empresas e lugares são fictícios.*")


def bloco(nome, nd, papel, vel=None):
    f = ficha_monstro(nd, papel)
    return tab(["ND", "Papel", "Vida", "Defesa", "Ataque", "Dano", "CD", "Anda"], [(nd, papel.replace("agil", "ágil").replace("guardiao", "guardião"), f["vida"], f["defesa"], f"+{f['ataque']}", f"{f['dano']} ({virg(media(f['dano']))})", f["cd"], f"{f['desl']} m")])


def bestiario():
    nv = sum(len(m["var"]) for m in MONSTROS)
    s = ["# Bestiário de mesa", f"> {len(MONSTROS)} espécies e {nv} variantes, com números prontos. Toda criatura já foi uma promessa; a frase abre a ficha.",
         "## Como ler uma ficha\n\n**Ataque** é o bônus somado ao d20. **CD** é a dificuldade das habilidades que não trazem número próprio. Iniciativa do monstro: 1d20 + metade do Ataque. "
         "Resistência: quando um monstro resiste, ele soma o Ataque. **Chefe** age no próprio turno e de novo no fim da rodada. Os números saem de `ferramentas/regras.py`; a tabela pra criar os seus está no Manual do Mestre.",
         "## Índice por ND\n\n" + tab(["ND", "Criaturas"], [(n, ", ".join(l)) for n in range(1, 13) if (l := [m["nome"] for m in MONSTROS if m["nd"] == n] + [f"*{v['nome']}*" for m in MONSTROS for v in m["var"] if v["nd"] == n])]) + "\n\nEm itálico, variantes e mutantes."]
    for titulo, grupo in (("Criaturas", [m for m in sorted(MONSTROS, key=lambda m: (m["nd"], m["nome"])) if not m.get("chefe")]), ("Chefes", [m for m in MONSTROS if m.get("chefe")])):
        s.append(f"## {titulo}")
        for m in grupo:
            t = f"### {m['nome']}\n\n<img src=\"{ARTE}/grandes/{m['id']}.png\" alt=\"{m['nome']}\" align=\"right\" height=\"90\">\n\n*{m['promessa']}*\n\n{m['desc']}\n\n" + bloco(m["nome"], m["nd"], m["papel"]) + "\n\n"
            t += "\n".join(f"- **{n}.** {x}" for n, x in m["hab"]) + f"\n- **Fraqueza.** {m['fraq']}\n- **Deixa:** {m['saque']}. **Onde:** {', '.join(REGIOES[b]['nome'] for b in m['bioma'])}{', só à noite' if m.get('noite') else ''}."
            for v in m["var"]:
                t += f"\n\n#### {v['nome']}\n\n<img src=\"{ARTE}/grandes/{v['id']}.png\" alt=\"{v['nome']}\" align=\"right\" height=\"72\">\n\n{v['muda']} No resto, igual a {m['nome']}.\n\n" + bloco(v["nome"], v["nd"], v["papel"])
            s.append(t)
    return "\n\n".join(s)


LIVROS = [  # arquivo, título, subtítulo, figuras da capa, colunas
    ("01_Livro_do_Jogador", "Livro do Jogador", "Regras, povos, ofícios, cláusulas, equipamento e viagem", ["tainara", "corvina", "zuca", "ivone", "seteoito", "brasa"], True),
    ("02_Manual_do_Mestre", "Manual do Mestre", "Como preparar, decidir na hora, montar combates e criar monstros", ["ysolde", "cobrador", "sapo", "quebrajura"], True),
    ("03_Livro_do_Mundo", "Livro do Mundo", "A história, os povos e os lugares de Arrebol", "mapa", True),
    ("04_Bestiario", "Bestiário", f"{len(MONSTROS)} espécies e {sum(len(m['var']) for m in MONSTROS)} variantes, com fichas de jogo", ["viralata_tres", "golem", "rainha", "lobo", "mariposa"], True),
    ("05_Aventura_A_Bomba_que_Canta_Errado", "A Bomba que Canta Errado", "Aventura pronta de nível 3", ["bomba", "cabocobra", "rato"], False),
    ("06_Campanha_Falta_uma_Noite", "Falta uma Noite", "Campanha em nove capítulos, do nível 4 ao 10", ["tabeliao", "leviata", "arquivista"], False),
    ("07_Sete_Portas", "Sete Portas", "Uma aventura pronta pra cada terra fora das Cortes, do nível 1 ao 7", ["mimico", "pelevazia", "estalactideo", "grifo", "sereia"], False),
    ("08_Cinco_Mundos", "Cinco Mundos", "Cinco campanhas em esqueleto, nenhuma em Nova Aurora", ["primeira", "fabrica", "rei"], False),
]


def monta(nome):
    if nome.startswith("03"):
        return mundo()
    if nome.startswith("04"):
        return bestiario()
    t = (RPG / f"livros/fonte/{nome}.md").read_text(encoding="utf-8")
    t = re.sub(r"\{\{(\w+)\}\}", lambda m: MARCAS[m[1]](), t)
    assert "{{" not in t, nome
    return t


def capa(titulo, sub, figs):
    if figs == "mapa":
        meio = '<div class="mapa"><img src="../../09_Universo_Expandido/Mapas/Mapa_do_Mundo.png" alt="Mapa-múndi de Arrebol"></div>'
    else:
        meio = '<div class="figuras">' + "".join(f'<img src="{ARTE}/{"grandes"}/{f}.png" alt="">' for f in figs) + "</div>"
    return f'<section class="capa"><div class="sub">Pacto & Brecha · RPG de mesa no mundo de Arrebol</div><h1>{html.escape(titulo)}</h1><div class="sub">{html.escape(sub)}</div>{meio}<div class="pe">White Team 1 · Noite do Pacto · material de fã da própria história, sem teste em mesa ainda</div></section>'


def diagrama(corpo):
    """Duas colunas, com títulos grandes, mapas e tabelas largas ocupando a página inteira.

    Colunas aninhadas em blocos separados (e não column-span) porque só assim o
    Chromium respeita "não deixe o título sozinho no pé da página"."""
    from lxml import html as lx
    out, col, bloco = [], [], []
    txt = lambda e: lx.tostring(e, encoding="unicode", with_tail=False)

    def fecha_bloco():
        if bloco:
            t = "".join(bloco)
            col.append(f'<section class="bloco">{t}</section>' if len(re.sub("<[^>]+>", "", t)) < 1000 else t)
            bloco.clear()

    def fecha_col():
        fecha_bloco()
        if col:
            if len(col) == 1:   # bloco sozinho pode partir ao meio; inteiro, deixaria a coluna direita vazia
                col[0] = col[0].replace('<section class="bloco">', "<section>", 1)
            out.append('<div class="colunas">' + "".join(col) + "</div>")
            col.clear()

    for e in lx.fragments_fromstring(corpo):
        if isinstance(e, str):
            continue
        s, linhas = txt(e), len(e.findall(".//tr"))
        larga = e.tag == "table" and linhas > 3 and (len(e.text_content()) > 900 or len(e.findall(".//th")) > 4)
        if e.tag == "h2":
            fecha_col()
            out.append(s)
        elif larga or "/Mapas/" in s:
            titulo = bloco.pop() if bloco and re.match(r"<h[34]|<p><strong>[^<]*</strong></p>$", bloco[-1]) else ""
            fecha_col()
            out.append(titulo + s)
        else:
            if e.tag in ("h3", "h4"):
                fecha_bloco()
            bloco.append(s)
    fecha_col()
    return "".join(out)


def pra_html(md, titulo, sub, figs, colunas):
    corpo = subprocess.run(["pandoc", "-f", "markdown-implicit_figures-smart+hard_line_breaks+gfm_auto_identifiers", "-t", "html5", "--wrap=none"], input=md, text=True, capture_output=True, check=True).stdout
    corpo = re.sub(r"<h1[^>]*>.*?</h1>", "", corpo, count=1, flags=re.S)
    corpo = re.sub(r'(<img src="[^"]*/grandes/[^>]*?)(align="right" )?(height="\d+")', r'\1\3 style="float:right;margin:0 0 4pt 8pt"', corpo)
    corpo = re.sub(r"<colgroup>.*?</colgroup>", "", corpo, flags=re.S)
    if colunas:
        corpo = diagrama(corpo)
    ids = re.findall(r'<h2 id="([^"]*)"[^>]*>(.*?)</h2>', corpo)
    indice = '<nav class="indice"><h2>Neste livro</h2><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in ids) + "</ol></nav>" if len(ids) > 3 else ""
    css = (RPG / "ferramentas/estilo.css").read_text().replace("FONTES", FONTES.as_uri())
    return (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{html.escape(titulo)}</title><style>{css}</style>{capa(titulo, sub, figs)}{indice}'
            f'<main>{corpo}</main></html>')


def main():
    trab = []
    for nome, titulo, sub, figs, col in LIVROS:
        md = monta(nome)
        (RPG / f"livros/{nome}.md").write_text(AVISO + md.strip() + "\n", encoding="utf-8")
        if "--sem-pdf" not in sys.argv:
            h = RPG / f"livros/.{nome}.html"
            h.write_text(pra_html(md, titulo, sub, figs, col), encoding="utf-8")
            trab.append(dict(html=str(h), pdf=str(RPG / f"pdf/{nome}.pdf"), rodape=titulo))
    if trab:
        r = subprocess.run(["node", str(RPG / "ferramentas/pdf.js"), json.dumps(trab)])
        for t in trab:
            (RPG / "livros" / t["html"].split("/")[-1]).unlink()
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
