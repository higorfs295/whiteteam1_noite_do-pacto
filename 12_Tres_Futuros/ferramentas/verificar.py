"""
Confere os três jogos. Uso: python3 verificar.py   (sai com erro se algo falhar)
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote
import numpy as np
from PIL import Image
from pypdf import PdfReader
import contas
from livros import COR, ATR, LIVROS
from fichas import ARTES

RAIZ = Path(__file__).resolve().parent.parent
falhas = []


def ok(c, m):
    if not c:
        falhas.append(m)


CHAVES = {"roxo_como_o_vinho": ("corpo", "nomeq", "guarda", "dano"), "cemiterio_das_fadas": ("carne", "golpe", "vem"), "inferno_abissal": ("alvo", "vida", "dano")}
# povos, ofícios, poderes, criaturas (mínimo de cada) e grupos que têm de aparecer no livro do jogador
MINIMO = {"roxo_como_o_vinho": (26, 12, 24, 20, {"safra", "banquete", "antigo"}), "cemiterio_das_fadas": (17, 12, 20, 22, {"restou", "antigo"}), "inferno_abissal": (19, 12, 24, 32, {"derivado", "baixo"})}
PALAVRAS = 20000                            # abaixo disto o jogo voltou a ser um resumo
ANTIGOS = {e["id"] for e in json.loads((RAIZ.parent / "09_Universo_Expandido/dados/povos.json").read_text(encoding="utf-8"))}
novos = []
for j in COR:
    D = contas.ler(j)
    L = {n: (RAIZ / j / f"{n}.md").read_text(encoding="utf-8") for n, _ in LIVROS}
    jog, mes = L["1_Livro_do_Jogador"] + L["2_Livro_do_Mundo"], L["3_Livro_do_Mestre"] + L["4_Bestiario"] + L["5_Aventuras"]
    p, o, k, c, grupos = MINIMO[j]
    ok(len(D["reinos"]) == 8 and len(D["especies"]) >= p and len(D["oficios"]) == o and len(D["poderes"]) >= k and len(D["monstros"]) >= c and len(D["prontos"]) == 6 and len(D["faccoes"]) == 8, f"{j}: contagem")
    ok({e.get("grupo") for e in D["especies"]} == grupos, f"{j}: grupos de povos")
    ok(sum(len(t.split()) for t in L.values()) >= PALAVRAS, f"{j}: livros curtos demais")
    for lista in ("especies", "oficios", "poderes", "monstros", "reinos", "faccoes"):
        nomes = [x["nome"] for x in D[lista]]
        ok(len(nomes) == len(set(nomes)), f"{j}: nome repetido em {lista}")
    novos += [e["id"] for e in D["especies"] if e["id"] not in ANTIGOS]
    for e in D["especies"]:
        ok(len(e["tracos"]) == 2 and e["peso"] and e["trato"] and f"### {e['plural']}" in jog, f"{j}: {e['nome']} incompleto ou fora do livro")
    for o in D["oficios"]:
        ok(len(o["talentos"]) == 5 and len(o["dom"]) == 2, f"{j}: {o['nome']}")
    arte = {p.stem for p in (RAIZ / j / "arte").glob("*.png")}
    ok({e["id"] for e in D["especies"]} <= arte, f"{j}: povo sem arte")
    for m in D["monstros"] + D.get("secretos", []):
        ok(all(m.get(x) for x in ("sinal", "como", "deixa")), f"{j}: {m['nome']} incompleto")
    for m in D["monstros"] + D.get("regentes", []) + D.get("secretos", []):
        ok(all(k in m for k in CHAVES[j]) and m["hab"] and m["fraq"], f"{j}: {m['nome']} sem número")
        ok({m["id"], *(v["id"] for v in m.get("var", []))} <= arte, f"{j}: {m['nome']} sem arte")
    # personagens prontos seguem a regra do próprio livro
    poder = {x["nome"]: x["familia"] for x in D["poderes"]}
    for p in D["prontos"]:
        o = next((x for x in D["oficios"] if x["nome"] == p["oficio"]), None)
        ok(o and p["talento"] in [t[0] for t in o["talentos"]] and any(e["nome"] == p["especie"] for e in D["especies"] + D.get("especies_unicas", [])), f"{p['nome']}: origem")
        v = p.get("atr") or p["dados"]
        ok(sorted(v) == {"roxo_como_o_vinho": [1, 2, 2, 3], "cemiterio_das_fadas": ["d10", "d6", "d6", "d8"], "inferno_abissal": [1, 1, 2, 3]}[j], f"{p['nome']}: atributos {v}")
        ok(len({poder.get(x) for x in p["poderes"]} - {None}) == (2 if j.startswith("roxo") else 1), f"{p['nome']}: poderes {p['poderes']}")
        if j.startswith("inferno"):
            ok(poder[p["poderes"][0]].endswith(ATR[j][v.index(max(v))]), f"{p['nome']}: Tição fora da família")
        if "artes" in p:
            a = {x.rsplit(" ", 1)[0]: int(x[-1]) for x in p["artes"].split(", ")}
            ok(set(a) <= {x for g in ARTES.values() for x in g}, f"{p['nome']}: arte que não existe")
            a[o["arte"]] -= 1
            ok(sorted(x for x in a.values() if x) == [1, 1, 1, 2, 2, 2], f"{p['nome']}: artes {a}")
        if "meios" in p:
            ok(o["meio"] in p["meios"] and p["meios"].count("d6") == 2, f"{p['nome']}: meios")
    # nada de segredo nos dois livros que o jogador abre
    for r in D["reinos"] + D.get("terras", []):
        ok(r["esconde"] not in jog and r["esconde"] in mes, f"{j}: segredo de {r['nome']} no lugar errado")
        ok(not any(g in jog for g in r.get("ganchos", [])), f"{j}: gancho de {r['nome']} vazou")
    for f in D["faccoes"]:
        ok(f["segredo"] not in jog and f["segredo"] in mes and f["faz"] in jog, f"{j}: facção {f['nome']}")
    for m in D["monstros"] + D.get("secretos", []):
        ok(m["fraq"] not in jog and m["fraq"] in mes, f"{j}: fraqueza de {m['nome']}")
    for m in D.get("secretos", []):             # o vilão secreto nem nome tem nos livros abertos
        ok(m["texto"] in L["5_Aventuras"] and not any(v["muda"] in jog for v in m["var"]), f"{j}: {m['nome']} fora do livro de aventuras")
        ok(m["nome"].split()[0] not in jog, f"{j}: {m['nome']} aparece pro jogador")
    for f in D.get("figurantes", []):
        ok(f["segredo"] not in jog and f["jogo"] not in jog and f["segredo"] in mes, f"{j}: segredo de {f['nome']}")
        ok((f["texto"] in jog) != bool(f.get("oculto")), f"{j}: {f['nome']} no livro errado")
        ok(not any(e["id"] == f["id"] for e in D["especies"]), f"{j}: {f['nome']} não é jogável")
    for e in D.get("especies_unicas", []):
        ok(sum(p["especie"] == e["nome"] for p in D["prontos"]) == 1 and f"### {e['plural']}" not in jog, f"{j}: {e['nome']} é um só")
    for e in D["especies"]:
        for n, _, fig, texto, muda in e.get("linhagens", []):
            ok(f"#### {n}" in jog and muda in jog and (not fig or fig in arte), f"{j}: linhagem {n}")
    for r in D.get("regentes", []):
        ok(not any(x in jog for x in (r["fraq"], r["solta"], r["era"], r["pediu"])), f"{j}: segredo de {r['nome']} vazou")
        ok(r["mudou"] in jog and r["empresta"][1] in mes, f"{j}: {r['nome']} fora dos livros")
    # marcas, links e figuras
    for f, t in L.items():
        ok("{{" not in t, f"{j}/{f}: marca sobrando")
        for l in re.findall(r"\]\(([^)#]+)\)", t) + re.findall(r'src="([^"]+)"', t):
            ok(l.startswith("http") or (RAIZ / j / unquote(l)).exists(), f"{j}/{f}: {l}")
    # PDFs
    pdfs = sorted((RAIZ / j / "pdf").glob("*.pdf"))
    ok(len(pdfs) == 6, f"{j}: {len(pdfs)} PDFs")
    for p in pdfs:
        ok(all((g.extract_text() or "").strip() for g in PdfReader(p).pages), f"{p.name}: página vazia")
    ficha = next(p for p in pdfs if "Ficha" in p.name)
    campos = PdfReader(ficha).get_fields()
    ok(len(PdfReader(ficha).pages) == 7 and len([c for c in campos if not re.match(r"p\d_", c)]) > 45, f"{j}: ficha")
    pre = {"roxo_como_o_vinho": "a_", "cemiterio_das_fadas": "d_", "inferno_abissal": "a_"}[j]
    for i, p in enumerate(D["prontos"], 1):
        for a, v in zip(ATR[j], p.get("atr") or p["dados"]):
            ok(campos[f"p{i}_{pre}{a}"]["/V"] == str(v), f"{p['nome']}: {a} na ficha")
        ok(all(x in campos[f"p{i}_poder"]["/V"] for x in p["poderes"]), f"{p['nome']}: poder na ficha")
    for n in ("Mapa_das_Cortes", "Mapa_do_Mundo", "Cena"):
        ok((RAIZ / j / f"{n}.png").exists(), f"{j}: falta {n}")
ok(len(novos) == len(set(novos)), "povo novo repetido entre os jogos")

# o que o usuário decidiu sobre cada mundo
R, C, I = (contas.ler(j) for j in COR)
ler = lambda j, n: (RAIZ / j / f"{n}.md").read_text(encoding="utf-8")
POVO = lambda D, g=None: {e["id"] for e in D["especies"] if g in (None, e["grupo"])}
SUMIU_ROXO = {"ferrenho", "humano", "mareano", "urutau", "androide", "bis", "quitino", "palido"}
ok(POVO(R, "antigo") == ANTIGOS - SUMIU_ROXO, "Roxo: povos antigos")
ok(POVO(R, "banquete") == {"spriggan", "bugbear", "ogro", "trollpedra", "noitibo"} and "espinhado" in POVO(R, "safra"), "Roxo: quem evoluiu no banquete")
lin = {e["id"]: [l[0] for l in e.get("linhagens", [])] for e in R["especies"]}
ok(lin["feral"] == ["Lobo", "Queixada", "Sucuri", "Suricato", "Meio-suricato"] and set(lin["abelhudo"]) == {"Abelha", "Vespa", "Joaninha", "Formiga"} and lin["goblin"] == ["Goblin", "Hobgoblin"], f"Roxo: linhagens {lin}")
ok(sum(f["sub"].startswith("Mareano") for f in R["figurantes"]) == 5, "Roxo: cinco mareanos")
ok(not any("Prego" in ler("roxo_como_o_vinho", n).replace("Dalva Prego-Torto", "") for n in ("1_Livro_do_Jogador", "2_Livro_do_Mundo")), "Roxo: a princesa escondida apareceu pro jogador")
ok("morto em batalha" in ler("roxo_como_o_vinho", "1_Livro_do_Jogador") and "**Morreu em batalha**" in ler("roxo_como_o_vinho", "3_Livro_do_Mestre"), "Roxo: a morte de Quebranto")
ok(all("Bênção de Baco" in ler("roxo_como_o_vinho", n) and "Toque do Delírio" in ler("roxo_como_o_vinho", n) for n in ("1_Livro_do_Jogador", "3_Livro_do_Mestre")), "Roxo: as armas de Amaro")
ok("caldeirão" not in ler("roxo_como_o_vinho", "5_Aventuras").split("O Último Armário")[-1] and "bicho-papão" in R["secretos"][0]["texto"], "Roxo: Kooka como foi pedido")
ok(len([x for m in I["monstros"] if m.get("familia") == "tigre" for x in (m, *m["var"])]) == 5, "Inferno: os tigres")
ok(not re.search(r"(?i)bugbear(?: com bugbear)? nasce goblin|não herda a mudança", "".join(ler("roxo_como_o_vinho", n) for n in ("1_Livro_do_Jogador", "2_Livro_do_Mundo", "3_Livro_do_Mestre"))) and "definitiva e passa pros filhos" in ler("roxo_como_o_vinho", "1_Livro_do_Jogador"), "Roxo: a mudança do banquete é hereditária")
for j, D in (("roxo_como_o_vinho", R), ("cemiterio_das_fadas", C), ("inferno_abissal", I)):     # o Livro do Mundo se sustenta sozinho
    mundo = ler(j, "2_Livro_do_Mundo")
    for e in D["especies"]:
        ok(f"\n### {e['plural']}\n" in mundo and all(e["mundo"][k] in mundo for k in ("onde", "quantos", "historia", "corpo", "casa", "outros")), f"{j}: {e['plural']} fora do Livro do Mundo")
        ok(all(f"- **{l[0]}.** {l[3]}" in mundo for l in e.get("linhagens", [])), f"{j}: linhagens de {e['plural']} fora do Livro do Mundo")
SAIU = {"mareano", "urutau", "nomeado", "androide", "capivano", "micelial", "cinzarro", "bis", "palido", "alisio"}
ok(POVO(C, "antigo") == ANTIGOS - {"humano", "feerico", "toupo"} - SAIU and "geminado" not in POVO(C) and any(m["id"] == "geminado" for m in C["monstros"]), "Cemitério: povos (humano, feérico e toupo são restante, apagado e coveiro)")
for n, _ in LIVROS:
    achou = re.findall(r"(?i)\bmarean\w+|\burutau\w*|\bandroides?\b|\bcapivan\w+|\bmicelia\w+|\bcinzarros?\b|\bal[íi]sios?\b|\bnomeados\b|\bpálidos\b", ler("cemiterio_das_fadas", n))
    ok(not achou, f"Cemitério/{n}: povo que saiu {set(achou)}")
ok(POVO(I) & {"humano", "feerico", "ferrenho", "avulsa", "jejuador"} == set() and "danado" in POVO(I), "Inferno: povos")
ok(not any(re.search(r"(?i)jejuador", ler("inferno_abissal", n)) for n, _ in LIVROS), "Inferno: jejuador")
ok(not any(re.search(r"(?i)setenta e três|quatrocentas e (doze|catorze) (procurad|debaixo)|três mil na torre|nove mil", ler("inferno_abissal", n)) for n, _ in LIVROS), "Inferno: número antigo dos últimos")
ok(sum(m.get("familia") == "mutante" for m in C["monstros"]) >= 2, "Cemitério: mutantes")
fora = ler("cemiterio_das_fadas", "1_Livro_do_Jogador") + ler("cemiterio_das_fadas", "2_Livro_do_Mundo")
ok("Mapa_do_Mundo" not in fora and not any(t["texto"] in fora or any(l[1] in fora for l in t["lugares"]) for t in C["terras"]), "Cemitério: o jogador ficou sabendo do mundo de fora")
ok("Quebranto e Cromo morreram na guerra" in ler("cemiterio_das_fadas", "3_Livro_do_Mestre") and not any(re.search(r"\bCromo\b|gato branco", ler("cemiterio_das_fadas", n)) for n in ("1_Livro_do_Jogador", "2_Livro_do_Mundo", "4_Bestiario", "5_Aventuras")), "Cemitério: o gato ainda anda por aí")
ok(I["monstros"][0]["id"] == "papatripas" and "Banquete" in ler("inferno_abissal", "1_Livro_do_Jogador"), "Inferno: papa-tripas")

# as contas do nome do imperador
mes = (RAIZ / "inferno_abissal/3_Livro_do_Mestre.md").read_text(encoding="utf-8")
ok(len("ICARUSQUEBRANTO") == 15, "quinze letras")
faz = mes[mes.index("| Façanha | Letras |"):mes.index("Riscar as nove")]
ok("são seis" in faz and 6 + sum(int(x) for x in re.findall(r"\| (\d) \|", faz)) == 15, "façanhas não somam quinze letras")
ok(len(I["regentes"]) == 7 and len({r["povo"].split(",")[0] for r in I["regentes"]}) == 7, "regentes")
ok((mes + (RAIZ / "inferno_abissal/4_Bestiario.md").read_text(encoding="utf-8")).count("−90 de Vida") >= 2 and "−40 de Vida" not in mes, "número antigo do Icarus")

# continuidade: o litoral dos seis mapas é o do universo. Lê a imagem pronta: a água tem cinco
# cores exatas, então célula de água onde o original tem terra é costa que mudou de lugar.
from mapas import base
base.mundo()
perto = base.mundo.solo.copy()
longe = base.mapa_global(so_terreno=True)[2]
hexa = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
for j in COR:
    mar = {hexa(c) for c in contas.ler(j)["mapa"]["mar"]}
    for nome, solo in (("Mapa_das_Cortes", perto), ("Mapa_do_Mundo", longe)):
        im = np.array(Image.open(RAIZ / j / f"{nome}.png").convert("RGB"))
        ok(im.shape == (270 * 4, 480 * 4, 3), f"{j}/{nome}: tamanho")
        cel = im[1::4, 1::4].astype(int)
        agua = np.isin(cel[..., 0] * 65536 + cel[..., 1] * 256 + cel[..., 2], [r * 65536 + g * 256 + b for r, g, b in mar])
        ok((agua & solo).sum() < solo.sum() * .005, f"{j}/{nome}: água em {(agua & solo).sum()} células que são terra")
        ok(agua[~solo].mean() > .6, f"{j}/{nome}: só {agua[~solo].mean():.0%} do mar continua mar")

print("\n".join("FALHA  " + f for f in falhas) or f"tudo certo: 3 jogos, {sum(len(x['especies']) for x in (R, C, I))} povos jogáveis, 36 ofícios, {sum(len(x['poderes']) for x in (R, C, I))} poderes, {sum(len(x['monstros']) for x in (R, C, I))} criaturas, 24 reinos, 7 regentes, 18 personagens prontos e 18 PDFs")
sys.exit(bool(falhas))
