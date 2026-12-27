"""
Salva a arte de cada jogo em <jogo>/arte, ampliada 8 vezes. Uso: python3 arte.py

Só o que o jogo usa: os povos, as criaturas com variantes e as figuras citadas com {{FIG}}.
"""
import json
import re
from pathlib import Path
import feras_futuras as F
import feras_abismo as A
import feras_jardim as J
import feras_cemiterio as C
import feras_evoluidas as E
from gente_futura import ROXO, CEMITERIO, INFERNO
from gente import corpo, POVOS
from pixel import amplia

RAIZ = Path(__file__).resolve().parent.parent
GENTE = {"roxo_como_o_vinho": ROXO, "cemiterio_das_fadas": CEMITERIO, "inferno_abissal": INFERNO}


def desenha(i, v=""):
    if v in E.FIGURAS:
        return E.FIGURAS[v]()
    for M in (E, J, C, A, F):                      # o módulo mais novo vence: J redesenha o pretendente
        if i in getattr(M, "FIGURAS", {}):
            return M.FIGURAS[i]()
        if i in M.DESENHO:
            return M.DESENHO[i](0, v)
    raise KeyError(i)


def pessoa(i, gente):
    """Povo, linhagem ou morador. Quem não tem desenho próprio usa o corpo da pasta 09."""
    if i in E.FIGURAS:
        return E.FIGURAS[i]()
    g = gente.get(i) or C.POVOS.get(i) or POVOS[i]
    return g(0) if callable(g) else corpo(g, 0)


def main():
    for j, gente in GENTE.items():
        D = json.loads((RAIZ / j / "dados.json").read_text(encoding="utf-8"))
        saida = RAIZ / j / "arte"
        saida.mkdir(exist_ok=True)
        todos = D["especies"] + D.get("especies_unicas", []) + D.get("figurantes", [])
        fig = {i: pessoa(i, gente) for i in [e["id"] for e in todos] + [l[2] for e in D["especies"] for l in e.get("linhagens", []) if l[2]]}
        for m in D["monstros"] + D.get("secretos", []):
            fig[m["id"]] = desenha(m["id"])
            fig.update({v["id"]: desenha(m["id"], v["id"]) for v in m.get("var", [])})
        fig.update({r["id"]: desenha(r["id"]) for r in D.get("regentes", [])})
        for f in (RAIZ / j / "fonte").glob("*.md"):
            t = f.read_text(encoding="utf-8")
            soltas = re.findall(r"\{\{FIG (\w+)", t) + [i for par in re.findall(r"\{\{PAR ([^}]*)\}\}", t) for i in par.split("|")[::2]]
            fig.update({i: desenha(i) for i in soltas if i not in fig})
        for velho in saida.glob("*.png"):          # figura de povo que saiu do jogo não fica pra trás
            if velho.stem not in fig:
                velho.unlink()
        for i, im in fig.items():
            amplia(im, 8 if im.width < 200 else 4).save(saida / f"{i}.png", optimize=True)
        print(j, len(fig), "figuras")


if __name__ == "__main__":
    main()
