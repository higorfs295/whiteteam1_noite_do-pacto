"""
Confere o RPG inteiro. Uso: python3 verificar.py   (sai com erro se algo falhar)
"""
import re
import subprocess
import sys
from urllib.parse import unquote
from pypdf import PdfReader
from regras import GRIMORIO, SECRETOS, ANTECEDENTES, IMPLANTES, TALENTOS, LINHAGENS, HIBRIDOS, TERRAS, tracos, linhagem, do_caminho, tipo_hibrido, RPG, UNI, OFICIOS, CLAUSULAS, EQUIP, PRONTOS, PERICIAS, POVOS, MONSTROS, REGIOES, ATR_DE, PAPEL, bonus_canon, pericia, treinos, ficha_monstro, ler

falhas = []


def ok(cond, msg):
    if not cond:
        falhas.append(msg)


T = ler(RPG / "dados/tabelas.json")
# personagens batem com as notas da história original e com o orçamento do nível 3
for p in PRONTOS:
    for n, v in p["canon"].items():
        ok(pericia(p, n) == bonus_canon(v), f"{p['nome']}: {n} deveria ser {bonus_canon(v)}, deu {pericia(p, n)}")
    ok(len(p["treino"]) + 2 * len(p["mestre"]) == treinos(3, len(p["defeito"])), f"{p['nome']}: treinos fora do orçamento")
    ok(sum(p["atr"].values()) == 3 and max(p["atr"].values()) <= 3, f"{p['nome']}: soma de atributos")
    ok(1 <= len(p["defeito"]) <= 3, f"{p['nome']}: defeitos")
    ok(not set(p["treino"]) & set(p["defeito"]), f"{p['nome']}: treino e defeito na mesma perícia")
    armas = {a[0]: a[1] for a in EQUIP["armas"]}
    for a, d, at in p["arma"]:
        ok(armas.get(a) == d and at in PERICIAS, f"{p['nome']}: arma {a}")
    ok(len(tracos(p)) == 3 and linhagem(p) and p["antecedente"] in ANTECEDENTES and do_caminho(p, 3), f"{p['nome']}: origem")
    if h := p.get("hibrido"):
        ok(h["a"] in (0, 1, "t") and h["b"] in (0, 1, "t") + ((2,) if h["com"] == "humano" else ()) and [h["a"], h["b"]].count("t") <= 1, f"{p['nome']}: vantagens de híbrido")
        ok(h["peso"] in (p["povo"], h["com"]) and h["peso"] != "humano", f"{p['nome']}: peso de híbrido")
        ok("t" not in (h["a"], h["b"]) or tipo_hibrido(p["povo"], h["com"]), f"{p['nome']}: tipo sem nome")
    ok(all(i in {x[1] for x in IMPLANTES} for i in p.get("implantes", [])), f"{p['nome']}: implante")
    for c in p.get("clausulas", []):
        ok(any(x[1] == c for x in CLAUSULAS), f"{p['nome']}: cláusula {c}")
for o in OFICIOS.values():
    ok(all(q in ATR_DE for q in o["pericias"]) and len(o["pericias"]) == 5, f"{o['nome']}: perícias")
    ok([h[0] for h in o["hab"]] == [1, 1, 3, 5, 7, 10], f"{o['nome']}: níveis das habilidades")
    ok(o["atr"] in PERICIAS and all(r in PERICIAS for r in o["resist"]), f"{o['nome']}: atributos")
    ok(len(o["caminhos"]) == 2 and all([h[0] for h in c[2]] == [2, 6, 9] for c in o["caminhos"]), f"{o['nome']}: caminhos")
ok(set(LINHAGENS) == set(POVOS) and all(len(v) >= 3 for v in LINHAGENS.values()), "linhagens")
ok(all(h[2] in POVOS and h[3] in POVOS for h in HIBRIDOS["tipos"]), "tipos de híbrido")
for nome, lista in (("ofícios", [o["nome"] for o in OFICIOS.values()]), ("cláusulas", [c[1] for c in CLAUSULAS]), ("talentos", [x[0] for x in TALENTOS]), ("implantes", [x[1] for x in IMPLANTES])):
    ok(len(lista) == len(set(lista)), f"nome repetido em {nome}")
for p in POVOS.values():
    ok(len(p["traco"]) == 3, f"{p['nome']}: traços")
# tabelas têm o tamanho do dado
for k, n in (("ganchos", 12), ("rua", 20), ("nomes", 10), ("complicacoes", 10), ("clausulas", 8), ("reliquias", 10), ("nomes2", 10)):
    ok(len(T[k]) == n and len({str(x) for x in T[k]}) == n, f"tabela {k}")
ok(set(T["encontros"]) == set(REGIOES), "encontros não cobrem todas as regiões")
for k in ("viagem", "faccoes"):
    ok(set(T[k]) == set(TERRAS), f"{k}: falta terra")
ok(all(len(v) == 6 for v in T["viagem"].values()), "viagem não tem seis eventos")
ok(all(len(v) == 12 and len(set(v)) == 12 for g in ("gerador", "lugar") for v in T[g].values()), "geradores não têm doze linhas")
ok(all(len(v) == 3 for v in T["encontros"].values()), "encontros sem três cenas")
# monstros
for m in MONSTROS + SECRETOS:
    for x in [m] + m["var"]:
        ok(x["papel"] in PAPEL, x["nome"]), ok(ficha_monstro(x["nd"], x["papel"])["vida"] > 0, x["nome"])
        ok((UNI / f"Arte/grandes/{x['id']}.png").exists(), f"{x['nome']}: sem arte")
    ok(all((UNI / f"Arte/grandes/{f['id']}.png").exists() and f["quando"] and f["muda"] for f in m.get("formas", [])), f"{m['nome']}: forma incompleta")
# todo monstro citado com ND nos textos tem o ND certo
norma = lambda s: " ".join(w.rstrip("s") for w in re.split(r"[ -]", re.sub(r"^(um|uma|o|a) ", "", s.lower().replace("ões", "ão"))))
nds = {norma(x["nome"]): x["nd"] for m in MONSTROS + SECRETOS for x in [m] + m["var"]}
# equipamento: nada repetido, todo especial com defeito e ícone, todo saque de receita existe
ok(len(OFICIOS) >= 18, "ofícios")
for k in ("armas", "armaduras", "itens", "ferramentas"):
    ns = [x[0] for x in EQUIP[k]]
    ok(len(ns) == len(set(ns)), f"{k}: nome repetido")
ok(all(f[1] in ATR_DE for f in EQUIP["ferramentas"]), "ferramenta com perícia que não existe")
from gerar_livros import arquivo_de
for i in EQUIP["especiais"]:
    ok(i["grau"] in (1, 2, 3) and i["defeito"] and i["faz"] and (UNI / "Arte/achados" / arquivo_de(i["nome"])).exists(), f"{i['nome']}: incompleto")
saques = {m["saque"].lower() for m in MONSTROS}
ok(all(any(r[0].lower() in s for s in saques) for r in EQUIP["receitas"]), "receita com saque que nenhum monstro deixa")
ok(len(GRIMORIO) == 12 and not {g[1] for g in GRIMORIO} & {c[1] for c in CLAUSULAS}, "grimório repete cláusula")
# os segredos não vazam nos livros e telas que jogador abre
for f in [RPG / f"livros/{n}.md" for n in ("01_Livro_do_Jogador", "03_Livro_do_Mundo", "04_Bestiario", "10_Arsenal")] + [UNI / f"0{n}" for n in ("1_Historia_do_Mundo.md", "2_Povos.md", "3_Bestiario.md", "4_Lugares.md")]:
    t = f.read_text(encoding="utf-8")
    for m in SECRETOS:
        for x in [m] + m["var"]:
            ok(x["nome"] not in t, f"{f.name}: vazou {x['nome']}")
# meio-morto é estéril nas duas pontas
ok(all("estéril" in (RPG / f"livros/{n}.md").read_text(encoding="utf-8") for n in ("01_Livro_do_Jogador", "03_Livro_do_Mundo")), "meio-morto")
# aventuras de iniciante: no mínimo seis, com luta dentro do orçamento da ficha indicada
t = (RPG / "livros/fonte/09_Primeiros_Passos.md").read_text(encoding="utf-8")
lutas = re.findall(r"\| Ficha nova \| Ficha pronta \|\n\|---\|---\|\n\| (.*?) \| (.*?) \|\n", t)
QT = {"Um": 1, "Uma": 1, "um": 1, "uma": 1, "Dois": 2, "Duas": 2, "dois": 2, "Três": 3, "três": 3, "Quatro": 4}
soma = lambda s: sum(QT[a] * int(b) for a, b in re.findall(r"(\w+) \*\*[^*]+\*\* \(ND (\d+)\)", s))
ok(len(lutas) >= 6, "iniciantes: menos de seis aventuras")
for i, (nova, pronta) in enumerate(lutas, 1):
    ok(1 <= soma(nova) <= 3 and 5 <= soma(pronta) <= 9, f"iniciantes, aventura {i}: ND {soma(nova)} e {soma(pronta)}")
for f in (RPG / "livros/fonte").glob("*.md"):
    for nome, nd in re.findall(r"\*\*([^*]+)\*\* \(ND (\d+)", f.read_text(encoding="utf-8")):
        ok(nds.get(norma(nome)) == int(nd), f"{f.name}: {nome} com ND {nd}, bestiário diz {nds.get(norma(nome))}")
# livros não têm marca sobrando e nenhum link quebra
for f in list(RPG.rglob("*.md")):
    t = f.read_text(encoding="utf-8")
    if f.parent.name != "fonte":
        ok("{{" not in t, f"{f.name}: marca sobrando")
        for l in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", t) + re.findall(r'src="([^"]+)"', t):
            if not l.startswith("http"):
                ok((f.parent / unquote(l)).exists(), f"{f.relative_to(RPG)}: link {l}")
# PDFs abrem, têm texto e a ficha tem campos
pdfs = list(RPG.rglob("*.pdf"))
ok(len(pdfs) == 19, f"esperava 19 PDFs, achei {len(pdfs)}")
for f in pdfs:
    r = PdfReader(f)
    ok(all((pg.extract_text() or "").strip() for pg in r.pages), f"{f.name}: página vazia")
ok(len(PdfReader(RPG / "fichas/Ficha_de_Personagem.pdf").get_fields()) > 150, "ficha sem campos")
ok(PdfReader(RPG / "fichas/Personagens_Prontos.pdf").get_fields()["ivone_p_Conhecer o terreno"]["/V"] == "+5", "Ivone deveria ter +5")
txt = " ".join(PdfReader(RPG / "mesa/Escudo_do_Mestre.pdf").pages[3].extract_text().split())
for x in T["rua"] + T["ganchos"] + T["complicacoes"] + T["clausulas"]:
    ok(x.replace(" ", "") in txt.replace(" ", ""), f"escudo cortou: {x}")
# telas não pedem nada pra internet
for f in (RPG / "mesa/Mesa_de_Dados.html", RPG / "fichas/Ficha_de_Personagem.html"):
    ok(not re.search(r'(?:src|href)="https?:|url\(https?:|fetch\(', f.read_text(encoding="utf-8")), f"{f.name}: usa rede")
r = subprocess.run(["node", "--test", *map(str, (RPG / "testes").glob("*.test.js"))], capture_output=True, text=True)
cartas = " ".join(PdfReader(RPG / "mesa/Escudo_do_Mestre.pdf").pages[4].extract_text().split()).replace(" ", "")
ok(all(x["falha"].replace(" ", "") in cartas for x in TERRAS.values()), "escudo cortou uma lei de terra")
ok(len(PdfReader(RPG / "mesa/Escudo_do_Mestre.pdf").pages) == 5 and len(PdfReader(RPG / "mesa/Folhas_de_Apoio.pdf").pages) == 8 and len(PdfReader(RPG / "mapas/Mapas.pdf").pages) == 5, "escudo, folhas ou mapas com página sobrando")
ok(r.returncode == 0, "testes dos dados falharam:\n" + r.stdout[-800:])

print("\n".join("FALHA  " + f for f in falhas) or f"tudo certo: {len(PRONTOS)} personagens, {len(MONSTROS)} espécies e {len(SECRETOS)} secretas, {len(OFICIOS)} ofícios, {len(EQUIP['especiais'])} objetos especiais, {len(CLAUSULAS)} cláusulas, {len(pdfs)} PDFs")
sys.exit(bool(falhas))
