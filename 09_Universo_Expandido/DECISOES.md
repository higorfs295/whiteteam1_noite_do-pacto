# Decisões do universo expandido

Cada item diz o que foi decidido, por quê e o que ficou de fora.

## 1. O material original não foi alterado (com uma exceção; ver 14)
As pastas 01 a 08 são versões finais de uma apresentação que já aconteceu, feitas por quatro pessoas. A expansão só acrescenta (pastas 09 em diante e uma seção no README). Em conflito, o texto da pasta 06 vence.

## 2. Um tema só: promessa quebrada
A história original gira em torno de regra, brecha, dívida e registro. Em vez de importar um bestiário genérico, **todo monstro nasce de uma promessa quebrada**. Isso dá um motivo pra cada bicho, uma fraqueza que se descobre conversando e um jeito de criar monstro novo: comece pela frase.

## 3. Povos: de três pra onze (primeira versão; ver 10 a 12)
O pedido era pelo menos dobrar. O original tem feéricos, humanos e o meio-fada (Lírio). Entraram oito, escolhidos pra encostar no tema: quem tem ferro no sangue (ferrenhos), quem foi nomeado (nomeados), quem morreu com contrato aberto (ecos), quem não tem "meu" (miceliais) e assim por diante. Os **urutaus** homenageiam o nome do grupo; o logo da UrutauSec **não** foi usado, porque é restrito ao material do grupo.

Nenhum povo é vilão por natureza.

## 4. A dívida entre Corvina e Lírio
O texto original aponta pros dois lados: a ficha dele diz que **ele** deve um favor; a mensagem dela diz "**te devo** uma noite antiga". Em vez de tratar como erro, virou enredo: as duas dívidas existem (segredo 6). Se a equipe preferir outra explicação, basta mudar `dados/segredos.md`.

## 5. Quatro leis ou cinco
O texto da pasta 06 lista quatro leis; a página interativa tem uma quinta, "o livro de prata não se apaga". A expansão usa as cinco.

## 6. As datas fecham
O ano atual é 412. A chuva começou em 372 (40 anos, como no original), Ivone entrou em 382 (30 anos de casa, aos 31), o apagão foi em 398 (Lírio com 9) e o contrato da água, de 313, faz 99 anos agora.

## 7. Dados separados do texto
Monstros, povos e lugares moram em JSON. O livro do RPG e o jogo leem os mesmos arquivos, então o Rato de Fibra tem o mesmo nome, a mesma frase e o mesmo sprite nos dois.

## 8. Arte por código
Os sprites originais são de frente e têm um quadro só, então não servem pra animar de lado. Os novos saem de scripts em Python, com a mesma luz e o mesmo contorno. Vantagens: licença limpa, estilo único, variante barata. Custo: menos expressão do que um artista daria.

## 9. Sem Valorant
Os paralelos com agentes do Valorant ficaram na apresentação. O próprio repositório registra que a política da Riot não permite usar a propriedade intelectual dela em jogos e aplicativos, e os dois projetos novos são jogos.

## 10. Trocado deixou de ser povo
A primeira versão tratava "trocado" como a raça dos meio-fada, porque Lírio é as duas coisas. Estava errado: misturava ascendência com biografia e fazia todo híbrido parecer resultado de um rapto. Agora **híbrido** é uma regra que vale pra qualquer par de povos, com 16 misturas que têm nome e arte, e **trocado** é um passado possível, que no RPG virou antecedente. A ficha da Lírio não perdeu nada: ela é meio-fada e foi trocada.

## 11. Onze povos novos
Entraram onze: ferais, goblins, ciborgues, androides, enxames, bis, toupos, quitinos, pálidos, alísios e teiús. Critérios:

- **Ferais** são gente de duas peles, não doença. Lobisomem é uma das sete linhagens. A maldição clássica continua existindo, separada, com o nome de Mordida, porque "maldição" e "etnia" não podem ser a mesma palavra num jogo em que as pessoas vão escolher ser um.
- **Goblins** são os clássicos: pequenos, verdes, ladrões na fama. A fama é discutida dentro do mundo. Hobgoblin, bicho-papão e gremlin vêm do folclore, sem nada copiado de outro RPG.
- **Quatro povos tecnológicos**, porque "robô" não é uma ideia só: carne com peça (ciborgue), pessoa fabricada (androide), pessoa espalhada (enxame) e pessoa copiada (bis). Os nomeados continuam sendo coisa que acordou.
- **Três subterrâneos**: quem constrói lá embaixo (toupo), quem vive em colmeia (quitino) e quem fugiu pra lá (pálido).

## 12. O mundo cresceu pra fora, sem mudar o que já estava escrito
O mapa antigo virou o de **uma** das oito terras, e no mapa-múndi ele aparece na escala certa: um décimo do lado, um centésimo da área. Pra que as outras não fossem as Cortes com outra tinta, cada uma ganhou um jeito próprio de segurar a palavra (matilha, licença, troca, testamento, escuro, canto, nó), e daí saem a lei, os monstros e o tipo de aventura.

O enredo da Primeira Cláusula agora ameaça as Cortes, e não o planeta. Quem quiser a versão antiga, em que tudo está ligado, encontra a opção em `05_Segredos.md`.

O arquivo `Mapa_de_Arrebol.png` passou a se chamar `Mapa_das_Cortes.png`, porque o nome antigo ficou falso.

## 13. O jogo 2D não foi alterado
O jogo se passa nas Cortes e usa as 34 espécies que têm o campo `jogo` (comportamento e velocidade). As 28 novas não têm, então ficam de fora: `11_Jogo_2D/fonte/bestiario.js` faz esse filtro. Pra pôr uma criatura nova no jogo, falta escrever esse campo e dar a ela uma região de lá.

## 14. Lírio é menina, e isso valeu pra trás

Lírio Maré é uma personagem feminina, por decisão do dono da história. O texto antigo a tratava no masculino em vários pontos, embora o desenho original já fosse de menina. A correção foi feita **também nas pastas 01, 03, 04, 06 e 07**, a única mudança nelas desde a v9. Só trocaram as palavras que marcavam gênero, como "o Lírio", "ansioso" e "sozinho". Nos PDFs a troca foi feita dentro do arquivo, sem refazer a página, e as páginas foram comparadas por imagem antes e depois. Um trecho precisou de outra redação: "Ele deve um favor pra ela" virou "Lírio deve um favor a ela", porque com duas mulheres na frase o pronome ficaria ambíguo.

O antecedente "Trocado no berço" continua no masculino: é nome de regra e vale pra qualquer pessoa.

## 15. Criaturas secretas em arquivo separado

`dados/monstros_secretos.json` e `ferramentas/feras_secretas.py` guardam as 16 criaturas e 13 variantes de três eventos do RPG. Quebranto e Cromo têm também `formas`: o mesmo personagem em outro momento da cena, com arte própria e sem ficha separada. Ficam fora de `monstros.json` porque tudo que está lá vai parar no Bestiário, no jogo e no catálogo. Na cronologia pública há só uma pista: o ano 377, com sete dias em branco.
