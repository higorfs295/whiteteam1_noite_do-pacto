# Três Futuros

**Aviso: esta pasta inteira é spoiler** da aventura *O Enjeitado*, do livro [Portas Fechadas](../10_RPG_de_Mesa/livros/11_Portas_Fechadas.md). Se você vai jogar aquela aventura, pare aqui.

Quando o grupo foge de Quebranto, o mundo segue por uma de três rotas. Cada uma termina num mundo tão diferente que virou **outro jogo**: outras regras, outros povos, outros reinos, outros cinco livros.

| | [Roxo como o Vinho](roxo_como_o_vinho/) | [Cemitério das Fadas](cemiterio_das_fadas/) | [Inferno Abissal](inferno_abissal/) |
|---|---|---|---|
| **Nasce quando** | Fogem sem lutar | Lutam e fogem no meio | Cromo morre e todos fogem |
| **O mundo** | As cortes viraram uma só, sob um imperador de treze anos | Quase todo o território das fadas é dos mortos, e ninguém lá dentro tem notícia de fora | Icarus Quebranto governa quase tudo, e o que vivia embaixo subiu |
| **Vocês são** | Gente que orbita o trono | Sobreviventes de um abrigo | Rebeldes |
| **Tom** | Intriga, duelo, comédia de salão | Sobrevivência e luto | Rebelião e horror |
| **Dados** | Punhado de d6: 5 e 6 são cachos, 1 é borra | Dois dados, vale o maior | 2d10, Brasa contra Cinza |
| **O que acaba** | Reputação | Objetos, silêncio, comida | As letras do seu nome |
| **Povos jogáveis** | 26: 8 da safra, 5 que evoluíram no banquete e 13 originais. Quatro têm linhagens, e os ferais ganharam os suricatos | 17: 9 da guerra e 8 originais | 19: 12 derivados e 7 de baixo da Raiz |
| **Não jogáveis, com verbete** | Cinco mareanos, o último pálido, o casal gremlin e um segredo | A segunda via, só como personagem pronto | Últimos humanos, fadas e ferrenhos, e as avulsas |
| **Ofícios** | 12, com 5 talentos cada | 12, com 5 talentos cada | 12, com 5 talentos cada |
| **Poderes** | 24 Brindes | 20 Ritos | 24 Tições |
| **Criaturas** | 20, e mais variantes | 22, sete delas mutantes | 32, e sete regentes |
| **Aventuras prontas** | 4 | 5 | 4 |
| **Evento secreto** | O Último Armário, com Kooka | A Terceira Lua, com Lupércio Duas-Mortes | Ainda não há |
| **Quebranto** | Morreu em batalha | Morreu na guerra, com Cromo | É o imperador |
| **Ano** | 417 | 417 | 440 |

## O que há em cada pasta

| Livro | Quem abre |
|---|---|
| **1. Jogador**: regras, povos, ofícios, poderes, equipamento, personagens prontos | Todos |
| **2. Mundo**: crônica, povos e misturas, reinos, facções, costumes, mapas | Todos |
| **3. Mestre**: a verdade, o elenco, segredos, campanha, finais, tabelas | **Só quem mestra** |
| **4. Bestiário**: criaturas, com sinal, comportamento, fraqueza e o que deixam | **Só quem mestra** |
| **5. Aventuras**: prontas, em ordem | **Só quem mestra** |
| **Ficha**: preenchível, em branco e com seis personagens prontos | Todos |

Os PDFs estão em `pdf/`. Os mesmos livros, pra ler no GitHub, são os arquivos `1_` a `5_`. Há ainda `Mapa_das_Cortes.png`, `Mapa_do_Mundo.png`, `Cena.png` (a cena do trono, que é também a capa) e `arte/`, com uma figura por povo e criatura.

**Atenção no Cemitério:** o `Mapa_do_Mundo.png` dele é **segredo do mestre**. Os personagens não sabem o que existe do lado de fora, e o jogo depende disso.

**Pra começar:** leia *Como se joga*, imprima as fichas prontas e abra a primeira aventura. Nenhum dos três exige conhecer *Pacto & Brecha*.

## Refazer os arquivos

Precisa de Python 3 com Pillow, numpy, lxml, reportlab e pypdf, mais pandoc, node e playwright pros PDFs.

```bash
cd 12_Tres_Futuros/ferramentas
```

```bash
python3 mapas.py && python3 cenas.py && python3 arte.py && python3 livros.py && python3 fichas.py
```

```bash
python3 verificar.py
```

Pra refazer os livros de um jogo só, use `python3 livros.py roxo`, `cemiterio` ou `inferno`. O texto está em `<jogo>/fonte/`. Povos, ofícios, poderes, reinos, facções e criaturas estão em `<jogo>/dados.json`. O resto é gerado.

| Arquivo de desenho | O que tem |
|---|---|
| `gente_futura.py` | Povos novos |
| `feras_futuras.py` | Primeiras criaturas, regentes, Amaro e Icarus |
| `feras_abismo.py` | Papa-tripas e o que saiu da Raiz do Mundo |
| `feras_jardim.py` | Criaturas do Roxo e as duas armas de Amaro |
| `feras_cemiterio.py` | Mutantes e assombros do Cemitério |
| `feras_evoluidas.py` | Quem evoluiu no banquete, sobreviventes, suricatos, danados, tigres de lava, Kooka e Lupércio |

## O que foi conferido, e o que não foi

- **Conferido por programa:** personagens prontos seguem as regras do próprio livro; nenhum segredo de reino, terra, facção, criatura ou regente aparece nos dois livros do jogador; nada do mundo de fora vaza pro jogador do Cemitério; Quebranto e Cromo não aparecem vivos lá; os povos de cada jogo são os que foram pedidos, e nenhum povo retirado do Cemitério aparece no texto; os dois vilões secretos e a princesa escondida não aparecem pro jogador; todo link e figura existe; as fichas têm campos de verdade; as façanhas somam as quinze letras do nome do imperador; a costa dos seis mapas é a do universo original.
- **Calculado:** a tabela de chances de cada livro é exata. A de lutas é simulação, quatro mil vezes cada, com personagens que só batem.
- **Não testado:** ninguém jogou nenhum dos três ainda. Durações e dificuldade são estimativa.

As razões de cada escolha estão em [DECISOES.md](DECISOES.md).
