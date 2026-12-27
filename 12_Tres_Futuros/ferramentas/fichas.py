"""
Fichas preenchíveis dos três jogos. Uso: python3 fichas.py

  <jogo>/pdf/<Título>_Ficha.pdf     página 1 em branco, depois os seis personagens prontos

Usa a classe Ficha de 10_RPG_de_Mesa/ferramentas/gerar_fichas.py (coordenadas em mm a
partir do canto de cima, campos de formulário de verdade). A mesma folha serve pra
digitar ou pra imprimir.
"""
import io
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ.parent / "10_RPG_de_Mesa/ferramentas"))
import gerar_fichas as GF
from gerar_fichas import Ficha, HexColor, white, mm, A4, A, L, canvas, Image, ImageReader
from livros import COR, ATR
import contas

ARTES = {"Lâmina": ("Duelo", "Acrobacia", "Caça"), "Língua": ("Encanto", "Etiqueta", "Blefe"), "Olho": ("Leitura", "Segredos", "Furtividade"), "Raiz": ("Fôlego", "Lavoura", "Sangue-frio")}


class Folha(Ficha):
    def topo(s, titulo, lema):
        s.c.setFillColor(GF.NAVY), s.c.rect(0, A - 17 * mm, L, 17 * mm, fill=1, stroke=0)
        s.txt(12, 11, titulo, "Do", 20, white), s.txt(198, 11, lema, "Ti", 8.5, GF.AMBAR, "d")

    def linha(s, y, *campos):
        x = 12
        for n, w, r in campos:
            s.campo(n, x, y, w, 7, r, 9.5); x += w + 3

    def caixas(s, x, y, rot, pref, n, t=5, passo=6.4, larg=26):
        """Uma fila de quadradinhos com o nome na frente."""
        s.txt(x, y + t - .9, rot, "TiB", 9.5, HexColor("#18222D"))
        for i in range(n):
            s.caixa(f"{pref}{i}", x + larg + i * passo, y, t, f"{rot} {i + 1}")

    def retrato(s, x, y, w, h, png):
        s.c.setStrokeColor(GF.LINHA), s.c.rect(x * mm, s.y(y, h), w * mm, h * mm)
        if png:
            im = Image.open(png).convert("RGBA")
            b = io.BytesIO(); im.save(b, "PNG"); b.seek(0)
            e = min((w - 6) / im.width, (h - 6) / im.height)
            s.c.drawImage(ImageReader(b), (x + (w - im.width * e) / 2) * mm, s.y(y + (h - im.height * e) / 2, im.height * e), im.width * e * mm, im.height * e * mm, mask="auto")

    def pe(s, *linhas):
        for i, t in enumerate(linhas):
            s.txt(12, (281 if len(linhas) < 3 else 281.6) + i * 3.9, t, "Ti", 7.6)

    def bloco(s, n, x, y, w, h, tit, tam=8.5):
        s.titulo(x, y, w, tit)
        s.campo(n, x, y + 7, w, h, "", tam if not s.d.get(n) else min(tam, s.cabe(n, w, h)), True, dica=tit)


def roxo(s, png):
    s.topo("Roxo como o Vinho", "Quem brindou, prometeu.")
    s.linha(21, ("nome", 70, "Nome e título"), ("jogador", 34, "Jogador"), ("povo", 36, "Povo"), ("oficio", 37, "Ofício"))
    s.titulo(12, 36, 122, "Atributos e Artes")
    s.txt(134, 40.6, "Role um dado de seis por ponto. 5 e 6 são cachos. 1 é borra.", "Ti", 7, GF.SUAVE, "d")
    y = 44
    for a, artes in ARTES.items():
        s.c.setFillColor(GF.NAVY), s.c.rect(12 * mm, s.y(y, 16), 40 * mm, 16 * mm, fill=1, stroke=0)
        s.txt(16, y + 9.6, a, "Do", 13, white), s.campo("a_" + a, 37, y + 3, 12, 10, "", 15, centro=True, dica=a)
        for i, r in enumerate(artes):
            s.campo("r_" + r, 56 + i * 26.5, y + 1, 10, 8, "", 12, dica=r), s.txt(56 + i * 26.5, y + 13.2, r, "TiB", 8.4, HexColor("#18222D"))
        y += 18
    s.retrato(141, 36, 57, 80, png)
    s.titulo(12, 121, 186, "O que se perde")
    s.caixas(12, 129, "Corpo", "corpo", 6), s.caixas(12, 137, "Nome", "nomeq", 6), s.caixas(110, 129, "Embriaguez", "emb", 6), s.caixas(110, 137, "Rolhas", "rolha", 4)
    s.txt(110, 146.5, "Com 3 de Embriaguez, o 2 também é borra. Com 4 rolhas, evolua.", "Ti", 7)
    s.txt(12, 146.5, "São 5 de cada. O sexto é dos juramentados, e o taceiro risca um de Corpo.", "Ti", 7)
    s.bloco("tracos", 12, 151, 91, 34, "Traços e peso do povo"), s.bloco("dom", 107, 151, 91, 34, "Dom e talentos")
    s.titulo(12, 196, 186, "Segredos")
    for i in range(3):
        s.campo(f"seg{i}", 12 + i * 63, 203, 60, 22, "", 8.5 if not s.d.get(f"seg{i}") else min(8.5, s.cabe(f"seg{i}", 60, 22)), True, dica=f"Segredo {i + 1}")
    s.txt(12, 228.8, "Insinuar: 3 dados a mais. Contar: 3 Manchas, e o papel acaba.", "Ti", 7)
    s.bloco("equip", 12, 233, 91, 10.5, "O que você leva"), s.bloco("poder", 12, 252, 91, 17, "Brindes")
    s.titulo(107, 233, 91, "Casas, de −3 a +3")
    for i, r in enumerate(("Jardim", "Serra", "Vinagre", "Urrana", "Rótulo", "Testam.", "Colmeia", "Cristal")):
        s.campo(f"casa{i}", 107 + i % 4 * 23, 240 + i // 4 * 15, 20, 8, r, 11, centro=True, dica=f"Relação com {r}")
    s.pe("Atacar: cachos iguais à Guarda fazem 1, e cada extra soma 1.  Defender: cada cacho tira 1 do Dano.  Uma taça: +1 dado e +1 Embriaguez, até 2 por rolagem.", "Duelo: Avançar vence Fintar, que vence Esperar, que vence Avançar. Quem vence tem 2 dados a mais.  O imperador é uma criança. Suco pra ele.")


def cemiterio(s, png):
    s.topo("Cemitério das Fadas", "Fale baixo.")
    s.linha(21, ("nome", 70, "Nome"), ("jogador", 34, "Jogador"), ("povo", 36, "Povo"), ("oficio", 37, "Ofício"))
    s.titulo(12, 36, 122, "Dados")
    for i, a in enumerate(ATR["cemiterio_das_fadas"]):
        s.c.setFillColor(GF.NAVY), s.c.rect((12 + i * 31) * mm, s.y(43, 24), 28 * mm, 24 * mm, fill=1, stroke=0)
        s.txt(26 + i * 31, 48.5, a, "Do", 12, white, "c"), s.campo("d_" + a, 17 + i * 31, 51, 18, 13, "", 17, centro=True, dica=a)
    s.txt(12, 71.5, "d10, d8, d6 e d6. Role o Dado mais um Meio e fique com o maior.", "Ti", 7.4)
    s.titulo(12, 76, 122, "Meios")
    for i in range(6):
        x, y = 12 + i % 2 * 62, 83 + i // 2 * 9.5
        s.campo(f"m{i}", x, y, 44, 7.6, "", 9.5, dica="Meio"), s.campo(f"md{i}", x + 46, y, 13, 7.6, "", 11, centro=True, dica="Dado do Meio")
    s.retrato(141, 36, 57, 76, png)
    s.titulo(12, 117, 186, "O que resta")
    s.caixas(12, 125, "Carne", "carne", 6), s.caixas(12, 133, "Lembranças", "lemb", 5)
    s.txt(12, 143, "Com 2 de Carne ou menos, tudo o que você rola cai um passo.", "Ti", 7)
    s.txt(107, 128.8, "Contágio", "TiB", 9.5, HexColor("#18222D"))
    for i in range(6):
        s.caixa(f"cont{i}", 128 + i * 12, 125, 5, f"Contágio, até {12 * (i + 1)} horas"), s.txt(130.5 + i * 12, 133.8, f"{12 * (i + 1)} h", "Ti", 7, GF.SUAVE, "c")
    s.campo("promessa", 107, 136, 91, 7, "Quem prometeu fazer o que for preciso", 9)
    s.bloco("tracos", 12, 151, 91, 34, "Traços e peso do povo"), s.bloco("dom", 107, 151, 91, 34, "Dom e talentos")
    s.bloco("ficou", 12, 196, 91, 7.5, "O que ficou"), s.bloco("poder", 12, 212, 91, 7.5, "Ritos"), s.titulo(107, 196, 91, "Seis coisas, e só seis")
    for i in range(6):
        s.campo(f"c{i}", 107 + i % 2 * 47, 203 + i // 2 * 7.2, 44, 6.2, "", 8, dica=f"Coisa {i + 1}")
    s.titulo(12, 228, 186, "O abrigo (uma folha pro grupo)")
    for i, a in enumerate(("Muro", "Despensa", "Ânimo", "Silêncio")):
        s.campo("ab_" + a, 12 + i * 23, 235, 20, 10, a, 14, centro=True)
    s.txt(107, 239, "Ruído", "TiB", 9.5, HexColor("#18222D"))
    for i in range(10):
        s.caixa(f"ruido{i}", 119 + i * 7.9, 235.4, 5, f"Ruído {i + 1}"), s.txt(121.5 + i * 7.9, 244.2, str(i + 1), "TiB" if i + 1 in (4, 7, 10) else "Ti", 7, GF.NAVY if i + 1 in (4, 7, 10) else GF.SUAVE, "c")
    s.campo("segundo", 12, 254, 186, 7, "Seu segundo personagem: nome, povo e ofício. Não é pessimismo", 9), s.campo("abrigo", 12, 267, 186, 7, "Quem mora com vocês", 9)
    s.pe("7 ou mais: dá certo. 4 a 6: dá, com custo. 3 ou menos: piora.  Meio no 1: o objeto desce um passo.  Dado no 1: o Ruído sobe 1.", "Ruído 4: 1d4. Ruído 7: mais 2d4. Ruído 10: o Sineiro.  Agarrado: só se solta com Força. Se a rodada acabar e você continuar preso, garra no peito: 72 horas.", "Chá de Nome: doze horas acordado, e Peito.")


def inferno(s, png):
    s.topo("Inferno Abissal", "Diga o seu nome.")
    s.txt(12, 23, "O seu nome, em seis letras", "TiB", 9.5, HexColor("#18222D"))
    for i in range(6):
        s.campo(f"l{i}", 12 + i * 20.6, 25, 18, 18, "", 30, centro=True, dica=f"Letra {i + 1}"), s.caixa(f"risc{i}", 19 + i * 20.6, 44.5, 4, f"Letra {i + 1} perdida")
    s.txt(12, 53, "Marque a letra perdida.  Restam 2 ou 3: −1 em Voz.  Resta 1: +2 em Asa pra se esconder.  Nenhuma: a folha vai pro mestre.", "Ti", 6.6)
    s.linha(56, ("jogador", 36, "Jogador"), ("povo", 40, "Povo"), ("oficio", 40, "Ofício"))
    s.retrato(141, 22, 57, 70, png)
    s.titulo(12, 71, 122, "Atributos")
    for i, a in enumerate(ATR["inferno_abissal"]):
        s.c.setFillColor(GF.NAVY), s.c.rect((12 + i * 31) * mm, s.y(78, 24), 28 * mm, 24 * mm, fill=1, stroke=0)
        s.txt(26 + i * 31, 83.5, a, "Do", 12, white, "c"), s.campo("a_" + a, 17 + i * 31, 86, 18, 13, "", 17, centro=True, dica=a)
    s.txt(12, 106.5, "2d10 (Brasa e Cinza) + Atributo, e +2 se for coisa do seu ofício. Alvos: 11, 14, 17 e 20.", "Ti", 7.4)
    s.campo("vida", 141, 96, 17, 10, "Vida agora", 14, centro=True), s.campo("vidamax", 161, 96, 17, 10, "Vida máxima", 14, centro=True), s.campo("grau", 181, 96, 17, 10, "Grau", 14, centro=True)
    s.titulo(12, 113, 186, "Fogo")
    for i in range(5):
        s.caixa(f"fogo{i}", 12 + i * 10, 121, 7.5, f"Fogo {i + 1}")
    for i, t in enumerate(("1: +3 numa rolagem, ou +1d10 num golpe.  2: aja de novo.  3: o impossível, uma vez por cena.", "Brasa maior: ganhe 1.  Cinza maior: perca 1 ou recupere 2 de Vida.  Terminar o turno com 5: 1d10 de dano, e fique com 3.")):
        s.txt(64, 124 + i * 4.4, t, "Ti", 7.2)
    s.titulo(12, 134, 186, "Armas e proteção")
    for i in range(3):
        s.campo(f"arma{i}", 12 + i * 63, 141, 40, 7, "Arma" if i < 2 else "Proteção", 9, dica="Arma ou proteção"), s.campo(f"dano{i}", 54 + i * 63, 141, 18, 7, "Dano" if i < 2 else "Leva a menos", 9, centro=True)
    s.bloco("tracos", 12, 156, 91, 34, "Traços e peso do povo"), s.bloco("dom", 107, 156, 91, 34, "Dom e talentos")
    s.bloco("porquem", 12, 201, 91, 22, "Por quem"), s.bloco("poder", 107, 201, 91, 11, "Tições"), s.campo("marcas", 107, 222, 91, 6, "Marcas de cada queda", 8.5)
    s.titulo(12, 234, 186, "A resistência (uma folha pro grupo)")
    s.txt(12, 245.5, "Alarme", "TiB", 9.5, HexColor("#18222D"))
    for i in range(10):
        s.caixa(f"alarme{i}", 26 + i * 7.6, 241.6, 5, f"Alarme {i + 1}"), s.txt(28.5 + i * 7.6, 250.4, str(i + 1), "TiB" if i + 1 in (3, 6, 9, 10) else "Ti", 7, GF.NAVY if i + 1 in (3, 6, 9, 10) else GF.SUAVE, "c")
    s.campo("esconderijo", 107, 241, 91, 7, "O esconderijo, e quem cozinha", 9)
    for i, r in enumerate(("Cinzas", "Chifres", "Asas", "Raízes", "Vidro", "Nomes", "Trono Rubro")):
        s.campo(f"cor{i}", 12 + i * 26.8, 256, 24.4, 8, "Correntes: " + r if i == 0 else r, 11, centro=True, dica=f"Correntes de {r}")
    s.pe("Atacar e defender: alcance o Alvo do inimigo. Defesa com Asa ou Cinza.  Dados iguais: um Eco responde. Se você falhou, o Alarme sobe 1.", "Vida 0: risque uma letra e levante com metade da Vida. Ou diga a Última Palavra: uma ação sem rolar, e as suas letras ficam com os aliados.")


def dados(j, D, p):
    e = next(x for x in D["especies"] if x["nome"] == p["especie"])
    o = next(x for x in D["oficios"] if x["nome"] == p["oficio"])
    tal = next(t for t in o["talentos"] if t[0] == p["talento"])
    pod = {x["nome"]: x for x in D["poderes"]}
    d = dict(poder="\n".join(f"{n} ({pod[n]['custo']}): {pod[n]['texto']}" for n in p["poderes"]), nome=p["nome"], povo=p["especie"], oficio=p["oficio"], tracos="\n".join([f"{a}: {b}" for a, b in e["tracos"]] + ["Peso: " + e["peso"]]), dom=f"{o['dom'][0]}: {o['dom'][1]}\n{tal[0]}: {tal[1]}")
    if j.startswith("roxo"):
        d.update({"a_" + a: v for a, v in zip(ATR[j], p["atr"])}, seg0="Meu: " + p["segredo"], equip=o["leva"][0].upper() + o["leva"][1:] + ".")
        d.update({"r_" + x.rsplit(" ", 1)[0]: x.rsplit(" ", 1)[1] for x in p["artes"].split(", ")})
    elif j.startswith("cemiterio"):
        d.update({"d_" + a: v for a, v in zip(ATR[j], p["dados"])}, ficou=p["segredo"])
        for i, m in enumerate(p["meios"].split(", ")):
            d[f"m{i}"], d[f"md{i}"] = m.rsplit(" ", 1)
        for i, x in enumerate(o["leva"].split(", ")):
            d[f"c{i}"] = x[0].upper() + x[1:]
    else:
        v = 20 + 4 * p["atr"][3] + 4 + contas.VIDA.get(p["especie"], 0)
        d.update({"a_" + a: x for a, x in zip(ATR[j], p["atr"])}, vida=v, vidamax=v, grau=1, porquem=p["segredo"], marcas="")
        d.update({f"l{i}": x for i, x in enumerate([c for c in p["nome"].upper() if c.isalpha()][:6])})
    return d


def main():
    for j, f in (("roxo_como_o_vinho", roxo), ("cemiterio_das_fadas", cemiterio), ("inferno_abissal", inferno)):
        D = contas.ler(j)
        GF.NAVY, GF.AMBAR, GF.PAINEL = HexColor(COR[j][0]), HexColor(COR[j][2]), HexColor(COR[j][3])
        c = canvas.Canvas(str(RAIZ / j / f"pdf/{D['titulo'].replace(' ', '_')}_Ficha.pdf"), pagesize=A4, invariant=1)
        c.setTitle(f"Ficha · {D['titulo']}"), c.setAuthor("White Team 1")
        for i, p in enumerate([None] + D["prontos"]):
            esp = p and next(e["id"] for e in D["especies"] if e["nome"] == p["especie"])
            c.bookmarkPage(f"p{i}"), c.addOutlineEntry(p["nome"] if p else "Em branco", f"p{i}")
            f(Folha(c, f"p{i}_" if p else "", dados(j, D, p) if p else {}), RAIZ / j / f"arte/{esp}.png" if p else None)
            c.showPage()
        c.save()
        print("ficha de", D["titulo"])


if __name__ == "__main__":
    main()
