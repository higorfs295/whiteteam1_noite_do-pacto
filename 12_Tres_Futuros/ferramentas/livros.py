"""
Monta os livros dos três jogos, em Markdown e em PDF. Uso: python3 livros.py [roxo|cemiterio|inferno] [--sem-pdf]

Cada jogo tem cinco: Jogador, Mundo, Mestre, Bestiário e Aventuras.

  <jogo>/fonte/*.md    texto escrito à mão, com marcas {{ASSIM}}
  <jogo>/dados.json    povos, ofícios, reinos, criaturas e personagens prontos
  <jogo>/*.md          resultado, pra ler no GitHub (não edite)
  <jogo>/pdf/*.pdf     resultado, pra imprimir

A diagramação é a de 10_RPG_de_Mesa/ferramentas/gerar_livros.py: mesma página, mesmos
verbetes, outra cor e outra capa. Só o que é de cada jogo mora aqui.
"""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ.parent / "10_RPG_de_Mesa/ferramentas"))
import gerar_livros as G
from gerar_livros import tab, grade, pra_html, paginas_de, imprime
import contas

AVISO = "<!-- Gerado por 12_Tres_Futuros/ferramentas/livros.py. Edite fonte/ ou dados.json, não este arquivo. -->\n\n"
# cor escura, cor de destaque, cor clara, fundo de tabela
COR = {"roxo_como_o_vinho": ("#4A1D52", "#8A3A6E", "#EBD3F0", "#F6F1F7"), "cemiterio_das_fadas": ("#26403A", "#6B6420", "#DCE8C8", "#EFF3EE"), "inferno_abissal": ("#5A1216", "#A24410", "#FFD9A8", "#F8F0EC")}
LEMA = {"roxo_como_o_vinho": "Um jogo de banquetes, duelos e certidões falsas", "cemiterio_das_fadas": "Um jogo de silêncio, sopa e gente que ainda bate à porta", "inferno_abissal": "Um jogo de resistência, brasa e nomes roubados"}
ATR = {"roxo_como_o_vinho": ("Lâmina", "Língua", "Olho", "Raiz"), "cemiterio_das_fadas": ("Força", "Pés", "Cabeça", "Peito"), "inferno_abissal": ("Punho", "Asa", "Voz", "Cinza")}
PLURAL = {"roxo_como_o_vinho": "Brindes", "cemiterio_das_fadas": "Rito", "inferno_abissal": "Tição"}
SIGLA = {j: j.split("_")[0] for j in COR}
# capítulos que abrem página; os outros seguem na mesma
ABRE = r"^(?!.*(O gás de baixo|Antes de abrir a porta|Se faltar aventura|Folha rápida|Palavras proibidas|O resto do mundo|O ano de))"
LIVROS = (("1_Livro_do_Jogador", "Livro do Jogador"), ("2_Livro_do_Mundo", "Livro do Mundo"), ("3_Livro_do_Mestre", "Livro do Mestre"), ("4_Bestiario", "Bestiário"), ("5_Aventuras", "Aventuras"))
DO_MESTRE = ("3", "4", "5")


def img(i, alt, alt_px):
    return f'<img src="arte/{i}.png" alt="{html.escape(alt)}" align="right" height="{alt_px}">'


def caixa(classe, corpo):
    return f'<div class="{classe}">\n\n{corpo}\n\n</div>'


def especies(j, D, grupo=""):
    def linhagem(e, l):
        nome, quanto, fig, texto, regra = l
        return caixa("entrada variante", f"#### {nome}\n\n" + (f"{img(fig, nome, 100)}\n\n" if fig else "") + f"*{e['plural']}, linhagem {quanto}.* {texto}\n\n**Muda:** {regra}")

    def um(e):
        vive = f"\n\n{e['vive']}" if "vive" in e else ""
        nomes = f" **Nomes:** {e['nomes']}." if "nomes" in e else ""
        return caixa("entrada povo", f"### {e['plural']}\n\n{img(e['id'], e['nome'], 150)}\n\n**{e['origem']}.** {e['texto']}{vive}\n\n" + "\n".join(f"- **{n}.** {t}" for n, t in e["tracos"])
                     + f"\n- **O peso.** {e['peso']}\n\n*{e['trato']}*{nomes}" + ("\n\n**Escolha uma linhagem**, logo abaixo." if e.get("linhagens") else ""))
    return "\n\n".join(b for e in D["especies"] if not grupo or e.get("grupo") == grupo for b in [um(e)] + [linhagem(e, l) for l in e.get("linhagens", [])])


def quem_e_quem(j, D):
    """Abertura do capítulo de povos: a figura e o endereço de cada um, na ordem do texto."""
    E = D["especies"]
    cel = [f'<td><img src="arte/{e["id"]}.png" alt="" height="80"><br><b>{e["plural"]}</b></td>' for e in E]
    n = 7 if len(E) % 7 in (0, 5, 6) else 6
    gal = '<table class="galeria">\n' + "\n".join("<tr>" + "".join(cel[i:i + n]) + "</tr>" for i in range(0, len(cel), n)) + "\n</table>"
    return gal + "\n\n" + tab(["Povo", "De onde veio", "Onde vive"], [(f"**{e['plural']}**", e["origem"], e["mundo"]["onde"]) for e in E])


def povos_do_mundo(j, D, grupo):
    """O povo visto da rua: história, corpo, costume e vizinhança. Traço e peso ficam no Livro do Jogador."""
    def um(e):
        m, ls = e["mundo"], e.get("linhagens", [])
        s = (f"### {e['plural']}\n\n{img(e['id'], e['nome'], 150)}\n\n*{e['origem']}.*\n\n{m['historia']}\n\n"
             f"- **Onde vivem.** {m['onde']}.\n- **Quantos são.** {m['quantos']}.\n- **Corpo.** {m['corpo']}\n- **Entre si.** {m['casa']}\n- **Com os outros.** {m['outros']}")
        if ls:
            s += "\n\n**Linhagens**\n\n" + "\n".join(f"- **{l[0]}.** {l[3]}" for l in ls)
            figs = [(l[2], l[0]) for l in ls if l[2] and l[2] != e["id"]]
            if figs:
                s += '\n\n<table class="galeria">\n<tr>' + "".join(f'<td><img src="arte/{i}.png" alt="" height="80"><br><b>{html.escape(n)}</b></td>' for i, n in figs) + "</tr>\n</table>"
        return caixa("entrada povo", s)
    return "\n\n".join(um(e) for e in D["especies"] if e["grupo"] == grupo)


def povo_de(D, p):
    """O povo de um personagem pronto. especies_unicas guarda quem só existe como pronto."""
    return next(e for e in D["especies"] + D.get("especies_unicas", []) if e["nome"] == p["especie"])


def figura_de(D, p):
    return p.get("figura") or povo_de(D, p)["id"]


def figurantes(j, D):
    """O que todo mundo sabe de quem não é jogável. O segredo fica em figurantes_mestre."""
    return "\n\n".join(caixa("entrada", f"#### {f['nome']}\n\n{img(f['id'], f['nome'], 130)}\n\n*{f['sub']}.* {f['texto']}\n\n**Quer** {f['quer']}. {fala(f)}") for f in D["figurantes"] if not f.get("oculto"))


def fala(f):
    """Em itálico. Se a fala já traz rubrica entre asteriscos, inverte: a rubrica é que fica em itálico."""
    return f["fala"] if f["fala"].startswith("*") else f"“{f['fala']}”" if "*" in f["fala"] else f"*“{f['fala']}”*"


def figurantes_mestre(j, D):
    return "\n\n".join(caixa("entrada", f"#### {f['nome']}\n\n" + (f"{img(f['id'], f['nome'], 100)}\n\n*{f['sub']}.* {f['texto']}\n\n**Quer** {f['quer']}. {fala(f)}\n\n" if f.get("oculto") else "") + f"**Só você sabe.** {f['segredo']}\n\n**Em jogo.** {f['jogo']}") for f in D["figurantes"])


def poderes(j, D):
    fam = list(dict.fromkeys(p["familia"] for p in D["poderes"]))
    return "\n\n".join(f"### {f}\n\n" + tab([D["poder_nome"], D["poder_custo"], "O que faz"], [(f"**{p['nome']}**", p["custo"], p["texto"]) for p in D["poderes"] if p["familia"] == f]) for f in fam)


def faccoes(j, D):
    return grade(f"### {f['nome']}\n\n{f['quem']}\n\n**Rosto:** {f['rosto']}. **Querem:** {f['quer'][0].lower() + f['quer'][1:]}.\n\n{f['faz']}." for f in D["faccoes"])


def terras(j, D):
    return "\n\n".join(caixa("entrada corre", caixa("bloco", f"### {r['nome']}\n\n*{r['antes']}.*\n\n{r['texto']}") + f"\n\n**Quem mora:** {r['quem'][0].lower() + r['quem'][1:]}. **Querem:** {r['quer'][0].lower() + r['quer'][1:]}.\n\n"
                             + "\n".join(f"- **{n}.** {t}" for n, t in r["lugares"]) + gente_de(r)) for r in D["terras"])


def terras_esconde(j, D):
    return tab(["Terra", "O que há por baixo"], [(f"**{r['nome']}**", r["esconde"]) for r in D["terras"]])


def faccoes_segredo(j, D):
    return tab(["Facção", "O que os outros não sabem"], [(f"**{f['nome']}**", f["segredo"]) for f in D["faccoes"]])


def gente_de(r):
    return ("\n\n**Gente:** " + " ".join(f"**{n}**, {q}: quer {k}." for n, q, k in r["gente"]) if r.get("gente") else "") + ("\n\n**Dizem que:** " + " ".join(f"*{b}*" for b in r["boatos"]) if r.get("boatos") else "")


def oficios(j, D):
    extra = lambda o: f"+1 em {o['arte']}" if "arte" in o else f"Meio: {o['meio']}" if "meio" in o else f"+2 em {o['atr']}"
    return grade(f"### {o['nome']}\n\n*{o['quem']}*\n\n**{extra(o)}.** Leva {o['leva']}.\n\n**Dom: {o['dom'][0]}.** {o['dom'][1]}\n\n" + "\n".join(f"- **{n}.** {t}" for n, t in o["talentos"]) for o in D["oficios"])


def reinos(j, D):
    return "\n\n".join(caixa("entrada corre", caixa("bloco", f"### {r['nome']}\n\n*Antes: {r['antes']}.*\n\n{r['texto']}") + f"\n\n{r.get('historia', '')}\n\n**Capital:** {r['capital']}. **Quem manda:** {r['governo'].rstrip('.')}. **Quem mora:** {r['povos']}.\n\n**Quer:** {r['quer'][0].lower() + r['quer'][1:].rstrip('.')}. **Costume:** {r['costume'][0].lower() + r['costume'][1:]}\n\n"
                             + "\n".join(f"- **{n}.** {t}" for n, t in r["lugares"]) + gente_de(r)) for r in D["reinos"])


def esconde(j, D):
    return "\n\n".join(caixa("entrada", f"### {r['nome']}\n\n**Por baixo.** {r['esconde']}\n\n**Ganchos:**\n\n" + "\n".join(f"- {g}" for g in r["ganchos"])) for r in D["reinos"])


NUMEROS = {"roxo_como_o_vinho": (("corpo", "Corpo"), ("nomeq", "Nome"), ("guarda", "Guarda"), ("dano", "Dano")), "cemiterio_das_fadas": (("carne", "Carne"), ("golpe", "Golpe"), ("vem", "Vêm")), "inferno_abissal": (("alvo", "Alvo"), ("vida", "Vida"), ("dano", "Dano"))}


def monstros(j, D, lista="monstros"):
    s = []
    for m in D[lista]:
        linha = lambda x: " · ".join(f"**{r}** {x[k]}" for k, r in NUMEROS[j] if k in x)
        s.append(caixa("entrada", f"### {m['nome']}\n\n{img(m['id'], m['nome'], 150)}\n\n{linha(m)} · *{m['papel']}*\n\n{m['texto']}\n\n**Sinal.** {m['sinal']}\n\n" + "\n".join(f"- **{n}.** {t}" for n, t in m["hab"])
                       + f"\n\n**Como age.** {m['como']}\n\n**Fraqueza.** {m['fraq']}\n\n**Deixa.** {m['deixa']}"))
        for v in m.get("var", []):
            s.append(caixa("entrada variante", f"#### {v['nome']}\n\n{img(v['id'], v['nome'], 100)}\n\n{linha({**m, **v})} · *variante de {m['nome']}*\n\n{v['muda']}"))
    return "\n\n".join(s)


def prontos(j, D):
    def um(p):
        v = p.get("atr") or p["dados"]
        povo = p["especie"] + (f" {p['linhagem']}" if p.get("linhagem") else "")
        return (f"### {p['nome']}\n\n{img(figura_de(D, p), povo, 110)}\n\n**{povo}, {p['oficio']}.** " + ", ".join(f"{a} {x}" for a, x in zip(ATR[j], v)) + ".\n\n"
                + (f"**Artes:** {p['artes']}.\n\n" if "artes" in p else f"**Meios:** {p['meios']}.\n\n" if "meios" in p else "") + f"**Talento:** {p['talento']}. **{PLURAL[j]}:** {', '.join(p['poderes'])}.\n\n*{p['segredo']}*")
    return grade(um(p) for p in D["prontos"])


def continentes(j, D):
    """O que qualquer pessoa sabe de cada terra ocupada. O passado do regente fica no livro do mestre."""
    return "\n\n".join(caixa("entrada", f"### {r['terra']}\n\n{img(r['id'], r['nome'], 150)}\n\n*Antes: {r['antes']}.* **{r['titulo']}: {r['nome']}** ({r['povo'][0].lower() + r['povo'][1:]}).\n\n{r['texto']}\n\n{r['mudou']}\n\n**A lei, pelo avesso.** {r['lei']}\n\n"
                             + "\n".join(f"- **{n}.** {t}" for n, t in r["lugares"]) + gente_de(r)) for r in D["regentes"])


def regentes(j, D):
    return "\n\n".join(caixa("entrada", f"### {r['nome']}\n\n{img(r['id'], r['nome'], 150)}\n\n**Alvo** {r['alvo']} · **Vida** {r['vida']} · **Dano** {r['dano']} · *{r['povo']}, {r['terra']}*\n\n**Quem era.** {r['era']}\n\n**O que pediu.** {r['pediu']}\n\n"
                             + "\n".join(f"- **{n}.** {t}" for n, t in r["hab"]) + f"\n\n**Fraqueza.** {r['fraq']}.\n\n**Pra soltar.** {r['solta']}\n\n**Gancho.** {r['gancho']}") for r in D["regentes"])


def empresta(j, D):
    return tab(["Regente", "Empresta", "Na luta final"], [(f"**{r['nome']}**", r["empresta"][0], r["empresta"][1]) for r in D["regentes"]])


def mapa(j, D, qual):
    a, m = (("Mapa_das_Cortes", D["mapa"]) if qual == "MAPA" else ("Mapa_do_Mundo", D["mundo"]))
    return caixa("mapona", f"![{m['nome']}. {m['sub']}]({a}.png)")


def monta(j, nome):
    D = contas.ler(j)
    t = (RAIZ / j / f"fonte/{nome}.md").read_text(encoding="utf-8")

    def marca(m):
        k, arg = m[1], m[2] or ""
        if k == "FIG":
            i, leg, tam = arg.split("|")
            return caixa(f"quadro {tam}", f'<img src="arte/{i}.png" alt="{html.escape(leg)}" height="{260 if tam == "grande" else 170}">\n\n*{leg}.*')
        if k == "PAR":                       # duas figuras lado a lado: id|legenda|id|legenda
            a = arg.split("|")
            return caixa("quadro par", "\n\n".join(f'<img src="arte/{i}.png" alt="{html.escape(leg)}" height="200">\n\n*{leg}.*' for i, leg in zip(a[::2], a[1::2])))
        if k == "CONTAS":
            return getattr(contas, arg)(j)
        if k in ("MAPA", "MUNDO"):
            return mapa(j, D, k)
        if k == "ESPECIES":
            return especies(j, D, arg)
        if k == "POVOS":
            return povos_do_mundo(j, D, arg)
        if k == "SECRETOS":
            return monstros(j, D, "secretos")
        return {"QUEMEQUEM": quem_e_quem, "FIGURANTES": figurantes, "FIGURANTES_MESTRE": figurantes_mestre, "PODERES": poderes, "FACCOES": faccoes, "FACCOES_SEGREDO": faccoes_segredo, "TERRAS": terras, "TERRAS_ESCONDE": terras_esconde, "OFICIOS": oficios, "REINOS": reinos, "ESCONDE": esconde, "MONSTROS": monstros, "PRONTOS": prontos, "CONTINENTES": continentes, "REGENTES": regentes, "EMPRESTA": empresta}[k](j, D)
    t = re.sub(r"\{\{(\w+)(?: ([^}]*))?\}\}", marca, t)
    assert "{{" not in t, (j, nome)
    return t


def capa(titulo, sub, figs):
    return (f'<section class="capa"><div class="sub">Pacto &amp; Brecha</div><h1>{html.escape(titulo)}</h1><div class="sub">{html.escape(sub)}</div>'
            f'<div class="mapa"><img src="Cena.png" alt=""></div><div class="pe">White Team 1 · Noite do Pacto · um dos três futuros · jogo completo, sem teste em mesa ainda</div></section>')


G.capa = capa
CSS = """
.mapona{margin:3mm 0 5mm;break-inside:avoid}.mapona p{margin:0}.mapona img{width:100%}
.quadro{text-align:center;break-inside:avoid;margin:3mm 0 5mm}.quadro img{height:auto;width:auto;max-width:100%}.quadro.grande img{max-height:74mm}.quadro.media img{max-height:50mm}.quadro p{margin:0 0 2mm}.quadro.par{column-count:2;column-gap:8mm}.quadro.par p:nth-child(2n+1){break-before:column}.quadro.par p:first-child{break-before:auto}.quadro.par img{max-height:58mm}
.capa .mapa img{image-rendering:auto}
.entrada.corre{break-inside:auto}
.larga{break-inside:avoid;margin:0 0 8pt}.corrido:has(+.entrada),.corrido:has(+.larga){break-after:avoid}
"""


def pagina(j, md, titulo, sub, paginas=None):
    p, ts = pra_html(md, titulo, sub, None, True, ABRE, paginas)
    e, d, c, f = COR[j]
    for a, b in (("--navy:#12324A", f"--navy:{e}"), ("--ambar2:#94600E", f"--ambar2:{d}"), ("--realce:#FBE3B0", f"--realce:{c}"), ("--painel:#F1F3F5", f"--painel:{f}")):
        assert a in p, a
        p = p.replace(a, b)
    return p.replace("</style>", CSS + "</style>", 1), ts


def main():
    so = [a for a in sys.argv[1:] if not a.startswith("--")]
    trab, feitos = [], []
    for j in COR:
        if so and SIGLA[j] not in so:
            continue
        D = contas.ler(j)
        (RAIZ / j / "pdf").mkdir(exist_ok=True)
        for nome, quem in LIVROS:
            md = monta(j, nome)
            (RAIZ / j / f"{nome}.md").write_text(AVISO + md.strip() + "\n", encoding="utf-8")
            if "--sem-pdf" in sys.argv:
                continue
            args = (j, md, D["titulo"], quem + ". " + ("Só quem mestra abre" if nome[0] in DO_MESTRE else LEMA[j]))
            h = RAIZ / j / f".{nome}.html"
            p, ts = pagina(*args)
            h.write_text(p, encoding="utf-8")
            pdf = str(RAIZ / j / f"pdf/{D['titulo'].replace(' ', '_')}_{quem.split()[-1]}.pdf")
            trab.append(dict(html=str(h), pdf=pdf, rodape=f"{D['titulo']}: {quem}"))
            feitos.append((h, pdf, ts, args))
    if trab:                       # duas passadas: a segunda escreve o índice com as páginas da primeira
        try:
            imprime(trab)
            antes = {pdf: paginas_de(pdf, ts) for _, pdf, ts, _ in feitos}
            for h, pdf, ts, args in feitos:
                h.write_text(pagina(*args, paginas=antes[pdf])[0], encoding="utf-8")
            imprime(trab)
            for _, pdf, ts, _ in feitos:
                assert paginas_de(pdf, ts) == antes[pdf], f"{pdf}: o índice não bate"
        finally:
            for h, *_ in feitos:
                h.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
