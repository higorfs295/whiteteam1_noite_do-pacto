"""
Gera todos os sprites do universo em ../Arte. Uso: python3 gerar_arte.py

- personagens/, povos/ (com linhagens e híbridos) e aventureiros/: folha de 6 quadros de 24x34 (parado, 4 de andar, pulo)
- monstros/: folha de 2 quadros, um arquivo por espécie e por variante
- grandes/: o primeiro quadro de cada um, ampliado 8x, pra documento e impressão
- achados/: ícones dos itens especiais e figuras dos eventos secretos
- catalogo.png: todo mundo numa imagem só; catalogo_segredos.png: só os eventos secretos
"""
import json
import re
import unicodedata
from pathlib import Path
from PIL import Image
from pixel import amplia, tira
from gente import PERSONAGENS, POVOS, LINHAGENS, HIBRIDOS, AVENTUREIROS, COADJUVANTES, folha, corpo
from feras import DESENHO
from feras_secretas import DESENHO as SECRETO
from achados import FIGURAS, ICONE

RAIZ = Path(__file__).resolve().parent.parent
ARTE, DADOS = RAIZ / "Arte", RAIZ / "dados"


def salva(img, *partes):
    p = ARTE.joinpath(*partes)
    p.parent.mkdir(parents=True, exist_ok=True)
    img.save(p, optimize=True)


def main():
    amostras = []
    for pasta, grupo in (("personagens", PERSONAGENS), ("aventureiros", AVENTUREIROS), ("povos", POVOS), ("povos", LINHAGENS), ("povos", HIBRIDOS)):
        for k, p in grupo.items():
            salva(folha(p), pasta, k + ".png")
            salva(amplia(corpo(p, 0), 8), "grandes", k + ".png")
            amostras.append(corpo(p, 0))
    segredos = []
    for arquivo, desenho, lista in (("monstros.json", DESENHO, amostras), ("monstros_secretos.json", SECRETO, segredos)):
        for m in json.loads((DADOS / arquivo).read_text(encoding="utf-8")):
            for v in [""] + [x["id"] for x in m["var"] + m.get("formas", []) if x["id"] != m["id"]]:
                quadros = [desenho[m["id"]](q, v) for q in (0, 1)]
                nome = v or m["id"]
                salva(tira(quadros), "monstros", nome + ".png")
                salva(amplia(quadros[0], 8), "grandes", nome + ".png")
                lista.append(quadros[0])
    for k, p in COADJUVANTES.items():
        salva(amplia(corpo(p, 0), 8), "grandes", k + ".png")
        segredos.append(corpo(p, 0))
    for k, f in FIGURAS.items():
        salva(amplia(f(), 8), "grandes", k + ".png")
        segredos.append(f())
    itens = json.loads((RAIZ.parent / "10_RPG_de_Mesa/dados/equipamento.json").read_text(encoding="utf-8")).get("especiais", [])
    for i in itens:
        forma, a, b = i["icone"]
        salva(amplia(ICONE[forma](a, b), 6), "achados", arquivo_de(i["nome"]))
    catalogo(amostras, "catalogo.png")
    catalogo(segredos, "catalogo_segredos.png")
    print(f"{len(amostras)} figuras, {len(segredos)} dos eventos secretos e {len(itens)} itens em {ARTE}")


def arquivo_de(nome):
    """'Faca de Desatar' -> 'faca_de_desatar.png'"""
    s = unicodedata.normalize("NFKD", nome.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_") + ".png"


def catalogo(amostras, arquivo):
    k, larg, x, y, alt = 4, 1920, 24, 24, 0
    pos = []
    for a in amostras:
        w, h = a.width * k, a.height * k
        if x + w > larg - 24:
            x, y, alt = 24, y + alt + 28, 0
        pos.append((a, x, y))
        x, alt = x + w + 28, max(alt, h)
    cat = Image.new("RGB", (larg, y + alt + 24), (34, 48, 62))
    for a, x, y in pos:
        g = amplia(a, k)
        cat.paste(g, (x, y), g)
    salva(cat, arquivo)


if __name__ == "__main__":
    main()
