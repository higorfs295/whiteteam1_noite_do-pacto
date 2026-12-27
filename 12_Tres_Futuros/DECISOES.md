# Decisões

**Spoiler**, como a pasta toda.

## O que veio pedido e o que foi inventado

**Pedido, na primeira versão:** as três rotas e o que cada campanha revela; os três títulos; as Garras Demoníacas, as 72 horas e a metade da vitalidade; o sonho de aviso; o neto bastardo da nona princesa, de treze anos, quase todo humano; a Serra como estado vassalo; o Domínio dos Mortos sem mestre; o Cromo devorado no quinto dia; o avô; o nome Icarus; o segundo nome ao sentenciar Ysolde; a aparência de Icarus e da foice; a morte dos personagens na terceira campanha; as três cenas de trono; as pontes entre os continentes no império de Icarus; os regentes de cada continente, escolhidos e transformados por ele; o avanço dos mortos.

**Pedido, na segunda versão:** mais profundidade nos três; no Inferno, a quase extinção de humanos, feéricos e ferrenhos, raças derivadas e raças de baixo da Raiz, os papa-tripas como polícia (cinco braços, um no alto da cabeça, os órgãos que regeneram de três a sete dias), criaturas derivadas de árvores, peixes, dragões, quimeras, harpias e lesmas; no Cemitério, Quebranto e Cromo mortos na guerra, os outros reinos e raças ainda vivos, os personagens sem saber disso, e ao menos dois mutantes; no Roxo, a morte de Quebranto em batalha, a volta dos outros povos, o punhal Bênção de Baco e a manopla esquerda Toque do Delírio.

**Invenção, a aprovar pela equipe:**

| Jogo | O que eu inventei |
|---|---|
| **Todos** | As regras; os nomes e textos de povos novos, ofícios, poderes, reinos, facções, criaturas e personagens |
| **Vinho** | O nome **Amaro Espinheiro**; que o golpe final foi do pai dele, **Sarmento**, e que os dois morreram juntos; que a regência atacou sabendo da criança; a videira com dois nomes; o que cada arma divina faz e quanto custa; Baco voltando |
| **Cemitério** | Como os dois morrem; que a última ordem foi *comam* e ninguém a desfez; as duas mãos e a palavra *chega*; o que acontece em cada terra de fora; as cartas que a Liga recolhe |
| **Inferno** | Os sete regentes, com nome, passado e fraqueza; as quinze letras; as Listas; a regra do Banquete e como se escapa dele; os nomes de tudo o que subiu |

## Três sistemas, e não um livro de cenário

O pedido foi explícito: são jogos diferentes. Cada regra foi escolhida pelo que faz a mesa sentir.

| Jogo | Regra central | Por quê |
|---|---|---|
| Vinho | Beber dá dado e aumenta a borra | Todo sucesso é uma tentação. A mesa fica engraçada antes de ficar perigosa |
| Cemitério | O objeto usado é um dado que encolhe | A tensão não é morrer, é gastar. O Ruído fica à vista, então o silêncio à mesa vira parte do jogo |
| Inferno | Dois dados que competem e um nome com letras | A coragem se acumula e queima. Perder não é cair, é ser esquecido |

Nenhum texto ou regra foi copiado de outro RPG.

## Mapas: a mesma costa

A primeira versão tinha um litoral novo por jogo e parecia erro de continuidade. Refiz sobre o terreno de `09_Universo_Expandido/ferramentas/gerar_mapas.py`: mesma costa, mesmos rios, mesmas serras. Regiões e fronteiras mudam, porque o mundo mudou; os continentes não. O que cada futuro acrescentou é cicatriz por cima do desenho:

- **Vinho:** raízes de videira que passaram por baixo do mar e viraram pontes.
- **Cemitério:** o Domínio cobre quase todas as Cortes, e os lugares vivos de lá são manchas. Convivas não respiram, então andaram pelo fundo do mar até quatro praias. O resto do mundo continua de pé.
- **Inferno:** a Boca no lugar de Nova Aurora, rachaduras, e as **Espinhas**, pontes de vértebra com lava, no mesmo papel das pontes de vinha.

`gerar_mapas.py` ganhou só o que permite reaproveitar o terreno. Os mapas dele não mudaram.

## Cronologia

O casebre é no ano 412. Uma campanha vale um ano [PREMISSA]. Por isso Vinho e Cemitério começam em 417. O Inferno pula pra 440 porque um império precisa de tempo pra parecer eterno, e pra que os personagens novos possam ser filhos dos antigos.

## Matar os personagens sem rolar dado

É o pedido da rota do Abismo, e foi mantido: não acordam, e a mesa não é avisada da rota. Acrescentei uma conversa **no começo da campanha**, sobre aceitar ou não uma história em que os heróis podem perder de vez, e os mortos voltam como Ecos no jogo seguinte. Assim a surpresa continua, e ninguém perde o personagem pra sempre.

## Amaro é uma criança

Ele governa, decide e é engraçado, mas o livro do mestre proíbe violência gráfica e qualquer insinuação romântica com ele. Bebe suco, e isso vale como regra.

## Regentes corruptos, e soltáveis

Cada um fez um pedido razoável e recebeu uma resposta monstruosa. Isso os deixa culpados e explica o corpo. Há dois jeitos de vencer, derrubar ou desfazer o pedido, e os dois tiram de Icarus um poder na luta final. Uma das sete não pediu nada, pra que a regra tenha uma exceção que doa.

## Cinco livros por jogo

A primeira versão tinha dois livros curtos por jogo, umas cinco mil palavras, e a crítica foi justa: parecia cenário, e não jogo. Agora cada um tem de vinte e cinco a trinta e duas mil, em cinco livros (contagem do Markdown gerado, com marcação). O que cresceu não foi enfeite:

- **Escolha de personagem:** de 8 povos e 6 ofícios pra 23 a 29 povos e 12 ofícios, e um sistema de poderes que não havia, com custo próprio (taça, sacrifício doméstico, Fogo).
- **Coisas pra fazer:** cada jogo ganhou subsistemas que só servem a ele. O Vinho tem intriga, processo e salão. O Cemitério tem abrigo com obras, moradores, frio e saída planejada. O Inferno tem captura, Banquete, perseguição e batalha.
- **Lugares com gente:** cada reino tem história, cinco lugares, três pessoas com um desejo, boatos (uns falsos) e, só pro mestre, segredo e ganchos.
- **Criatura com comportamento:** sinal antes de aparecer, como age, fraqueza que não é bater, e o que deixa.

`verificar.py` reprova se um jogo cair abaixo de vinte mil palavras.

## Vinho: ninguém sumiu

Os povos da safra tomaram o lugar dos originais na primeira versão. Agora os 21 originais estão de volta, cada um com o que a videira mudou ou não mudou na vida dele. A safra é um grupo a mais. As outras terras também voltaram, com capítulo próprio.

**As armas de Amaro** são divinas e o dono é uma criança sensata. Por isso as duas são fortes no que revelam, e não no que matam: o punhal faz o outro sentir o que ele sente, a manopla mostra o que a pessoa mais deseja. As duas cobram dele um preço emocional. Elas também servem ao final da campanha: é com elas que ele pode, uma vez, mostrar a verdade a todo mundo.

## Cemitério: morto é morto

Quebranto e Cromo morrem na última noite da guerra, no mesmo pátio. O livro do mestre diz com todas as letras que nenhum dos dois volta e proíbe trocá-los por fantasma ou parente. O vilão passou a ser **uma ordem que ninguém desfez**, o que explica os mortos sem mestre sem precisar de um mestre escondido.

**O mundo de fora existe, e só o mestre sabe.** Os livros do jogador trazem cinco boatos que se contradizem e a frase *não sabemos*. O mapa-múndi e as seis terras estão só no livro do mestre, com uma tabela de sinais pra dar a verdade aos poucos. O isolamento tem causa: o Deserto de Sal-Estático já estragava rádio no universo original, e agora é um muro em volta.

Humano, feérico e toupo não aparecem entre os povos originais daquele jogo porque já estão lá com outro nome: restante, apagado e coveiro.

**Mutantes.** Pra não serem só monstros com mais braço, têm uma regra: o Contágio é uma ordem dentro do corpo, e quando o corpo não consegue cumpri-la, ela muda o corpo. Cada mutante conta onde ficou preso. A mesma regra serve pro mestre inventar outros.

**Folclore.** Corpo-Seco, Bradador e Cabra-Cabriola são figuras do folclore brasileiro. Usei o nome e a ideia geral, de memória, e adaptei o resto ao jogo. [Não conferi fontes; vale uma leitura de quem conhece.]

## Inferno: o Banquete tem porta fechada

Os papa-tripas seguem a descrição pedida: cinco braços, um no topo da cabeça, compridos e elásticos; prendem, comem os órgãos vitais mastigando no ouvido, e eles se regeneram por três a sete dias. Pra isso virar jogo, e não só horror, o Banquete é uma **captura com prazo**: quem foi levado joga o que a cabeça faz, os outros têm os dias contados pra buscá-lo. O livro manda fechar a porta da cena antes do detalhe e pede acordo da mesa antes de usar. As criaturas novas seguem o critério de mostrar **o que foram**: cada uma é uma coisa comum que obedeceu demais.

A polícia estava fraca na simulação: um deles caía em duas rodadas. Subi Alvo, Vida e dano. Agora uma dupla custa, em média, uma queda a um grupo iniciante.

## Números

Na simulação de `contas.py`, em que quatro personagens prontos só batem:

- **Vinho:** quase toda luta comum é ganha. É de propósito: o perigo ali é a reputação. O Trigésimo Primeiro, a Festa e a Videira-Mãe são as exceções.
- **Cemitério:** um conviva é fácil, quatro custam duas baixas, o Salgado seco não se vence batendo (água resolve), o Banquete ganha três de cada quatro vezes.
- **Inferno:** os regentes são vencidos, e custam de três a sete letras ao grupo. Icarus com o nome inteiro nunca perde. Com seis letras riscadas, perde metade das vezes. Com nove, quase sempre.

A simulação **não** inclui dons, talentos, poderes, fraquezas nem o que os regentes emprestam.

## Licença

A definir pela equipe, como no resto do projeto. A arte desta pasta é desenhada por código, sem imagem de terceiros. As fontes são as de `08_Identidade_e_Creditos`.
