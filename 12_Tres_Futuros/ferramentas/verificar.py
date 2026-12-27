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
from livros import COR, ATR
from fichas import ARTES

RAIZ = Path(__file__).resolve().parent.parent
falhas = []


def ok(c, m):
    if not c:
        falhas.append(m)


CHAVES = {"roxo_como_o_vinho": ("corpo", "nomeq", "guarda", "dano"), "cemiterio_das_fadas": ("carne", "golpe", "vem"), "inferno_abissal": ("alvo", "vida", "dano")}
povos = []
for j in COR:
    D = contas.ler(j)
    jog, mes = ((RAIZ / j / f"{n}.md").read_text(encoding="utf-8") for n in ("1_Livro_do_Jogador", "2_Livro_do_Mestre"))
    ok(len(D["reinos"]) == 8 and len(D["especies"]) == 8 and len(D["oficios"]) == 6 and len(D["monstros"]) == 6 and len(D["prontos"]) == 4, f"{j}: contagem")
    povos += [e["nome"] for e in D["especies"]]
    for e in D["especies"]:
        ok(len(e["tracos"]) == 2 and e["peso"] and e["trato"], f"{j}: {e['nome']} incompleto")
    for o in D["oficios"]:
        ok(len(o["talentos"]) == 3 and len(o["dom"]) == 2, f"{j}: {o['nome']}")
    arte = {p.stem for p in (RAIZ / j / "arte").glob("*.png")}
    for m in D["monstros"] + D.get("regentes", []):
        ok(all(k in m for k in CHAVES[j]) and m["hab"] and m["fraq"], f"{j}: {m['nome']} sem número")
        ok({m["id"], *(v["id"] for v in m.get("var", []))} <= arte, f"{j}: {m['nome']} sem arte")
    # personagens prontos seguem a regra do próprio livro
    for p in D["prontos"]:
        o = next((x for x in D["oficios"] if x["nome"] == p["oficio"]), None)
        ok(o and p["talento"] in [t[0] for t in o["talentos"]] and any(e["nome"] == p["especie"] for e in D["especies"]), f"{p['nome']}: origem")
        v = p.get("atr") or p["dados"]
        ok(sorted(v) == {"roxo_como_o_vinho": [1, 2, 2, 3], "cemiterio_das_fadas": ["d10", "d6", "d6", "d8"], "inferno_abissal": [1, 1, 2, 3]}[j], f"{p['nome']}: atributos {v}")
        if "artes" in p:
            a = {x.rsplit(" ", 1)[0]: int(x[-1]) for x in p["artes"].split(", ")}
            ok(set(a) <= {x for g in ARTES.values() for x in g}, f"{p['nome']}: arte que não existe")
            a[o["arte"]] -= 1
            ok(sorted(x for x in a.values() if x) == [1, 1, 1, 2, 2, 2], f"{p['nome']}: artes {a}")
        if "meios" in p:
            ok(o["meio"] in p["meios"] and p["meios"].count("d6") == 2, f"{p['nome']}: meios")
    # nada de segredo no livro que o jogador abre
    for r in D["reinos"]:
        ok(r["esconde"] not in jog and r["esconde"] in mes, f"{j}: segredo de {r['nome']} no lugar errado")
    for m in D["monstros"]:
        ok(m["fraq"] not in jog, f"{j}: fraqueza de {m['nome']} vazou")
    for r in D.get("regentes", []):
        ok(not any(x in jog for x in (r["fraq"], r["solta"], r["era"], r["pediu"])), f"{j}: segredo de {r['nome']} vazou")
        ok(r["mudou"] in jog and r["empresta"][1] in mes, f"{j}: {r['nome']} fora dos livros")
    # marcas, links e figuras
    for f, t in (("jogador", jog), ("mestre", mes)):
        ok("{{" not in t, f"{j}/{f}: marca sobrando")
        for l in re.findall(r"\]\(([^)#]+)\)", t) + re.findall(r'src="([^"]+)"', t):
            ok(l.startswith("http") or (RAIZ / j / unquote(l)).exists(), f"{j}/{f}: {l}")
    # PDFs
    pdfs = sorted((RAIZ / j / "pdf").glob("*.pdf"))
    ok(len(pdfs) == 3, f"{j}: {len(pdfs)} PDFs")
    for p in pdfs:
        ok(all((g.extract_text() or "").strip() for g in PdfReader(p).pages), f"{p.name}: página vazia")
    ficha = next(p for p in pdfs if "Ficha" in p.name)
    campos = PdfReader(ficha).get_fields()
    ok(len(PdfReader(ficha).pages) == 5 and len([c for c in campos if not re.match(r"p\d_", c)]) > 45, f"{j}: ficha")
    pre = {"roxo_como_o_vinho": "a_", "cemiterio_das_fadas": "d_", "inferno_abissal": "a_"}[j]
    for i, p in enumerate(D["prontos"], 1):
        for a, v in zip(ATR[j], p.get("atr") or p["dados"]):
            ok(campos[f"p{i}_{pre}{a}"]["/V"] == str(v), f"{p['nome']}: {a} na ficha")
    for n in ("Mapa_das_Cortes", "Mapa_do_Mundo", "Cena"):
        ok((RAIZ / j / f"{n}.png").exists(), f"{j}: falta {n}")
ok(len(povos) == len(set(povos)) == 24, "povo repetido entre os jogos")

# as contas do nome do imperador
I = contas.ler("inferno_abissal")
mes = (RAIZ / "inferno_abissal/2_Livro_do_Mestre.md").read_text(encoding="utf-8")
ok(len("ICARUSQUEBRANTO") == 15, "quinze letras")
faz = mes[mes.index("| Façanha | Letras |"):mes.index("Riscar as nove")]
ok("são seis" in faz and 6 + sum(int(x) for x in re.findall(r"\| (\d) \|", faz)) == 15, "façanhas não somam quinze letras")
ok(len(I["regentes"]) == 7 and len({r["povo"].split(",")[0] for r in I["regentes"]}) == 7, "regentes")
ok(mes.count("−90 de Vida") >= 2 and "−40 de Vida" not in mes, "número antigo do Icarus")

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

print("\n".join("FALHA  " + f for f in falhas) or "tudo certo: 3 jogos, 24 povos, 18 ofícios, 24 reinos, 7 regentes, 12 personagens prontos e 9 PDFs")
sys.exit(bool(falhas))
