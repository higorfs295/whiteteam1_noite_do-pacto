"""
Folhas de imprimir que ficam em cima da mesa. Uso: python3 gerar_apoio.py

  mesa/Escudo_do_Mestre.pdf   cinco painéis A4 deitados
  mesa/Folhas_de_Apoio.pdf    pacto da mesa, relógios, conflito, coadjuvantes, diário, dívidas, viagem e companhia
  mesa/Cartas.pdf             cláusulas, relíquias, implantes e itens, nove por folha
  mesa/Marcadores.pdf         figuras de dobrar em pé, com a arte do universo
  mesa/Segredos_do_Mestre.pdf  cartas do Herbário e marcadores dos três eventos secretos
  mapas/Mapas.pdf             mundo, Fundura, Cortes, Nova Aurora e, na última, a versão do mestre
"""
import html
import json
import subprocess
from gerar_livros import arquivo_de
from PIL import Image
from regras import GRIMORIO, SECRETOS, HIBRIDOS, IMPLANTES, TERRAS, RPG, UNI, CLAUSULAS, EQUIP, MONSTROS, POVOS, PRONTOS, PERICIAS, ficha_monstro, ler

T = ler(RPG / "dados/tabelas.json")
CSS = (RPG / "ferramentas/estilo.css").read_text().replace("FONTES", (RPG.parent / "08_Identidade_e_Creditos/Fontes").as_uri())
ART = UNI / "Arte/grandes"
e = html.escape


def tab(cab, linhas, extra=""):
    return f"<table {extra}><thead><tr>" + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas) + "</tbody></table>"


def pagina(css, corpo):
    return f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>{CSS}{css}</style>{corpo}</html>'


# ----------------------------------------------------------------- escudo
def escudo():
    css = """.p{height:189mm;break-after:page;display:grid;grid-template-columns:repeat(3,1fr);gap:0 7mm;align-content:start;overflow:hidden}.p:last-child{break-after:auto}
    .p h1{grid-column:1/-1;font-size:20pt;margin:0 0 2mm;border-bottom:1.5pt solid var(--navy);padding-bottom:1mm}h2{border:0;padding:0;font-size:16pt;margin:8pt 0 3pt}table{font-size:11pt;margin:2pt 0 6pt}th{font-size:11pt}td,th{padding:3pt 5pt}p,li{margin:0 0 5pt;font-size:12pt;line-height:1.32}"""
    nd = [(n, 6 + 8 * n, ficha_monstro(n, "conjurador")["defesa"], f"+{ficha_monstro(n, 'bruto')['ataque']}", ficha_monstro(n, "agil")["dano"], ficha_monstro(n, "agil")["cd"]) for n in range(1, 13)]
    a = f"""<section class="p"><h1>Decidir</h1><div><h2>Dificuldades</h2>{tab(["CD", "É", "Pense em"], [(10, "Tranquila", "armário de escritório"), (13, "Média", "crachá de ontem"), (16, "Difícil", "bomba ligada"), (19, "Muito difícil", "reabrir contrato"), (22, "Absurda", "enganar o livro de prata")])}
    <h2>Jogada Boa e Ruim</h2><p>Plano que usa a cena: <b>+3</b>. Plano que piora: <b>−3</b>. Uma de cada por rolagem.</p><h2>20 e 1 no dado</h2><p>20: sucesso com algo a mais; em ataque, dobra os dados. 1: falha, e você ganha 1 Brecha.</p></div>
    <div><h2>Brechas</h2><p><b>Jogador gasta 1 pra:</b> rolar de novo, criar um detalhe, cortar pela metade o dano sofrido.</p><p><b>Jogador ganha 1 quando:</b> o defeito atrapalha de verdade, cumpre promessa cara, você usa uma Brecha contra ele.</p><p><b>Você gasta 1 pra:</b> inimigo rolar de novo, reforço, brecha de contrato.</p>
    <h2>Dívidas</h2>{tab(["Tamanho", "O credor pode pedir"], [("Leve", "Favor de uma cena"), ("Séria", "Serviço arriscado"), ("De vida", "Quase tudo, uma vez")])}<p>Recusou a cobrança: −3 em tudo até reparar.</p></div>
    <div><h2>Não sei o que fazer</h2><ul><li>CD desconhecida: 13. Pra dar medo, 16.</li><li>Falharam no teste que destrava a história: conseguem, com custo.</li><li>Regra discutida há dois minutos: decida, anote, confira depois.</li><li>Alguém calado: dê a próxima cena a essa pessoa.</li><li>Fada precisa mentir: ela cala, desvia ou responde outra coisa.</li></ul><h2>Ferro!</h2><p>Qualquer pessoa diz, a cena para, ninguém explica. Mude, corte ou avance.</p></div></section>"""
    con = [("Abalado", "−3 em ataques e Vontade", "aliado gasta ação"), ("Caído", "+3 pra quem bate de perto", "metade do movimento"), ("Envenenado", "−3 em Corpo e Passo", "descanso"), ("Exausto", "sem reação, metade do passo", "descanso longo"), ("Marcado", "não se esconde", "fim da cena"), ("Ofuscado", "−3 em ataques, vê 3 m", "uma rodada"), ("Preso", "parado, −3 em Passo", "teste indicado"), ("Indeferido", "−3 na próxima ação", "depois dela")]
    b = f"""<section class="p"><h1>Conflito</h1><div><h2>No turno</h2><p>1 movimento (9 m), 1 ação, 1 bônus se tiver. Fora dele, 1 reação.</p><p><b>Iniciativa:</b> 1d20 + Passo. Monstro: 1d20 + metade do Ataque.</p><p><b>Ataque:</b> 1d20 + atributo + Domínio contra a Defesa.</p><p><b>Resistir:</b> 1d20 + atributo (+ Domínio nas duas do ofício). Monstro soma o Ataque.</p><p><b>Ferro</b> em feérico: +1d6.</p>
    <h2>Por um fio</h2><p>0 de Vida: 1d20 seco por turno. 10+ sino a favor, 9− sino contra. 20 levanta com 1 de Vida; 1 vale dois contra. No terceiro contra, ofereça um acordo.</p><h2>Descanso</h2><p>Curto: metade da Vida perdida e da Tinta. Longo: tudo.</p></div>
    <div><h2>Condições</h2>{tab(["", "Efeito", "Passa com"], con)}<p>O −3 não acumula.</p></div>
    <div><h2>Encontro pra quatro pessoas</h2>{tab(["Tipo", "Soma de ND"], [("Leve", "nível × 2"), ("Justo", "nível × 3"), ("Duro", "nível × 4"), ("Cruel", "nível × 5")])}<p>Três pessoas: ¾. Cinco: 1¼. No nível 3, duro já é cruel. Monstro sozinho: até nível + 2, fora chefe.</p><h2>Todo monstro tem frase</h2><p>Mostre uma pista da fraqueza por rodada. Metade da Vida: mude a cena. Cumprir a promessa que ele representa sempre funciona.</p></div></section>"""
    c = f"""<section class="p"><h1>Monstros na hora</h1><div>{tab(["ND", "Vida", "Def", "Atq", "Dano", "CD"], nd)}</div><div><h2>Papel</h2>{tab(["", "Muda"], [("Bruto", "Vida ×1,25, Def −1, dano +1 degrau"), ("Ágil", "Vida ×0,8, Def +2, Atq +1, anda 15 m"), ("Atirador", "Vida ×0,8, Atq +1, 18 m"), ("Conjurador", "Vida ×0,75, Atq +1"), ("Enxame", "Vida ×0,8, Def +1, meia vida meio dano"), ("Guardião", "Vida ×1,1, Def +2, dano −1 degrau, 6 m"), ("Chefe", "Vida ×2,7, Def +1, Atq +1, age duas vezes")])}<h2>Receita</h2><p>Frase quebrada → corpo → ND e papel → uma habilidade que muda o plano → uma fraqueza ligada à frase.</p></div>
    <div><h2>Nomes</h2>{tab(["Feérico", "Humano", "Nomeado", "Mareano"], [l[:4] for l in T["nomes"]])}</div></section>"""
    d = f"""<section class="p"><h1>Quando faltar ideia</h1><div><h2>Na rua (1d20)</h2>{tab(["", ""], [(i + 1, x) for i, x in enumerate(T["rua"])])}</div><div><h2>Chamado (1d12)</h2>{tab(["", ""], [(i + 1, x) for i, x in enumerate(T["ganchos"])])}</div><div><h2>Complicação (1d10)</h2>{tab(["", ""], [(i + 1, x) for i, x in enumerate(T["complicacoes"])])}<h2>Letra miúda (1d8)</h2>{tab(["", ""], [(i + 1, x) for i, x in enumerate(T["clausulas"])])}</div></section>"""
    d += f"""<section class="p larga"><h1>Fora das Cortes</h1><div style="grid-column:span 2"><h2>A lei de cada terra</h2>{tab(["Terra", "Lei"], [(x["nome"], f"<b>{x['lei']}.</b> {x['falha']}") for x in TERRAS.values()])}</div>
    <div><h2>Viagem, por etapa</h2><p>Guia (terreno), Vigia, Provisão (Fôlego ou Ofício) e Moral (Voz) contra CD 13, ou 16. Depois, 1d6 na tabela da terra.</p><h2>Perseguição</h2><p>Casas de 0 a 6, fuga começa na 3. Venceu, anda 1; por 5 ou mais, 2. Sem repetir perícia.</p><h2>Disputa</h2><p>Firmeza 3 + Vontade. Perdeu, −1; tocou no que a pessoa quer, −2. Em 0 cede, menos no que disse que não abria mão.</p><h2>Grupo</h2><p>Todos rolam. Metade passou, o grupo passou.</p><h2>Implantes</h2><p>Aguenta 1 + Corpo (mín. 1). Passou disso, Exausto.</p></div></section>"""
    return pagina(css + ".larga td{font-size:10pt!important;padding:2.4pt 5pt!important;line-height:1.22!important}.larga p{font-size:10.5pt;margin:0 0 3pt}td:first-child{white-space:nowrap}thead:has(th:empty+th:empty){display:none}.p:nth-child(4) td{font-size:9pt;padding:1.6pt 4pt;line-height:1.18}.p:nth-child(4) h2{font-size:14pt;margin:4pt 0 1pt}.p:nth-child(3) td{font-size:10pt}.p:nth-child(2) td{font-size:10pt;white-space:normal}", a + b + c + d)


# ------------------------------------------------------------------ folhas
def folhas():
    css = """.f{height:266mm;break-after:page;display:flex;flex-direction:column;overflow:hidden}.f:last-child{break-after:auto}.f h1{font-size:24pt;margin:0 0 2mm}h2{border:0;padding:0;font-size:13pt;margin:9pt 0 3pt}
    .l{border-bottom:.6pt solid #9AA5AF;height:7.6mm}.enche{flex:1;background:repeating-linear-gradient(#0000 0 7.5mm,#9AA5AF 7.5mm 7.8mm)}.g{display:grid;gap:5mm}.c2{grid-template-columns:1fr 1fr}.c3{grid-template-columns:repeat(3,1fr)}
    .q{border:.8pt solid var(--navy);padding:3mm;font-size:9pt;color:var(--suave)}.q b{font:700 11pt Dosis;color:var(--navy);display:block}.v td{height:9mm}.v th{white-space:nowrap}label{display:block;margin:0 0 3.4mm;font-size:10pt}label:before{content:"";display:inline-block;width:3.6mm;height:3.6mm;border:.8pt solid var(--navy);margin-right:2.5mm;vertical-align:-.6mm}
    .s{display:flex;gap:4mm;flex-wrap:wrap}.s svg{width:13mm;height:13mm;fill:none;stroke:var(--navy);stroke-width:.5}"""
    sino = '<svg viewBox="0 0 12 12"><path d="M5 .5h2v1h1v1h1v5h1v1h1v1H1v-1h1v-1h1v-5h1v-1h1zM5 10.5h2v1H5z"/></svg>'
    pacto = """<section class="f"><h1>Pacto da Mesa</h1><p>Leiam em voz alta, uma pessoa por parágrafo, antes da primeira sessão. Todo mundo assina. É a única folha obrigatória do jogo.</p>
    <p><b>1.</b> O que não foi combinado aqui se pergunta antes. <b>2.</b> Personagem pode trair personagem; jogador não trai jogador. <b>3.</b> Qualquer pessoa, a qualquer hora, diz <b>"Ferro!"</b> e a cena para. Ninguém pergunta por quê. <b>4.</b> O mestre decide na hora e a mesa confere depois. <b>5.</b> Quem não puder vir avisa, e o personagem fica em segurança.</p>
    <div class="g c2"><div><h2>Quando e por quanto tempo</h2><div class="l"></div><div class="l"></div><h2>O tom que a gente quer</h2><label>Mais engraçado</label><label>Mais tenso</label><label>Mais investigação</label><label>Mais pancadaria</label><label>Mais drama entre personagens</label></div>
    <div><h2>Fica fora do jogo</h2><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div><h2>Acontece, mas sem mostrar</h2><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div></div></div>
    <h2>Perguntas que cada um responde</h2>""" + tab(["Personagem", "Por que confia no grupo", "Deve a quem", "Promessa quebrada que viu de perto"], [("", "", "", "")] * 5, 'class="v"') + """<h2>Assinaturas</h2><div class="g c3"><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div></div></section>"""
    conflito = '<section class="f"><h1>Conflito e relógios</h1>' + tab(["Inic.", "Quem", "Defesa", "Vida", "Condições e notas"], [("", "", "", "", "")] * 14, 'class="v"') + f'<div class="g c2"><div><h2>Badaladas</h2><div class="s">{sino * 6}</div><p style="margin-top:3mm">O que acontece na sexta:</p><div class="l"></div></div><div><h2>Noite longa</h2><div class="s">{sino * 12}</div></div></div><h2>Notas</h2><div class="enche"></div></section>'
    npc = '<section class="f"><h1>Quem vocês encontraram</h1><div class="g c2" style="flex:1;grid-auto-rows:1fr">' + ('<div class="q"><b>Nome</b><div class="l"></div>Povo, ofício e onde se acha<div class="l"></div>Um jeito de falar ou de mexer<div class="l"></div>Quer<div class="l"></div>Deve a quem, ou quem lhe deve<div class="l"></div>Não conta porque<div class="l"></div></div>' * 6) + "</div></section>"
    diario = '<section class="f"><h1>Livro de registros</h1><p>Uma pessoa por sessão escreve. O que está aqui vale como prova dentro do jogo.</p><div class="g c3"><div>Sessão<div class="l"></div></div><div>Data<div class="l"></div></div><div>Quem escreveu<div class="l"></div></div></div><h2>O que aconteceu, com a hora do jogo quando der</h2><div class="enche" style="flex:2.4"></div><div class="g c2"><div><h2>Descobrimos</h2><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div></div><div><h2>Ainda não sabemos</h2><div class="l"></div><div class="l"></div><div class="l"></div><div class="l"></div></div></div><h2>Prometemos</h2><div class="l"></div><div class="l"></div><div class="l"></div></section>'
    dividas = '<section class="f"><h1>Contratos e dívidas do grupo</h1>' + tab(["Quem deve", "A quem", "Tamanho", "Por quê", "Paga?"], [("", "", "", "", "")] * 13, 'class="v"') + '<h2>Um contrato inteiro</h2><p>Faltou uma das três partes, há uma brecha.</p><div class="g c3">' + "".join(f'<div class="q" style="height:46mm"><b>{x}</b></div>' for x in ("O que cada um faz", "Até quando", "E se não fizer")) + '</div><h2>Testemunhas</h2><div class="g c3"><div class="l"></div><div class="l"></div><div class="l"></div></div><h2>Notas</h2><div class="enche"></div></section>'
    sessao = '<section class="f"><h1>Preparar a sessão</h1><h2>A promessa quebrada no centro de tudo</h2><div class="l"></div><div class="l"></div><h2>Abertura, já em movimento</h2><div class="l"></div><div class="l"></div><div class="l"></div><h2>Três lugares, com alguém que quer algo em cada um</h2><div class="g c3">' + '<div class="q" style="height:62mm"><b>Lugar</b><div class="l"></div>Quem está<div class="l"></div>O que quer<div class="l"></div>O que sabe<div class="l"></div></div>' * 3 + '</div><h2>O que chega sozinho se ninguém fizer nada</h2><div class="l"></div><div class="l"></div><div class="g c2"><div><h2>Segredo que vão poder achar hoje</h2><div class="l"></div><div class="l"></div></div><div><h2>Monstros: nome, ND, Vida, Defesa</h2><div class="l"></div><div class="l"></div></div></div><h2>Depois da sessão: o que mudou no mundo</h2><div class="enche"></div></section>'
    viagem = '<section class="f"><h1>Diário de viagem</h1><div class="g c3"><div>De<div class="l"></div></div><div>Para<div class="l"></div></div><div>Por que agora<div class="l"></div></div></div><h2>Quem faz o quê</h2>' + tab(["Papel", "Perícia", "Quem", "Se falhar"], [("Guia", "Conhecer o terreno", "", "Uma etapa a mais"), ("Vigia", "Vigilância", "", "O evento começa mal"), ("Provisão", "Fôlego ou Ofício", "", "Sem descanso curto antes da próxima cena"), ("Moral", "Comunicação ou Leitura de sala", "", "Discussão. Sobre o quê?")], 'class="v"') + "<h2>Etapas</h2>" + tab(["", "Onde passamos", "O que aconteceu", "O que perdemos ou ganhamos"], [(i, "", "", "") for i in range(1, 11)], 'class="v"') + '<h2>Conversas que tivemos na estrada</h2><div class="enche"></div></section>'
    companhia = '<section class="f"><h1>A companhia</h1><div class="g c2"><div>Nome<div class="l"></div></div><div>O que somos: agência, matilha, tripulação, família de mentira<div class="l"></div></div></div><h2>O que prometemos uns aos outros</h2><div class="l"></div><div class="l"></div><h2>A casa</h2><div class="g c2"><div>Onde e o que é<div class="l"></div>Quem mora com a gente<div class="l"></div><p style="margin-top:3mm">Melhorias: 100 g vezes o número na lista e uma semana.</p>' + "".join(f"<label>{x}</label>" for x in ("Enfermaria", "Oficina", "Arquivo", "Cozinha", "Porta escondida", "Transporte", "Quarto de hóspede", "Quintal")) + '</div><div class="q" style="min-height:86mm"><b>Planta</b></div></div><h2>Reputação</h2>' + tab(["Facção", *[f"{n:+d}".replace("-", "−") if n else "0" for n in range(-3, 4)], "Por quê"], [("", *[""] * 7, "")] * 7, 'class="v"') + '<h2>Caixa e coisas em comum</h2><div class="enche"></div></section>'
    return pagina(css, pacto + sessao + conflito + npc + diario + dividas + viagem + companhia)


# ------------------------------------------------------------------ cartas
CSS_CARTA = """.folha{display:grid;grid-template-columns:repeat(3,62mm);grid-auto-rows:87mm;break-after:page;justify-content:center;align-content:start}.folha:last-child{break-after:auto}
    .c{border:.5pt dashed #9AA5AF;padding:4mm;display:flex;flex-direction:column;font-size:10pt;line-height:1.35;overflow:hidden}.c h3{margin:0;font-size:14.5pt}.c .t{font-size:8pt;color:var(--ambar2);font-weight:600;margin:0 0 2mm}.c i{display:block;margin:0 0 2.5mm}.c .b{margin-top:auto;border-top:.6pt solid var(--navy);padding-top:2mm;font-size:9.2pt}.c img{float:right;height:13mm;margin:0 0 1mm 2mm}"""


def em_folhas(cs):
    return "".join('<div class="folha">' + "".join(cs[i:i + 9]) + "</div>" for i in range(0, len(cs), 9))


def carta_clausula(k, n, en, ef, b, de="Cláusula"):
    return f'<div class="c"><h3>{e(n)}</h3><p class="t">{de} · {k}º círculo · {k} de Tinta</p><i>“{e(en)}”</i><p>{e(ef.replace("*", ""))}</p><p class="b"><b>Brecha.</b> {e(b)}</p></div>'


def cartas():
    cs = [carta_clausula(*c) for c in CLAUSULAS]
    cs += [f'<div class="c"><h3>{e(a)}</h3><p class="t">Relíquia</p><i>{e(b)}</i><p>{e(c)}</p><p class="b">Só existe uma.</p></div>' for a, b, c in T["reliquias"]]
    cs += [f'<div class="c"><h3>{e(n)}</h3><p class="t">Implante · {g}º grau · {v} g</p><p>{e(x)}</p><p class="b"><b>Defeito.</b> {e(d)}</p></div>' for g, n, x, d, v in IMPLANTES]
    grau = {1: "Marcado", 2: "Raro", 3: "Único"}
    cs += [f'<div class="c esp"><h3><img src="{(UNI / "Arte/achados" / arquivo_de(i["nome"])).as_uri()}" alt="">{e(i["nome"])}</h3><p class="t">{e(i["tipo"])} · {grau[i["grau"]]} · {i["g"]} g</p><p>{e(i["faz"])}</p><p class="b"><b>Defeito.</b> {e(i["defeito"])}</p></div>' for i in EQUIP["especiais"]]
    cs += [f'<div class="c"><h3>{e(n)}</h3><p class="t">Ferramenta · {e(p)} · {g} g</p><p>{e(x)}</p></div>' for n, p, x, g in EQUIP["ferramentas"]]
    cs += [f'<div class="c"><h3>{e(a)}</h3><p class="t">Item · {g} g</p><p>{e(b)}</p><p class="b">Usos:</p></div>' for a, b, g in EQUIP["itens"]]
    return pagina(CSS_CARTA, em_folhas(cs))


# -------------------------------------------------------------- marcadores
CSS_MARCA = """.folha{display:flex;flex-wrap:wrap;align-items:flex-start}.m{border:.5pt dashed #9AA5AF;text-align:center;break-inside:avoid;display:flex;flex-direction:column;overflow:hidden}.m div{flex:1;display:flex;align-items:flex-end;justify-content:center;min-height:0;padding:1mm}.m div:first-child{transform:rotate(180deg)}
    .m img{max-width:100%;max-height:100%;object-fit:contain}.m div+div{border-top:.4pt solid #cfd5da}.m span{font:700 6.6pt Dosis;color:var(--navy);line-height:1;height:5mm;display:grid;place-items:center;background:var(--painel);overflow:hidden}h2{border:0;margin:0 0 1mm;padding:0}p{margin:0 0 3mm}"""


def m(ident, nome, w, h, n=1):
    """Cada marcador é uma tira: figura de cabeça pra baixo, dobra, figura, base."""
    s = f'<div><img src="{(ART / (ident + ".png")).as_uri()}" alt=""></div>'
    return f'<div class="m" style="width:{w}mm;height:{2 * h + 5}mm">{s}{s}<span>{e(nome)}</span></div>' * n


def marcadores():
    curto = lambda n: n.split(",")[0].replace("Dona ", "").split(" ")[0]
    g = "".join(m(p["id"], {"bene": "Bené", "doc": "Doc", "vovoescora": "Vovó Escora", "miragaio": "Mira Gaio"}.get(p["id"], curto(p["nome"])), 25, 30) for p in PRONTOS) + "".join(m(k, p["singular"], 25, 30) for k, p in POVOS.items())
    g += "".join(m(k, n, 25, 30) for k, n in (("feral_onca", "Onça"), ("feral_urso", "Urso"), ("feral_queixada", "Queixada"), ("feral_hiena", "Hiena"), ("feral_morcego", "Morcego"), ("feral_sucuri", "Sucuri"), ("hobgoblin", "Hobgoblin"), ("bichopapao", "Bicho-papão"), ("gremlin", "Gremlin"))) + "".join(m(h[0], h[1], 25, 30) for h in HIBRIDOS["tipos"])
    comuns, medios, chefes = "", "", ""
    for x in MONSTROS:
        if x.get("chefe"):
            chefes += m(x["id"], x["nome"], 60, 62)
            continue
        comuns += m(x["id"], x["nome"], 30, 26, 3 if x["nd"] <= 2 else 2 if x["nd"] == 3 else 1)
        medios += "".join(m(v["id"], v["nome"], 36, 32) for v in x["var"])
    return pagina(CSS_MARCA, f'<h2>Personagens e povos</h2><p>Recorte no tracejado, dobre no meio e cole as costas. A faixa de baixo dobra pra trás e faz de pé.</p><div class="folha">{g}</div><h2 style="break-before:page">Monstros</h2><div class="folha">{comuns}</div><h2 style="break-before:page">Variantes e mutantes</h2><div class="folha">{medios}</div><h2 style="break-before:page">Chefes</h2><div class="folha">{chefes}</div>')


def segredos():
    """Só pro mestre: as cartas do Herbário, pra entregar a quem ganhar, e as criaturas que não estão nos outros marcadores."""
    TAM = {"quebranto_anfitriao": (36, 40), "quebranto_irado": (72, 66), "cromo_fera": (56, 40)}
    cs = [carta_clausula(*c, de="Herbário") for c in GRIMORIO]
    g = m("donaceleste", "Dona Celeste", 25, 30) + m("panda", "Mingau", 25, 24)
    for x in SECRETOS:
        w = 60 if x["nd"] > 12 else 44 if x["nd"] >= 7 else 36
        n = {"autocobre": 2, "matilhagrudada": 3, "oquecresceu": 2, "grifodespelado": 2, "escorpiaomagma": 2, "quatrofomes": 2, "brasapenada": 2}.get(x["id"], 1)
        if x["id"] == "cromo":
            w = 25
        if x["id"] != "iris":        # a gárgula cinza não luta; quem luta são as sete
            g += m(x["id"], x["nome"], w, w, n)
        g += "".join(m(v["id"], v["nome"], 36, 36) for v in x["var"])
        g += "".join(m(f["id"], f["nome"], *TAM.get(f["id"], (60, 60))) for f in x.get("formas", []) if f["id"] != x["id"])
    return pagina(CSS_CARTA + CSS_MARCA.replace(".folha{", ".tiras{"), em_folhas(cs) + f'<h2>Só pro mestre</h2><p>Recorte no tracejado, dobre no meio e cole as costas.</p><div class="tiras">{g}</div>')


def mapas():
    css = ".x{height:187mm;break-after:page;display:flex;flex-direction:column}.x:last-child{break-after:auto}.x img{width:100%;object-fit:contain;min-height:0;flex:1}h1{font-size:18pt;margin:0 0 3mm}"
    it = [("Arrebol, o mundo", "Mapa_do_Mundo"), ("A Fundura, em corte", "Mapa_da_Fundura"), ("As Cortes", "Mapa_das_Cortes"), ("Nova Aurora", "Mapa_de_Nova_Aurora"), ("As Cortes · só pro mestre", "Mapa_das_Cortes_Mestre")]
    return pagina(css, "".join(f'<section class="x"><h1>{t}</h1><img src="{(UNI / "Mapas" / (f + ".png")).as_uri()}" alt="{t}"></section>' for t, f in it))


def main():
    (RPG / "mapas").mkdir(exist_ok=True)
    trab, tmp = [], []
    for nome, fn, desc, op in (("mesa/Escudo_do_Mestre", escudo, 4, dict(paisagem=True, margem="10mm")), ("mesa/Folhas_de_Apoio", folhas, 6, dict(margem="14mm")), ("mesa/Cartas", cartas, 6, dict(margem="10mm")),
                               ("mesa/Marcadores", marcadores, 0, dict(margem="10mm")), ("mesa/Segredos_do_Mestre", segredos, 0, dict(margem="10mm")), ("mapas/Mapas", mapas, 3, dict(paisagem=True, margem="10mm"))):
        h = RPG / (nome + ".tmp.html")
        h.write_text(fn(), encoding="utf-8"); tmp.append(h)
        trab.append(dict(html=str(h), pdf=str(RPG / (nome + ".pdf")), **op))
    r = subprocess.run(["node", str(RPG / "ferramentas/pdf.js"), json.dumps(trab)])
    for h in tmp:
        h.unlink()
    raise SystemExit(r.returncode)


if __name__ == "__main__":
    main()
