# A Noite do Pacto, o jogo 2D

Explorar, minerar, construir e lutar em Arrebol, no espírito de Terraria, com os seis personagens da história. Um mundo novo por partida, nove regiões, 55 monstros, quatro chefes e quatro finais.

**Pra jogar:** baixe [`jogar/Noite_do_Pacto_2D.html`](jogar/Noite_do_Pacto_2D.html) e abra no navegador. É um arquivo só, funciona sem internet e não instala nada.

![Nova Aurora de noite](imagens/cidade.png)

| | |
|---|---|
| ![O Espinhal](imagens/espinhal.png) | ![Geleira da Memória](imagens/geleira.png) |
| ![Arquipélago das Âncoras](imagens/mar.png) | ![A bomba sete](imagens/bomba.png) |
| ![Mochila](imagens/mochila.png) | ![Bestiário](imagens/bestiario.png) |

## Controles

| Tecla | Faz |
|---|---|
| `A` `D` ou setas | andar |
| `Espaço` ou `W` | pular; segurando, quem tem asa plana; na água, nada |
| `S` | descer de plataforma |
| Clique | usar o que está na mão: bater, atirar, minerar, construir, comer |
| `F` ou botão direito | falar, abrir baú, porta, cama e outros |
| `Q` | habilidade do personagem |
| `1` a `0`, roda do mouse | trocar de item no cinto |
| `E` | mochila e receitas |
| `J` `B` `M` | missões, bestiário, mapa |
| `Shift` + clique com a chave | tirar parede de fundo |
| `Esc` | **Ferro!** Para tudo, igual na mesa |

No celular aparecem botões na tela, e tocar no mundo usa o item da mão.

## Personagens

| Quem | Habilidade (`Q`) | Sempre |
|---|---|---|
| **Corvina Vael** | *Golpe na fresta*: atravessa até três blocos de parede e fere quem estiver no caminho | Plana longe. Ferro queima |
| **Tobias "Doc" Ferraz** | *Anel de ferro*: onda que apaga magia, empurra e machuca | Vê vida e fraqueza de todo monstro. Defesa +3 |
| **Lírio Maré** | *Turno da madrugada*: por 12 s, enxerga minério, baú e monstro através da parede | Tiro +20%. Plana um pouco |
| **Dona Ivone Arraial** | *Ouvir a parede*: por 8 s, cada batida quebra 3 por 3 | Minera 45% mais rápido. Defesa +2 |
| **Ysolde de Prata** | *PAUSA*: monstros param por 4 s, chefe por 2 | Cláusula +25%. Tinta 120. Ferro queima |
| **Benedito "Bené" Takeda** | *Está anotado*: volta pro lugar e pra vida de cinco segundos atrás | Monstro solta 60% mais. Desconto na loja |

Os cinco que você não escolheu moram na cidade, conversam e fazem pedidos.

## Como a partida anda

1. **Tábuas e bancada.** Os três postes da praça dão nove; a décima está nas palafitas.
2. **Forja e cobre**, nas cavernas.
3. **A bomba sete**, nos túneis embaixo da cidade.
4. **A Mãe-Espinho**, na clareira do Espinhal, à noite.
5. **O Leviatã de Âncoras**, no fundo da Fossa das Marés.
6. **O poço até o Núcleo** e a mesa das cinco cadeiras, com o Tabelião Oco.
7. **O contrato vence** e você decide o que fazer com ele. Quem ajuda os outros cinco descobre uma saída sem luta.

Algumas regras do mundo que mudam o jeito de jogar:

- Todo monstro nasceu de uma promessa quebrada. Na primeira vitória, o bestiário conta qual; na terceira, conta a fraqueza, e **acertar a fraqueza dá o dobro de dano**.
- **Ferro** machuca mais coisa de fada e queima Corvina e Ysolde se usarem sem luva.
- A cada três noites vem uma **Noite do Pacto**, com muito mais monstro. Monstro não nasce onde há parede de casa ao fundo, e nasce bem menos perto de lanterna.
- Morrer custa 15% das gotas, que ficam no chão onde você caiu.

A partida salva sozinha a cada minuto, no navegador. Pra guardar ou mudar de aparelho, use **Ferro!** e **Baixar a partida**.

## O que tem dentro

| | |
|---|---|
| Mundo | 900 por 280 blocos, gerado por semente: Mar de Vidro, Espinhal, Baixa-Maré, Nova Aurora, Campos Sem Nome, Serra do Ferro-Velho, Deserto de Sal-Estático, Planalto de Prata e Geleira da Memória, mais túneis, Bosque de Baixo, Fossa e Núcleo |
| Monstros | 55 fichas: 34 espécies e 21 variantes, as das Cortes no [bestiário](../09_Universo_Expandido/). As das outras terras não entram |
| Itens | 131, com 70 receitas em três estações |
| Construção | 43 blocos e 11 paredes, com luz colorida, água que escorre e árvore que cai |

## Mudar alguma coisa

| Pra mudar | Edite |
|---|---|
| Blocos, itens, receitas, loja | `fonte/blocos.js`, `fonte/itens.js` |
| Personagens, falas, pedidos, finais | `fonte/gente.js` |
| Monstros: nome, promessa, vida, dano | [`../09_Universo_Expandido/dados/`](../09_Universo_Expandido/dados/) |
| Comportamento de monstro e chefe | `fonte/monstros.js` |
| Forma do mundo | `fonte/mundo.js` |
| Regras gerais | `fonte/jogo.js`, `fonte/fisica.js` |
| Desenho, luz, som | `fonte/desenho.js`, `fonte/arte.js`, `fonte/luz.js`, `fonte/som.js` |
| Telas | `fonte/painel.js`, `fonte/index.html`, `fonte/estilo.css` |

Não edite o HTML de `jogar/`: ele é gerado. Precisa de Node 22 ou mais novo.

```bash
cd 11_Jogo_2D
npm install
npm run construir
npm run testar
node testes/navegador.cjs
```

O último precisa do `playwright` com Chromium.

## O que foi testado

- **Regras, 32 testes:** um dia inteiro simulado com cada personagem; os 55 monstros rodando 20 s cada; minerar, construir, chefe chamado e vencido, Noite do Pacto, gravar e abrir; em quatro sementes, os lugares da história são alcançáveis com a ferramenta certa, e o Núcleo só com a última; toda receita é alcançável.
- **Navegador, 33 verificações:** o arquivo final, no Chromium, com mouse e teclado: os seis personagens, minerar e repor um bloco, montar, conversar, salvar e continuar, os quatro finais, morrer e acordar, celular em pé e deitado (emulado). Nenhum erro no console, nenhum pedido de rede.

**O que falta:**

- Ninguém jogou uma partida inteira, do primeiro poste ao final. Os testes provam que cada etapa funciona, não que a curva de dificuldade é boa: vida e dano saíram de conta.
- Só o Chromium foi testado. Firefox, Safari e celular de verdade, não.
- O som foi gerado e toca sem erro, mas ninguém ouviu pra dizer se está agradável.
- Não tem multijogador nem controle de videogame.

Por que cada coisa é assim: [`DECISOES.md`](DECISOES.md). Artes, fontes e licenças: [`CREDITOS.md`](CREDITOS.md).
