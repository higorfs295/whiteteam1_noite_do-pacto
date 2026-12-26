"""
Desenha a ficha de personagem em PDF com campos preenchíveis. Uso: python3 gerar_fichas.py

  fichas/Ficha_de_Personagem.pdf   em branco, pra digitar ou imprimir
  fichas/Personagens_Prontos.pdf   doze no nível 3: os seis da Noite do Pacto e seis de outras terras (os campos continuam editáveis)

Os rótulos usam as fontes do repositório. O que se digita usa Helvetica, porque
é a fonte que todo leitor de PDF tem e aceita acentos do português.
"""
import io
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.lib.utils import simpleSplit
from regras import RPG, UNI, OFICIOS, CLAUSULAS, PERICIAS, PRONTOS, ANTECEDENTES, IMPLANTES, dominio, vida, tinta, pericia, nome_povo, tracos, linhagem, do_caminho

F = RPG.parent / "08_Identidade_e_Creditos/Fontes"
for n, a in (("Ti", "TitilliumWeb-Regular"), ("TiB", "TitilliumWeb-SemiBold"), ("Do", "Dosis-Bold")):
    pdfmetrics.registerFont(TTFont(n, str(F / f"{a}.ttf")))
NAVY, SUAVE, PAINEL, AMBAR, LINHA = map(HexColor, ("#12324A", "#44505D", "#F1F3F5", "#94600E", "#9AA5AF"))
L, A = A4
M = 12 * mm


class Ficha:
    """Coordenadas em mm a partir do canto de cima, pra ler como a folha."""

    def __init__(s, c, pref, d):
        s.c, s.p, s.d = c, pref, d

    def y(s, y, h=0):
        return A - (y + h) * mm

    def txt(s, x, y, t, f="Ti", tam=7.5, cor=SUAVE, alinha="e"):
        s.c.setFont(f, tam), s.c.setFillColor(cor)
        {"e": s.c.drawString, "c": s.c.drawCentredString, "d": s.c.drawRightString}[alinha](x * mm, s.y(y), t)

    def titulo(s, x, y, w, t):
        s.c.setStrokeColor(NAVY), s.c.setLineWidth(1), s.c.line(x * mm, s.y(y), (x + w) * mm, s.y(y))
        s.txt(x, y + 4.6, t, "Do", 11.5, NAVY)

    def campo(s, nome, x, y, w, h, rot="", tam=9, multi=False, centro=False, dica=""):
        v = str(s.d.get(nome, "")).replace("−", "-")   # o sinal de menos tipográfico não existe em WinAnsi
        if multi and v:                                    # o leitor quebra sozinho ao editar; a aparência inicial precisa vir quebrada
            v = "\n".join(l for par in v.split("\n") for l in (simpleSplit(par, "Helvetica", tam, (w - 3.5) * mm) or [""]))
        px, py = (.9, .5) if h > 6.5 else (.9, .2)
        s.c.setFillColor(PAINEL), s.c.setStrokeColor(LINHA), s.c.setLineWidth(.4)
        s.c.rect(x * mm, s.y(y, h), w * mm, h * mm, fill=1)
        s.c.acroForm.textfield(name=s.p + nome, tooltip=dica or rot or nome, value=v, x=(x + px) * mm, y=s.y(y + py, h - 2 * py), width=(w - 2 * px) * mm, height=(h - 2 * py) * mm, fontName="Helvetica", fontSize=tam,
                               borderWidth=0, borderStyle="solid", fillColor=None, borderColor=None, textColor=HexColor("#18222D"), forceBorder=False,
                               fieldFlags="multiline" if multi else "", maxlen=None if multi else 120)
        if rot:
            s.txt(x + (w / 2 if centro else 0), y + h + 3, rot, "Ti", 6.8, SUAVE, "c" if centro else "e")

    def cabe(s, nome, w, h):
        """Maior letra, de meio em meio décimo, em que o texto cabe no campo."""
        tam = 9
        while tam > 4.5 and sum(len(simpleSplit(l, "Helvetica", tam, (w - 3.5) * mm) or [""]) for l in str(s.d.get(nome, "")).split("\n")) * tam * 1.17 > (h - 2) * mm:
            tam -= .05
        return round(tam, 2)

    def caixa(s, nome, x, y, t=3.4, dica=""):
        s.c.acroForm.checkbox(name=s.p + nome, tooltip=dica or nome, checked=bool(s.d.get(nome)), x=x * mm, y=s.y(y, t), size=t * mm, buttonStyle="cross", borderWidth=.6,
                              borderColor=NAVY, fillColor=white, textColor=NAVY, forceBorder=True)

    # ------------------------------------------------------------------ frente
    def frente(s):
        c, W = s.c, 210
        c.setFillColor(NAVY), c.rect(0, A - 17 * mm, L, 17 * mm, fill=1, stroke=0)
        s.txt(12, 11, "Pacto & Brecha", "Do", 20, white)
        s.txt(198, 7.5, "Ficha de personagem · mundo de Arrebol", "Ti", 8.5, white, "d")
        s.txt(198, 12.5, "\"O que não for dito aqui está proibido.\"", "Ti", 8.5, HexColor("#FBE3B0"), "d")
        x = 12
        for n, w, r, tam in (("nome", 54, "Nome que todo mundo usa", 10), ("jogador", 30, "Jogador", 9), ("povo", 41, "Povo ou mistura", 9), ("linhagem", 36, "Linhagem", 9), ("nivel", 13, "Nível", 11)):
            s.campo(n, x, 21, w, 7, r, tam); x += w + 3
        x = 12
        for n, w, r, tam in (("oficio", 41, "Ofício", 9), ("caminho", 41, "Caminho (nível 2)", 9), ("antecedente", 44, "Antecedente", 9), ("conceito", 51, "Conceito em uma frase", 7.5)):
            s.campo(n, x, 33, w, 7, r, tam); x += w + 3
        # atributos
        s.titulo(12, 46, 96, "Atributos e perícias")
        s.txt(108, 50.6, "T treino +2 · M mestre +4 · D defeito −2", "Ti", 6.8, SUAVE, "d")
        yy = 54
        for a, ps in PERICIAS.items():
            c.setFillColor(NAVY), c.rect(12 * mm, s.y(yy, 19.5), 21 * mm, 19.5 * mm, fill=1, stroke=0)
            s.txt(22.5, yy + 5, a, "Do", 10.5, white, "c")
            s.campo("a_" + a, 15.5, yy + 7.5, 14, 9.5, "", 15, dica=f"Atributo {a}")
            for i, (n, corte, _) in enumerate(ps):
                y = yy + i * 6.5
                s.campo("p_" + n, 35, y + .3, 11, 5.6, "", 10, dica=f"Total de {n}")
                s.txt(48, y + 4.3, n, "TiB", 8.6, HexColor("#18222D"))
                for k, l in enumerate("TMD"):
                    s.caixa(f"{l}_{n}", 91.5 + k * 6, y + 1.2, dica=f"{n}: {dict(T='treino', M='mestre', D='defeito')[l]}")
                    if i == 0:
                        s.txt(93.2 + k * 6, y + .4, l, "Ti", 5.8, SUAVE, "c")
            yy += 21.3
        # combate
        s.titulo(112, 46, 86, "Conflito")
        for i, (n, r) in enumerate((("defesa", "Defesa"), ("dominio", "Domínio"), ("iniciativa", "Iniciativa"), ("desl", "Anda (m)"))):
            s.campo(n, 112 + i * 22, 54, 20, 10, r, 14, centro=True)
        for i, (n, r) in enumerate((("vida", "Vida agora"), ("vidamax", "Vida máxima"), ("tinta", "Tinta agora"), ("tintamax", "Tinta máxima"))):
            s.campo(n, 112 + i * 22, 70, 20, 10, r, 14, centro=True)
        s.txt(112, 89.5, "Brechas", "TiB", 8.6, HexColor("#18222D"))
        for i in range(6):
            s.caixa(f"brecha{i}", 126 + i * 5, 86.4, 4, "Brecha disponível")
        s.txt(157.5, 89.5, "Sinos", "TiB", 8.6, HexColor("#18222D"))
        for i in range(3):
            s.caixa(f"sinobom{i}", 167 + i * 4.4, 86.6, 3.6, "Sino a favor")
            s.caixa(f"sinoruim{i}", 184.5 + i * 4.4, 86.6, 3.6, "Sino contra")
        s.txt(173, 93.2, "a favor", "Ti", 6.2, SUAVE, "c"), s.txt(190.5, 93.2, "contra", "Ti", 6.2, SUAVE, "c")
        s.campo("resist", 112, 95, 42, 6.5, "Resistências do ofício (somam Domínio)", 8.5)
        s.campo("cd", 157, 95, 18, 6.5, "CD do ofício", 10, centro=True)
        s.campo("condicao", 178, 95, 20, 6.5, "Condição", 8, centro=True)
        s.titulo(112, 107, 86, "Ataques")
        for i, (t, x) in enumerate((("Arma ou cláusula", 112), ("Ataque", 158), ("Dano", 175))):
            s.txt(x, 116, t, "Ti", 6.8)
        for i in range(4):
            y = 117 + i * 7.2
            s.campo(f"arma{i}", 112, y, 44, 6.2, "", 8.5, dica="Arma"), s.campo(f"atq{i}", 158, y, 15, 6.2, "", 9.5, dica="Bônus de ataque"), s.campo(f"dano{i}", 175, y, 23, 6.2, "", 9.5, dica="Dano")
        s.titulo(112, 149, 86, "Traços e habilidades")
        s.campo("hab", 112, 156, 86, 24.5, "", 0 or 7.5, True, dica="Traços, linhagem, antecedente, habilidades e caminho")
        # pé
        s.titulo(12, 185, 186, "O que move você")
        for i, (n, r) in enumerate((("quer", "O que você quer"), ("deve", "A quem você deve"), ("brechap", "Sua brecha: como alguém te dobraria"))):
            s.campo(n, 12 + i * 63, 192, 60, 19, r, 8.5, True)
        s.titulo(12, 219, 186, "Equipamento")
        s.campo("equip", 12, 226, 140, 40, "", 9, True, dica="Equipamento")
        s.campo("gotas", 156, 226, 42, 9, "Gotas (g)", 12)
        s.campo("saque", 156, 240, 42, 26, "Saques e relíquias", 8.5, True)
        s.txt(12, 280, "Teste: 1d20 + perícia contra a CD (10 · 13 · 16 · 19 · 22). Jogada Boa +3, Jogada Ruim −3. Empate é da defesa. 20 é crítico, 1 dá uma Brecha ao mestre.", "Ti", 7.4)
        s.txt(12, 284.5, "Brecha: rolar de novo, criar um detalhe ou cortar o dano pela metade.  \"Ferro!\": qualquer pessoa diz, a cena para, ninguém explica.", "Ti", 7.4)

    # ------------------------------------------------------------------- verso
    def verso(s, retrato=None):
        c = s.c
        c.setFillColor(NAVY), c.rect(0, A - 9 * mm, L, 9 * mm, fill=1, stroke=0)
        s.txt(12, 6.2, "Contratos, dívidas e memória", "Do", 12, white)
        s.titulo(12, 14, 124, "Dívidas")
        for t, x in (("Quem", 12), ("Tamanho", 54), ("Por quê", 76), ("Paga", 129)):
            s.txt(x, 23, t, "Ti", 6.8)
        for i in range(7):
            y = 24 + i * 7
            s.campo(f"dq{i}", 12, y, 40, 6, "", 8.5, dica="Credor ou devedor"), s.campo(f"dt{i}", 54, y, 20, 6, "", 8.5, dica="Leve, séria ou de vida")
            s.campo(f"dp{i}", 76, y, 51, 6, "", 8.5, dica="Por quê"), s.caixa(f"dok{i}", 130, y + 1.2, 3.6, "Dívida paga")
        s.txt(12, 76.5, "Escreva \"devo\" ou \"me deve\" no porquê. Recusar cobrança: −3 em tudo até reparar.", "Ti", 6.8)
        s.titulo(141, 14, 57, "Retrato")
        c.setStrokeColor(LINHA), c.rect(141 * mm, s.y(21, 56), 57 * mm, 56 * mm)
        if retrato:
            im = Image.open(retrato).convert("RGBA")
            b = io.BytesIO(); im.save(b, "PNG"); b.seek(0)
            esc = min(46 / im.height, 46 / im.width)
            w, h = im.width * esc, im.height * esc
            c.drawImage(ImageReader(b), (141 + (57 - w) / 2) * mm, s.y(21 + (56 - h) / 2, h), w * mm, h * mm, mask="auto")
        s.titulo(12, 82, 186, "Cláusulas e truques")
        for t, x in (("Nome", 12), ("Tinta", 54), ("O que faz", 66), ("Brecha dela", 146)):
            s.txt(x, 91, t, "Ti", 6.8)
        for i in range(6):
            y = 92 + i * 9
            s.campo(f"cn{i}", 12, y, 40, 8, "", 8.5, dica="Cláusula"), s.campo(f"ct{i}", 54, y, 10, 8, "", 9, dica="Custo em Tinta")
            s.campo(f"ce{i}", 66, y, 78, 8, "", 6.6, True, dica="Efeito"), s.campo(f"cb{i}", 146, y, 52, 8, "", 6.6, True, dica="Brecha da cláusula")
        s.titulo(12, 151, 91, "Talentos (níveis 4 e 8)"), s.campo("talentos", 12, 158, 91, 14, "", 7.5, True, dica="Talentos")
        s.titulo(107, 151, 91, "Implantes, e o defeito de cada um"), s.campo("implantes", 107, 158, 91, 14, "", 7.5, True, dica="Implantes")
        s.titulo(12, 177, 91, "Sua gente")
        s.campo("corte", 12, 184, 91, 7, "Corte, matilha, navio ou patrão")
        s.campo("contatos", 12, 196, 91, 26, "", 8.5, True, dica="Contatos")
        s.titulo(107, 177, 91, "Promessas que você fez")
        s.campo("promessas", 107, 184, 91, 38, "", 8.5, True, dica="Promessas em aberto")
        s.titulo(12, 227, 186, "Anotações")
        s.campo("notas", 12, 234, 130, 48, "", min(6.6, s.cabe("notas", 130, 48)) if s.d else 8.5, True, dica="Anotações")
        c.setDash(3, 2), c.setStrokeColor(AMBAR), c.rect(146 * mm, s.y(234, 48), 52 * mm, 48 * mm), c.setDash()
        s.txt(172, 240, "Nome verdadeiro", "Do", 11, AMBAR, "c")
        for i, t in enumerate(("Escreva, recorte, dobre", "e entregue ao mestre.", "Quem souber tem +3", "contra você.")):
            s.txt(172, 265 + i * 4, t, "Ti", 7.2, SUAVE, "c")


def dados(p):
    """Preenche a ficha de um personagem pronto a partir de personagens.json + regras.py."""
    n, of = 3, OFICIOS[p["oficio"]]
    sg = lambda v: f"{v:+d}".replace("-", "−") if v else "0"
    sgp = lambda v: f"{v:+d}"
    a, dom = p["atr"], dominio(n)
    li, an, ca = linhagem(p), ANTECEDENTES[p["antecedente"]], do_caminho(p, n)
    d = dict(nome=p["nome"], povo=nome_povo(p), linhagem=li[0], antecedente=an[0], caminho=p["caminho"], nivel=n, oficio=of["nome"], conceito=of["lema"],
             corte=f"Corte d{'o' if p['corte'] == 'Espinho' else 'a' if p['corte'] == 'Maré' else 'e'} {p['corte']}" if p["elenco"] == "cortes" else p["corte"],
             notas="\n".join(f"{a}: {b}" for a, b in [*tracos(p), (li[0], li[2]), (an[2], an[3])] + [(h[1], h[2]) for h in of["hab"] if h[0] <= n] + [(h[1], h[2]) for h in ca]),
             implantes="\n".join(f"{x[1]}: {x[2]} Defeito: {x[3]}" for x in IMPLANTES if x[1] in p.get("implantes", [])),
             defesa=10 + a["Passo"] + p["def"], dominio=sgp(dom), iniciativa=sgp(a["Passo"]) if a["Passo"] else "0", desl=9, vida=vida(of, a["Corpo"], n), vidamax=vida(of, a["Corpo"], n),
             tinta=tinta(of, n), tintamax=tinta(of, n), resist=" e ".join(of["resist"]), cd=10 + a[of["atr"]] + dom, quer=p["querer"], deve=p["divida"], brechap=p["brecha"],
             equip=" · ".join(p["equip"]), gotas=50)
    d["hab"] = ("Povo: " + ", ".join(t[0] for t in tracos(p)) + ".\nLinhagem e antecedente: " + li[0] + ", " + an[2] + ".\nOfício: " + ", ".join(h[1] for h in [*of["hab"], *ca] if h[0] <= n) + ".\nOs textos estão nas anotações, no verso.")
    for k, v in a.items():
        d["a_" + k] = sgp(v) if v else "0"
        for q in PERICIAS[k]:
            v2 = pericia(p, q[0]); d["p_" + q[0]] = sgp(v2) if v2 else "0"
    for l, k in (("T", "treino"), ("M", "mestre"), ("D", "defeito")):
        for q in p[k]:
            d[f"{l}_{q}"] = True
    for i in range(3):
        d[f"brecha{i}"] = True
    for i, (nome, dado, at) in enumerate(p["arma"]):
        d[f"arma{i}"], d[f"atq{i}"], d[f"dano{i}"] = f"{nome} ({at})", sgp(a[at] + dom), dado + (sgp(a[at]) if a[at] else "")
    por = {c[1]: c for c in CLAUSULAS}
    for i, nome in enumerate(p.get("clausulas", [])):
        c = por[nome]; d[f"cn{i}"], d[f"ct{i}"], d[f"ce{i}"], d[f"cb{i}"] = nome, c[0], c[3], c[4]
    return d


def main():
    c = canvas.Canvas(str(RPG / "fichas/Ficha_de_Personagem.pdf"), pagesize=A4)
    c.setTitle("Ficha de personagem · Pacto & Brecha"), c.setAuthor("White Team 1")
    f = Ficha(c, "", {}); f.frente(); c.showPage(); f.verso(); c.save()
    c = canvas.Canvas(str(RPG / "fichas/Personagens_Prontos.pdf"), pagesize=A4)
    c.setTitle("Personagens prontos · Pacto & Brecha"), c.setAuthor("White Team 1")
    for p in PRONTOS:
        f = Ficha(c, p["id"] + "_", dados(p))
        c.bookmarkPage(p["id"]), c.addOutlineEntry(p["nome"], p["id"])
        f.frente(); c.showPage(); f.verso(UNI / f"Arte/grandes/{p['id']}.png"); c.showPage()
    c.save()
    print("fichas ok")


if __name__ == "__main__":
    main()
