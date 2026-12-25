# Pacto & Brecha · RPG de mesa no mundo de Arrebol

Tudo o que uma mesa precisa pra jogar a Noite do Pacto: regras, mundo, bestiário, aventura, campanha, fichas, dados e folhas de imprimir. O sistema é próprio, pequeno e usa a regra que a turma já conhece: 1d20 e +3 pra quem pensou bem.

![Mapa de Arrebol](../09_Universo_Expandido/Mapas/Mapa_de_Arrebol.png)

## Quero jogar hoje

1. Imprima [`fichas/Personagens_Prontos.pdf`](fichas/Personagens_Prontos.pdf) e deixe cada pessoa escolher um.
2. Abra [`mesa/Mesa_de_Dados.html`](mesa/Mesa_de_Dados.html) se não tiver dados. Baixe o arquivo e dê dois cliques.
3. Leiam juntos o **Pacto da Mesa**, primeira folha de [`mesa/Folhas_de_Apoio.pdf`](mesa/Folhas_de_Apoio.pdf).
4. Quem mestra lê o capítulo 1 do [Livro do Jogador](livros/01_Livro_do_Jogador.md) e a aventura [A Bomba que Canta Errado](livros/05_Aventura_A_Bomba_que_Canta_Errado.md).

## O que tem aqui

| O quê | Pra ler | Pra imprimir | Quem lê |
|---|---|---|---|
| Livro do Jogador | [md](livros/01_Livro_do_Jogador.md) | [pdf](pdf/01_Livro_do_Jogador.pdf) | Todos |
| Manual do Mestre | [md](livros/02_Manual_do_Mestre.md) | [pdf](pdf/02_Manual_do_Mestre.pdf) | Mestre |
| Livro do Mundo: história, povos, lugares | [md](livros/03_Livro_do_Mundo.md) | [pdf](pdf/03_Livro_do_Mundo.pdf) | Todos |
| Bestiário com fichas de jogo | [md](livros/04_Bestiario.md) | [pdf](pdf/04_Bestiario.pdf) | Mestre |
| Aventura *A Bomba que Canta Errado* | [md](livros/05_Aventura_A_Bomba_que_Canta_Errado.md) | [pdf](pdf/05_Aventura_A_Bomba_que_Canta_Errado.pdf) | Mestre |
| Campanha *Falta uma Noite* | [md](livros/06_Campanha_Falta_uma_Noite.md) | [pdf](pdf/06_Campanha_Falta_uma_Noite.pdf) | Mestre |
| Ficha em branco | [tela, faz as contas](fichas/Ficha_de_Personagem.html) | [pdf preenchível](fichas/Ficha_de_Personagem.pdf) | Todos |
| Seis personagens prontos, nível 3 | dentro da ficha de tela | [pdf](fichas/Personagens_Prontos.pdf) | Todos |
| Mesa de dados | [tela](mesa/Mesa_de_Dados.html) | | Todos |
| Escudo do mestre, quatro painéis | | [pdf](mesa/Escudo_do_Mestre.pdf) | Mestre |
| Folhas de apoio | | [pdf](mesa/Folhas_de_Apoio.pdf) | Todos |
| Cartas de cláusulas, relíquias e itens | | [pdf](mesa/Cartas.pdf) | Todos |
| Marcadores de papel, 55 criaturas e 17 pessoas | | [pdf](mesa/Marcadores.pdf) | Mestre |
| Mapas do mundo e da capital | | [pdf](mapas/Mapas.pdf) | A página 3 é só do mestre |

A **mesa de dados** tem d4, d6, d8, d10, d12, d20, d100 e moeda; soma expressões como `2d6+1d8+3` e `4d6m3` (mantém os três maiores); controla iniciativa com os monstros do bestiário, relógio de badaladas e Brechas do mestre; sorteia nas tabelas do livro. O botão **Ferro!** para a cena.

Os `.html` guardam o que você fez no próprio navegador. Pra levar a ficha a outro aparelho, use **Salvar arquivo** e **Abrir arquivo**.

## Mudar alguma coisa

| Pra mudar | Edite | Depois rode |
|---|---|---|
| Texto dos livros 1, 2, 5 e 6 | `livros/fonte/*.md` | `gerar_livros.py` |
| Ofícios, cláusulas, itens, tabelas | `dados/*.json` | todos os `gerar_*.py` |
| Mundo, povos, monstros | [`../09_Universo_Expandido/dados/`](../09_Universo_Expandido/dados/) | os geradores de lá e os daqui |
| Contas do sistema | `ferramentas/regras.py` | `simular.py > ../dados/simulacao.md` e todos os geradores |

```bash
cd 10_RPG_de_Mesa/ferramentas
python3 gerar_livros.py && python3 gerar_fichas.py && python3 gerar_mesa.py; python3 gerar_apoio.py; python3 verificar.py
```

Precisa de Python 3 com `reportlab`, `pillow`, `pypdf` e `lxml`, `pandoc` e Node com `playwright`. Só pra jogar não precisa de nada disso.

## O que foi testado

- `verificar.py`: os seis personagens batem com as notas de 1 a 20 da história original, ND citado nos textos confere com o bestiário, nenhum link quebrado, 13 PDFs abrem, as telas não usam rede.
- `testes/dados.test.js`: leitura das expressões e sorteio sem viés grosseiro.
- `simular.py`: dois mil combates por tipo de encontro, com um grupo que só bate. A tabela está no Manual do Mestre.

**O que falta:** nenhuma mesa de verdade jogou isto ainda. Os números de combate vêm de um modelo simples, e a duração da campanha é estimativa.

## Licenças

Textos, regras, mapas e arte de `09` e `10` são da equipe; a licença do conjunto ainda precisa ser escolhida por ela. Fontes Titillium Web, Dosis, Pixelify Sans, Silkscreen e Atkinson Hyperlegible: SIL Open Font License 1.1. O sistema não copia texto de nenhum outro RPG. As decisões estão em [`DECISOES.md`](DECISOES.md).
