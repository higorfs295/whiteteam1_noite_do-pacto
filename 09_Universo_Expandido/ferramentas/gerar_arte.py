"""
Gera todos os sprites do universo em ../Arte. Uso: python3 gerar_arte.py

- personagens/, povos/ (com linhagens e híbridos) e aventureiros/: folha de 6 quadros de 24x34 (parado, 4 de andar, pulo)
- monstros/: folha de 2 quadros, um arquivo por espécie e por variante
- grandes/: o primeiro quadro de cada um, ampliado 8x, pra documento e impressão
- catalogo.png: todo mundo numa imagem só
"""
import json
from pathlib import Path
from PIL import Image
from pixel import amplia, tira
from gente import PERSONAGENS, POVOS, LINHAGENS, HIBRIDOS, AVENTUREIROS, folha, corpo
from feras import DESENHO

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
    monstros = json.loads((DADOS / "monstros.json").read_text(encoding="utf-8"))
    for m in monstros:
        for v in [""] + [x["id"] for x in m["var"]]:
            quadros = [DESENHO[m["id"]](q, v) for q in (0, 1)]
            nome = v or m["id"]
            salva(tira(quadros), "monstros", nome + ".png")
            salva(amplia(quadros[0], 8), "grandes", nome + ".png")
            amostras.append(quadros[0])
    # catálogo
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
    salva(cat, "catalogo.png")
    print(f"{len(amostras)} figuras em {ARTE}")


if __name__ == "__main__":
    main()
