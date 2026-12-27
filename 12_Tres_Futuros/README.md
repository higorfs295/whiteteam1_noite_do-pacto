# Três Futuros

**Aviso: esta pasta inteira é spoiler** da aventura *O Enjeitado*, do livro [Portas Fechadas](../10_RPG_de_Mesa/livros/11_Portas_Fechadas.md). Se você vai jogar aquela aventura, pare aqui.

Quando o grupo foge de Quebranto, o mundo segue por uma de três rotas. Cada uma termina num mundo tão diferente que virou **outro jogo**: outras regras, outros povos, outros reinos, outra ficha.

| | [Roxo como o Vinho](roxo_como_o_vinho/) | [Cemitério das Fadas](cemiterio_das_fadas/) | [Inferno Abissal](inferno_abissal/) |
|---|---|---|---|
| **Nasce quando** | Fogem sem lutar | Lutam e fogem no meio | Cromo morre e todos fogem |
| **O mundo** | As cortes viraram uma só, sob um imperador de treze anos | Quase todo o território das fadas é dos mortos | Icarus Quebranto governa quase tudo |
| **Vocês são** | Gente que orbita o trono | Sobreviventes de um abrigo | Rebeldes |
| **Tom** | Intriga, duelo, comédia de salão | Sobrevivência e luto | Rebelião |
| **Dados** | Punhado de d6: 5 e 6 são cachos, 1 é borra | Dois dados, vale o maior | 2d10, Brasa contra Cinza |
| **O que acaba** | Reputação | Objetos, silêncio, comida | As letras do seu nome |
| **Ano** | 417 | 417 | 440 |

## O que há em cada pasta

| Arquivo | Pra quê |
|---|---|
| `pdf/..._Jogador.pdf` | Regras, povos, ofícios, equipamento, o mundo. Todos podem ler |
| `pdf/..._Mestre.pdf` | A verdade, o elenco, criaturas, aventura pronta, campanha, finais. **Só quem mestra** |
| `pdf/..._Ficha.pdf` | Ficha preenchível em branco e quatro personagens prontos |
| `1_Livro_do_Jogador.md`, `2_Livro_do_Mestre.md` | Os mesmos livros, pra ler no GitHub |
| `Mapa_das_Cortes.png`, `Mapa_do_Mundo.png` | Os dois mapas |
| `Cena.png` | A cena do trono, que é também a capa |
| `arte/` | Povos, criaturas e regentes, um por arquivo |

**Pra começar:** leia *Como se joga* (três páginas), imprima as fichas prontas e abra a aventura do Livro do Mestre. Cada uma foi pensada pra uma sessão. Nenhum dos três exige conhecer *Pacto & Brecha*.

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

O texto está em `<jogo>/fonte/`. Povos, reinos, criaturas e regentes estão em `<jogo>/dados.json`. O resto é gerado.

## O que foi conferido, e o que não foi

- **Conferido por programa:** personagens prontos seguem as regras do próprio livro; nenhum segredo de reino, criatura ou regente aparece no livro do jogador; todo link e figura existe; as fichas têm campos de verdade; as façanhas somam as quinze letras do nome do imperador; a costa dos seis mapas é a do universo original.
- **Calculado:** a tabela de chances de cada livro é exata. A de lutas é simulação, quatro mil vezes cada, com personagens que só batem.
- **Não testado:** ninguém jogou nenhum dos três ainda. Durações e dificuldade são estimativa.

As razões de cada escolha estão em [DECISOES.md](DECISOES.md).
