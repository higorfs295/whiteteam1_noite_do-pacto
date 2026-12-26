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
import unicodedata
from regras import (ANTECEDENTES, GRIMORIO, HIBRIDOS, SECRETOS, IMPLANTES, LINHAGENS, TALENTOS, TERRAS, RPG, UNI, OFICIOS, CLAUSULAS, EQUIP, PRONTOS, PERICIAS, POVOS, MONSTROS, REGIOES, PAPEL,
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


def fig(i, alt, altura):
    return f'<img src="{ARTE}/grandes/{i}.png" alt="{alt}" align="right" height="{altura}">'


def grade(itens):
    """Verbetes curtos lado a lado. Cada um é uma caixa fechada: figura, nome e texto não se separam."""
    return '<div class="grade">\n\n' + "\n\n".join(f'<div class="item">\n\n{x}\n\n</div>' for x in itens) + "\n\n</div>"


def arquivo_de(nome):
    s = unicodedata.normalize("NFKD", nome.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_") + ".png"


# ------------------------------------------------------------- marcas do texto
def pericias():
    return tab(["Atributo", "Perícia", "Serve pra"], [(f"**{a}**" if i == 0 else "", n + (f" *({c})*" if c else ""), t) for a, ps in PERICIAS.items() for i, (n, c, t) in enumerate(ps)])


def povos():
    s = []
    for p in POVOS.values():
        s.append(f"<div class=\"entrada ficha-povo\">\n\n### {p['nome']}\n\n{fig(p['id'], p['singular'], 96)}\n\n<div class=\"dupla\">\n<div>\n\n*{p['resumo']}*\n\n"
                 f"**Atributo:** {bon(p['bonus'])}.\n\n" + "\n".join(f"- **{n}.** {t}" + (" *(peso)*" if i == 2 and p["id"] != "humano" else "") for i, (n, t) in enumerate(p["traco"]))
                 + "\n\n</div>\n<div>\n\n**Linhagens** (escolha uma)\n\n" + "\n".join(f"- **{n}.** {x}" for n, _, x in LINHAGENS[p["id"]]) + "\n\n</div>\n</div>\n\n</div>")
    return "\n\n".join(s)


def oficios():
    s = [tab(["Ofício", "Atributo", "Vida", "Por nível", "Resistências", "Armadura até", "Tinta"],
             [(f"**{o['nome']}**", o["atr"], o["vida"], f"+{o['ganho']}", " e ".join(o["resist"]), o["armadura"], o["tinta"]) for o in OFICIOS.values()])]
    for o in OFICIOS.values():
        ex = f" *Exemplo: {o['exemplo']}.*" if o.get("exemplo") else ""
        s.append(f"<div class=\"entrada oficio\">\n\n### {o['nome']}\n\n<div class=\"dupla\">\n<div>\n\n*\"{o['lema']}\"*\n\n{o['desc']}{ex}\n\n**Perícias:** {', '.join(o['pericias'])}. **Arma inicial:** {o['arma'].lower()}.\n\n"
                 + "\n".join(f"- **Nível {n} · {nome}.** {t}" for n, nome, t in o["hab"])
                 + "\n\n</div>\n<div>" + "".join(f"\n\n#### Caminho: {n}\n\n*{d}*\n\n" + "\n".join(f"- **Nível {k} · {a}.** {b}" for k, a, b in hs) for n, d, hs in o["caminhos"]) + "\n\n</div>\n</div>\n\n</div>")
    return "\n\n".join(s)


def clausulas():
    s = []
    for c in (1, 2, 3):
        s.append(f"### {c}º círculo · {c} de Tinta\n\n" + tab(["Cláusula", "Enunciado", "Efeito", "Brecha"], [(f"**{n}**", f"*{e}*", f, b) for k, n, e, f, b in CLAUSULAS if k == c]))
    return "\n\n".join(s)


def origens():
    return "\n".join(f"- **{n}.** {t}" for n, t in HIBRIDOS["origens"])


def hibridos():
    return grade(f"#### {n}\n\n{fig(i, n, 64)}\n\n**{POVOS[a]['singular']} + {POVOS[b]['singular'].lower()}**\n\n*{tn}.* {tt}" for i, n, a, b, _, tn, tt in HIBRIDOS["tipos"])


def antecedentes():
    return grade(f"#### {n}\n\n*{d}*\n\n**{r}.** {x}\n\n**Começa com** {i[0].lower() + i[1:]}." for n, d, r, x, i in ANTECEDENTES.values())


def leis():
    return tab(["Terra", "O que segura a palavra", "Lei"], [(f"**{t['nome']}**", t["segura"], f"**{t['lei']}.** {t['falha']}") for t in TERRAS.values()])


def terras_mestre():
    return "\n\n".join(f"#### {t['nome']}\n\n- **Boa pra:** {t['historias'][0].lower() + t['historias'][1:]}\n- **Briga do momento:** {t['conflito']}\n- **O segredo:** {t['segredo']}\n"
                       + "\n".join(f"- **{r['nome']}.** {r['segredo']}" for r in REGIOES.values() if r.get("terra", "cortes") == t["id"]) for t in TERRAS.values())


def faccoes():
    return "\n\n".join(f"#### {TERRAS[k]['nome']}\n\n" + tab(["Facção", "Quer", "Oferece", "Teme"], v) for k, v in T["faccoes"].items())


def maldicoes():
    return grade(f"### {n}\n\n*{f}*\n\n- **Pega-se:** {c[0].lower() + c[1:]}.\n- **Efeito:** {x}\n- **Saída:** {s[0].lower() + s[1:]}." for n, f, c, x, s in T["maldicoes"])


def colunas(d, nomes):
    n = len(next(iter(d.values())))
    return tab([f"1d{n}", *nomes], [(i + 1, *(v[i] for v in d.values())) for i in range(n)])


def viagem():
    return tab(["Terra", *"123456"], [(f"**{TERRAS[k]['nome']}**", *v) for k, v in T["viagem"].items()])


def equip():
    return ("### Armas\n\n" + tab(["Arma", "Dano", "Uso", "Nota", "g"], EQUIP["armas"]) +
            "\n\nArmas de corpo a corpo usam Corpo, a menos que a nota diga outra coisa ou que o seu ofício lute com o próprio atributo.\n\n### Armaduras\n\n" +
            tab(["Armadura", "Defesa", "Tipo", "Nota", "g"], EQUIP["armaduras"]) + "\n\n### Coisas úteis\n\n" + tab(["Item", "Pra que serve", "g"], EQUIP["itens"]) +
            "\n\n### Ferramentas\n\nCom a ferramenta certa você pode tentar o que sem ela não daria, ou tem Jogada Boa no que já dava.\n\n" + ferramentas() +
            "\n\n### Veículos e montarias\n\n" + tab(["O quê", "Lugares", "Por turno", "Vida", "Nota", "g"], EQUIP["veiculos"]) + "\n\n### Serviços\n\n" + tab(["O quê", "Medida", "g"], EQUIP["servicos"]))


def ferramentas():
    return tab(["Ferramenta", "Perícia", "O que permite", "g"], [(f"**{n}**", p, x, g) for n, p, x, g in EQUIP["ferramentas"]])


def especiais():
    s = []
    for g, nome in ((1, "Marcados"), (2, "Raros"), (3, "Únicos")):
        l = [i for i in EQUIP["especiais"] if i["grau"] == g]
        s.append(f"### {nome}\n\n" + grade(f"#### {i['nome']}\n\n<img src=\"{ARTE}/achados/{arquivo_de(i['nome'])}\" alt=\"\" align=\"right\" height=\"60\">\n\n*{i['oque']}*\n\n**{i['tipo']}, {i['g']} g.** {i['faz']}\n\n**Defeito.** {i['defeito']}" for i in l))
    return "\n\n".join(s)


def ficha(mid):
    """Um monstro secreto inteiro, no mesmo formato do Bestiário."""
    return verbete(next(m for m in SECRETOS if m["id"] == mid), titulo="####")


def formas(mid):
    """As formas de um mesmo personagem, lado a lado, com a hora em que cada uma aparece."""
    m = next(m for m in SECRETOS if m["id"] == mid)
    return grade(f"#### {f['nome']}\n\n{fig(f['id'], f['nome'], 120)}\n\n**{f['quando']}.** {f['muda']}" for f in m["formas"]).replace('class="grade"', 'class="formas"')


def grimorio():
    return "\n\n".join(f"#### {c}º círculo · {c} de Tinta\n\n" + tab(["Cláusula", "Enunciado", "Efeito", "Brecha"], [(f"**{n}**", f"*{e}*", f, b) for k, n, e, f, b in GRIMORIO if k == c]) for c in (1, 2, 3))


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
        s.append(f"#### {p['nome']}\n\n{fig(p['id'], p['nome'].replace(chr(34), ''), 80)}\n\n{T['elenco'][p['id']]}\n\n"
                 f"- **Quer:** {p['querer']}\n- **Deve:** {p['divida']}\n- **Brecha:** {p['brecha']}")
    return grade(s)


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
    "ESPECIAIS": especiais, "FERRAMENTAS": ferramentas, "FICHA": ficha, "FORMAS": formas, "GRIMORIO": grimorio, "RECEITAS": lambda: tab(["Saque", "Vira", "O que faz", "CD"], [(a, f"**{b}**", c, d) for a, b, c, d in EQUIP["receitas"]]),
    "SIM_SECRETA": lambda: (RPG / "dados/simulacao_secreta.md").read_text(encoding="utf-8").strip(),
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


def verbete(m, titulo="###"):
    onde = f"**Onde:** {', '.join(REGIOES[b]['nome'] for b in m['bioma'])}{', só à noite' if m.get('noite') else ''}." if "bioma" in m else f"**Onde:** {m['onde']}."
    t = f"<div class=\"entrada fera\">\n\n{titulo} {m['nome']}\n\n{fig(m.get('figura', m['id']), m['nome'], 90)}\n\n*{m['promessa']}*\n\n{m['desc']}\n\n" + bloco(m["nome"], m["nd"], m["papel"]) + "\n\n"
    t += "\n".join(f"- **{n}.** {x}" for n, x in m["hab"]) + f"\n- **Fraqueza.** {m['fraq']}\n- **Deixa:** {m['saque']}. {onde}\n\n</div>"
    for v in m["var"]:
        t += f"\n\n<div class=\"entrada variante\">\n\n{titulo}# {v['nome']}\n\n{fig(v['id'], v['nome'], 72)}\n\n**Variante de {m['nome']}.** {v['muda']} No resto, igual.\n\n" + bloco(v["nome"], v["nd"], v["papel"]) + "\n\n</div>"
    return t


def bestiario():
    nv = sum(len(m["var"]) for m in MONSTROS)
    s = ["# Bestiário de mesa", f"> {len(MONSTROS)} espécies e {nv} variantes, com números prontos. Toda criatura já foi uma promessa; a frase abre a ficha.",
         "## Como ler uma ficha\n\n**Ataque** é o bônus somado ao d20. **CD** é a dificuldade das habilidades que não trazem número próprio. Iniciativa do monstro: 1d20 + metade do Ataque. "
         "Resistência: quando um monstro resiste, ele soma o Ataque. **Chefe** age no próprio turno e de novo no fim da rodada. Os números saem de `ferramentas/regras.py`; a tabela pra criar os seus está no Manual do Mestre.",
         "## Índice por ND\n\n" + tab(["ND", "Criaturas"], [(n, ", ".join(l)) for n in range(1, 13) if (l := [m["nome"] for m in MONSTROS if m["nd"] == n] + [f"*{v['nome']}*" for m in MONSTROS for v in m["var"] if v["nd"] == n])]) + "\n\nEm itálico, variantes e mutantes."]
    comuns = sorted((m for m in MONSTROS if not m.get("chefe")), key=lambda m: (m["nd"], m["nome"]))
    for nd in sorted({m["nd"] for m in comuns}):
        s += [f"## Nível de desafio {nd}"] + [verbete(m) for m in comuns if m["nd"] == nd]
    s += ["## Chefes"] + [verbete(m) for m in sorted((m for m in MONSTROS if m.get("chefe")), key=lambda m: m["nd"])]
    return "\n\n".join(s)


LIVROS = [  # arquivo, título, subtítulo, figuras da capa, colunas
    ("01_Livro_do_Jogador", "Livro do Jogador", "Regras, povos, ofícios, cláusulas, equipamento e viagem", ["tainara", "corvina", "zuca", "ivone", "seteoito", "brasa"], True, r"^(1|2|6|9|10|11|12)\."),
    ("02_Manual_do_Mestre", "Manual do Mestre", "Como preparar, decidir na hora, montar combates e criar monstros", ["ysolde", "cobrador", "sapo", "quebrajura"], True, r"^(2|3|4|9)\."),
    ("03_Livro_do_Mundo", "Livro do Mundo", "A história, os povos e os lugares de Arrebol", "mapa", True, r"$^"),
    ("04_Bestiario", "Bestiário", f"{len(MONSTROS)} espécies e {sum(len(m['var']) for m in MONSTROS)} variantes, com fichas de jogo", ["viralata_tres", "golem", "rainha", "lobo", "mariposa"], True, r"Índice|^Nível"),
    ("05_Aventura_A_Bomba_que_Canta_Errado", "A Bomba que Canta Errado", "Aventura pronta de nível 3", ["bomba", "cabocobra", "rato"], False, True),
    ("06_Campanha_Falta_uma_Noite", "Falta uma Noite", "Campanha em nove capítulos, do nível 4 ao 10", ["tabeliao", "leviata", "arquivista"], False, True),
    ("07_Sete_Portas", "Sete Portas", "Uma aventura pronta pra cada terra fora das Cortes, do nível 1 ao 7", ["mimico", "pelevazia", "estalactideo", "grifo", "sereia"], False, r"^Como"),
    ("08_Cinco_Mundos", "Cinco Mundos", "Cinco campanhas em esqueleto, nenhuma em Nova Aurora", ["primeira", "fabrica", "rei"], False, r"^Como"),
    ("09_Primeiros_Passos", "Primeiros Passos", "Oito aventuras curtas pra quem nunca jogou ou nunca mestrou", ["gaivota", "rato", "hiena", "carpideira", "marujo"], False, r"^(Você nunca|Sala de treino)"),
    ("10_Arsenal", "Arsenal", "Objetos especiais, ferramentas e receitas", "achados", True, r"^(1|4|5)\."),
    ("11_Portas_Fechadas", "Portas Fechadas", "Três acontecimentos secretos. Só pra quem vai mestrar", ["iris_vermelha", "iris_amarela", "iris_verde", "iris_azul", "iris_violeta"], False, r"^Como"),
]


def monta(nome):
    if nome.startswith("03"):
        return mundo()
    if nome.startswith("04"):
        return bestiario()
    t = (RPG / f"livros/fonte/{nome}.md").read_text(encoding="utf-8")
    t = re.sub(r"\{\{(\w+)(?: (\w+))?\}\}", lambda m: MARCAS[m[1]](*([m[2]] if m[2] else [])), t)
    assert "{{" not in t, nome
    return t


def capa(titulo, sub, figs):
    if figs == "mapa":
        meio = '<div class="mapa"><img src="../../09_Universo_Expandido/Mapas/Mapa_do_Mundo.png" alt="Mapa-múndi de Arrebol"></div>'
    elif figs == "achados":
        meio = '<div class="figuras achados">' + "".join(f'<img src="{ARTE}/achados/{arquivo_de(i["nome"])}" alt="">' for i in EQUIP["especiais"]) + "</div>"
    else:
        meio = '<div class="figuras">' + "".join(f'<img src="{ARTE}/{"grandes"}/{f}.png" alt="">' for f in figs) + "</div>"
    return f'<section class="capa"><div class="sub">Pacto & Brecha · RPG de mesa no mundo de Arrebol</div><h1>{html.escape(titulo)}</h1><div class="sub">{html.escape(sub)}</div>{meio}<div class="pe">White Team 1 · Noite do Pacto · material de fã da própria história, sem teste em mesa ainda</div></section>'


def diagrama(corpo, colunas):
    """Texto corrido em duas colunas; verbetes, mapas e tabelas largas ocupam a página inteira.

    Colunas em blocos separados (e não column-span) porque só assim o Chromium
    respeita "não deixe o título sozinho no pé da página"."""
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
            letras = len(re.sub("<[^>]+>", "", "".join(col)))
            if len(col) == 1:   # bloco sozinho pode partir ao meio; inteiro, deixaria a coluna direita vazia
                col[0] = col[0].replace('<section class="bloco">', "<section>", 1)
            out.append(f'<div class="{"colunas" if colunas and letras > 420 else "corrido"}">' + "".join(col) + "</div>")
            col.clear()

    for e in lx.fragments_fromstring(corpo):
        if isinstance(e, str):
            continue
        s, linhas, classe = txt(e), len(e.findall(".//tr")), e.get("class") or ""
        larga = e.tag == "table" and ("galeria" in classe or (linhas > 3 and (len(e.text_content()) > 900 or len(e.findall(".//th")) > 4)))
        if e.tag == "h2":
            fecha_col()
            out.append(s)
        elif larga or "/Mapas/" in s or classe:
            titulo = bloco.pop() if bloco and re.match(r"<h[34]|<p><strong>[^<]*</strong></p>$", bloco[-1]) else ""
            fecha_col()
            out.append(titulo + s)
        else:
            if e.tag in ("h3", "h4"):
                fecha_bloco()
            bloco.append(s)
    fecha_col()
    return "".join(out)


def verbetes(corpo):
    """Dentro de cada verbete, põe a figura numa coluna e o texto na outra."""
    from lxml import html as lx
    raiz = lx.fragment_fromstring(corpo, create_parent="div")
    for s in raiz.xpath(".//section[@id]"):      # o pandoc troca div que começa por título em section e leva o id junto
        s.tag = "div"
        s[0].set("id", s.attrib.pop("id"))
    for d in raiz.xpath('.//div[contains(concat(" ", @class, " "), " entrada ") or contains(concat(" ", @class, " "), " item ")]'):
        img = d.find("./img")
        if img is not None:      # o pandoc deixa a imagem solta; embrulha pra virar coluna
            p, resto = lx.Element("p"), img.tail
            img.tail = None
            d.replace(img, p)
            p.append(img)
            p.tail = resto
        else:
            img = d.find("./p/img")
        filhos = list(d)
        texto = lx.Element("div", {"class": "texto"})
        cab = filhos[0] if filhos and re.fullmatch("h[2-6]", filhos[0].tag) else None
        if img is not None:
            img.attrib.pop("align", None)
            quadro = img.getparent()
            quadro.tag, quadro.attrib["class"] = "div", "fig"
            d.attrib["class"] += " comfig"
        for f in filhos:
            if f is not cab and not (img is not None and f is img.getparent()):
                texto.append(f)
        if "item" in d.get("class").split() and cab is not None:
            texto.insert(0, cab)
        d.append(texto)
    return "".join(lx.tostring(e, encoding="unicode") for e in raiz)


def titulos(corpo):
    return [(int(n), i, re.sub("<[^>]+>", "", t)) for n, i, t in re.findall(r'<h([1-6])[^>]*? id="([^"]*)"[^>]*>(.*?)</h\1>', corpo, flags=re.S)]


def pra_html(md, titulo, sub, figs, colunas, segue, paginas=None):
    corpo = subprocess.run(["pandoc", "-f", "markdown-implicit_figures-smart+hard_line_breaks+gfm_auto_identifiers", "-t", "html5", "--wrap=none"], input=md, text=True, capture_output=True, check=True).stdout
    corpo = re.sub(r"<h1[^>]*>.*?</h1>", "", corpo, count=1, flags=re.S)
    corpo = re.sub(r"<colgroup>.*?</colgroup>", "", corpo, flags=re.S)
    corpo = diagrama(verbetes(corpo), colunas)
    # capítulo abre página, menos os que o livro mandou seguir na mesma
    corpo = re.sub(r"<h2 ([^>]*)>(.*?)</h2>", lambda m: f'<h2 class="{"segue" if segue is True or re.search(segue, m[2]) else "abre"}" {m[1]}>{m[2]}</h2>', corpo)
    corpo = "<table".join([(p := corpo.split("<table"))[0]] + [(' class="longa"' if x[0] == ">" and x.split("</table>")[0].count("<tr") > 20 else "") + x for x in p[1:]])
    ts = titulos(corpo)
    pag = lambda i: f'<span class="n">{paginas[i]}</span>' if paginas else '<span class="n">00</span>'
    caps, indice = [], ""
    for n, i, t in ts:
        if n == 2:
            caps.append((i, t, []))
        elif n == 3 and caps:
            caps[-1][2].append((i, t))
    if len(caps) + sum(len(x[2]) for x in caps) > 6:
        abre, corpo = corpo.split("<h2 ", 1)   # o que vem antes do primeiro capítulo abre a página do índice
        corpo = "<h2 " + corpo
        indice = '<nav class="indice"><div class="tit">Neste livro</div>' + "".join(
            f'<section><a class="cap" href="#{i}"><span>{t}</span>{pag(i)}</a>' + ("<p>" + " · ".join(f'<a href="#{a}">{b}&nbsp;{pag(a)}</a>' for a, b in sub_) + "</p>" if sub_ else "") + "</section>" for i, t, sub_ in caps) + "</nav>"
        indice = indice.replace('<div class="tit">', abre + '<div class="tit">', 1)
    css = (RPG / "ferramentas/estilo.css").read_text().replace("FONTES", FONTES.as_uri())
    return (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{html.escape(titulo)}</title><style>{css}</style>{capa(titulo, sub, figs)}{indice}'
            f'<main>{corpo}</main></html>'), ts


def paginas_de(pdf, ts):
    """Lê do próprio PDF em que página caiu cada título (o Chromium grava os marcadores)."""
    from pypdf import PdfReader
    r = PdfReader(pdf)
    achados = []

    def anda(o):
        for x in o:
            anda(x) if isinstance(x, list) else achados.append((re.sub(r"\s+", "", x.title), r.get_destination_page_number(x) + 1))
    anda(r.outline)
    limpa = lambda t: re.sub(r"\s+", "", html.unescape(t))
    pags, k = {}, 0
    for _, i, t in ts:
        while k < len(achados) and not (achados[k][0].endswith(limpa(t)) and limpa(t).startswith(achados[k][0][:-len(limpa(t))])):   # às vezes o Chromium repete o começo do título
            k += 1
        assert k < len(achados), f"{pdf}: título sem marcador: {t}"
        pags[i] = achados[k][1]
        k += 1
    return pags


def imprime(trab):
    r = subprocess.run(["node", str(RPG / "ferramentas/pdf.js"), json.dumps(trab)])
    if r.returncode:
        sys.exit(r.returncode)


def main():
    so = [a for a in sys.argv[1:] if not a.startswith("--")]   # gerar_livros.py 03 11 refaz só esses
    trab, feitos = [], []
    for nome, titulo, sub, figs, col, segue in LIVROS:
        if so and nome[:2] not in so:
            continue
        md = monta(nome)
        (RPG / f"livros/{nome}.md").write_text(AVISO + md.strip() + "\n", encoding="utf-8")
        if "--sem-pdf" not in sys.argv:
            h = RPG / f"livros/.{nome}.html"
            pagina, ts = pra_html(md, titulo, sub, figs, col, segue)
            h.write_text(pagina, encoding="utf-8")
            trab.append(dict(html=str(h), pdf=str(RPG / f"pdf/{nome}.pdf"), rodape=titulo))
            feitos.append((h, trab[-1]["pdf"], ts, (md, titulo, sub, figs, col, segue)))
    if trab:   # duas passadas: a primeira descobre as páginas, a segunda escreve o índice com elas
        try:
            imprime(trab)
            antes = {pdf: paginas_de(pdf, ts) for _, pdf, ts, _ in feitos}
            for h, pdf, ts, args in feitos:
                h.write_text(pra_html(*args, paginas=antes[pdf])[0], encoding="utf-8")
            imprime(trab)
            for _, pdf, ts, _ in feitos:      # escrever o índice empurrou alguma página?
                assert paginas_de(pdf, ts) == antes[pdf], f"{pdf}: o índice não bate com o livro"
        finally:
            for h, *_ in feitos:
                h.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
