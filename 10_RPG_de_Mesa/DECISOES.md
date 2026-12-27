# Por que o RPG é assim

## 1. Sistema próprio, e não D&D adaptado

A história já tinha regra: d20, +3 pra jogada boa, empate da defesa. Adaptar um sistema pronto obrigaria a turma a aprender outra coisa e traria licença alheia junto. *Pacto & Brecha* usa a conta que já existia e acrescenta só o que o tema pede: dívida, brecha e nome verdadeiro.

**O que se perde:** ninguém chega sabendo. Por isso a regra cabe em uma página.

## 2. As notas de 1 a 20 viraram perícias

Os personagens originais têm quinze notas, cinco por corte. Com a conta `(nota − 10) ÷ 2`, cada nota vira um bônus, e as quinze encaixam em cinco atributos com uma perícia de cada corte. O sexto atributo, Corpo, ganhou três perícias novas. Os seis personagens prontos foram montados **com as regras de criação** e batem com o original sem exceção; `verificar.py` confere.

## 3. Defeito é obrigatório

A história diz que nota baixa é de propósito: ninguém é perfeito. Então todo personagem tem de um a três defeitos, e cada um rende Brecha quando atrapalha de verdade.

## 4. "Ferro!" é regra de segurança da mesa

A palavra já existia no mundo com a mesma função. Usá-la na mesa deixa a parada natural e lembra o "mundo real" do exercício.

## 5. Todo monstro resolve sem luta

Se monstro é promessa quebrada, cumprir a promessa tem que funcionar. Toda ficha traz a frase e uma fraqueza que se descobre conversando ou observando.

## 6. Números calibrados por simulação

A primeira versão dos chefes vencia quase metade das vezes contra um grupo do nível certo (Tabelião: 35% de vitória do grupo). O multiplicador de Vida de chefe caiu de 3,2 pra 2,7. Hoje a vitória fica entre 58% e 84%, com um grupo que não usa plano nem cláusula.

O nível 3 continua mais duro que os vizinhos. Corrigir pedia mexer na progressão inteira por causa de um modelo simplificado, então o livro avisa e o teste em mesa decide.

## 7. Texto, dados e contas separados

Livro, ficha, escudo, tela e simulação leem os mesmos JSON e o mesmo `regras.py`. Trocar a Vida de um monstro não deixa versão velha em outro PDF. Os números do Bestiário não estão escritos em lugar nenhum: são calculados.

## 8. PDF pelo Chromium, ficha pelo ReportLab

Os livros têm duas colunas, tabelas e imagens, e HTML com CSS resolve isso bem. O Chromium não cria campo de formulário em PDF, e a ficha precisa deles; por isso ela é desenhada com ReportLab. O texto digitado usa Helvetica porque é o que todo leitor de PDF tem.

## 9. Telas em arquivo único

A mesa de dados e a ficha abrem com dois cliques, em qualquer computador, sem instalar nada e sem internet, como o painel que a equipe já entregou. O sorteio usa o gerador criptográfico do navegador e descarta a sobra que favoreceria números baixos.

## 10. Segredos separados

O Livro do Mundo pode ir pra mão de qualquer jogador. Spoiler só existe no Manual do Mestre, no Bestiário, nas aventuras, nas campanhas e na última página dos mapas.

## 11. O mundo primeiro, Nova Aurora depois

A primeira versão tinha uma aventura e uma campanha, as duas na mesma cidade. Agora cada uma das oito terras tem lei própria, conflito, facções, encontros, eventos de viagem e uma aventura pronta. A pergunta "onde fica a mesa de vocês?" abre a preparação do mestre. O que já existia continua, como uma entrada entre várias.

Cada terra muda **uma regra**, e não só o cenário: nas Cortes vale o escrito, em Urrana vale o cheiro, na Fundura vale o que se diz no escuro. É o que faz viajar parecer viajar.

## 12. Híbrido é família, trocado é história de vida

As duas coisas estavam misturadas num povo só, "trocado". Foram separadas:

- **Híbrido** é ter dois povos na origem. Pode nascer de casamento, mordida, implante, enxerto, pacto ou acidente. Vale pra qualquer par.
- **Trocado** virou antecedente: alguém deixado no lugar de outra pessoa. Vale pra qualquer povo, híbrido ou não. Zuca, goblin puro, é trocado; Brasa, híbrido, não é.

A regra é uma só pra todos os pares: uma vantagem de cada lado e um peso. Dezesseis misturas têm nome e um traço próprio. Escrever regra pra cada um dos 210 pares possíveis seria muito texto e pouco jogo.

**Lírio** passou de "trocado" a meio-fada com antecedente Trocado no berço. As notas originais não mudaram. Ficha salva na versão antiga abre já convertida.

## 13. Profundidade por escolha, não por conta

"Raso" podia ser resolvido com mais números. Preferimos mais decisões, com a mesma conta de sempre:

| Antes | Agora |
|---|---|
| Povo e ofício | Povo ou mistura, linhagem, antecedente, ofício, caminho e talentos |
| 8 ofícios | 12, cada um com dois caminhos (hoje são 20; ver 18) |
| 24 cláusulas | 36 |
| Só combate tinha regra própria | Viagem, perseguição, disputa, serviço com plano, tempo livre, companhia, casa e reputação |

O caminho só chega no nível 2. Quem joga pela primeira vez não encontra tudo de uma vez.

## 14. Implante sempre tem defeito

Implante só com vantagem viraria compra obrigatória. Todo implante traz um defeito, o corpo aguenta poucos e o ciborgue aguenta um a mais. Também combina com o tema: a peça tem contrato.

## 15. A mordida é maldição; feral é povo

Lobisomem aparece de dois jeitos. **Feral** é gente que nasceu com duas peles e vive bem assim. **A Mordida** é uma maldição que qualquer um pega, com saída. Misturar os dois faria de um povo inteiro uma doença.

## 16. Campanhas em esqueleto

*Cinco Mundos* traz pergunta, verdade, capítulos, elenco, relógio e finais, sem roteiro cena a cena. Cinco campanhas inteiras seriam centenas de páginas que ninguém testou. O esqueleto dá direção e deixa a mesa preencher.

## 17. Um livro inteiro pra quem nunca jogou

As aventuras de *Sete Portas* pedem de três a quatro horas e supõem que o mestre já saiba conduzir. *Primeiros Passos* parte do zero:

- **Uma ideia por aventura.** Cada uma ensina uma coisa: teste, conversa, combate, ação em grupo, exploração, investigação, decisão. A oitava junta tudo.
- **Formato fixo.** Uma frase, um texto pra ler em voz alta, três ou quatro cenas, uma saída sem luta e uma nota pro mestre no fim.
- **Duas forças por luta.** Personagem novo começa no nível 1, e os prontos são de nível 3. Sem as duas colunas, metade das mesas teria uma luta impossível ou sem graça. O verificador confere a soma de ND.
- **Uma por terra**, pra apresentar o mundo sem começar por Nova Aurora.

O pedido era de no mínimo seis. São oito porque o mundo tem oito terras.

## 18. De doze pra vinte ofícios

O pedido era de pelo menos 50% a mais; vieram 67%. Os oito novos cobrem o que faltava: cura sem cláusula (Raizeiro), sorte (Apostador de Esquina), morte e despedida (Coveiro), disfarce (Mascarado), velocidade (Mensageiro de Telhado), luta sem arma (Punho de Feira), explosivo (Fogueteiro) e juramento (Jurado). O Livro do Jogador aponta quatro ofícios simples pra primeira vez.

## 19. Objeto especial tem defeito, e só um Único por pessoa

Vale a lógica dos implantes: objeto só com vantagem vira lista de compras. São três graus, no máximo três ligados e um Único. O teto de ataque é +1, pra não desmontar a conta do sistema. Ferramenta não dá número: deixa tentar.

## 20. Meio-morto é estéril

Decisão do dono da história: todo filho de humano com eco é estéril. O texto fala disso como um fato do mundo, sem piada nem pena, e diz como essas famílias crescem. Não muda conta nenhuma na ficha.

## 21. Os eventos secretos ficam fora de tudo que o jogador abre

As criaturas estão em `monstros_secretos.json`, separadas do bestiário. Não aparecem no Livro do Mundo, no Bestiário, nos marcadores comuns nem no jogo 2D, e o verificador falha se algum nome vazar. Na mesa de dados, exigem marcar uma caixa. As cláusulas do Herbário só aparecem na ficha de quem escrever o nome do livro nela.

- **Abaixo da Raiz.** As gárgulas acordam uma por rodada, em ordem. A ordem é o que dá sentido aos fragmentos: cada cor fere a próxima. Cada andar repete as criaturas do anterior, como pedido. O gás é uma trilha de cinco passos, pra dar tempo de sentir medo. Depois do último degrau **não há resposta escrita em lugar nenhum**, e o livro pede que o mestre não invente uma.
- **Quebranto.** Cada poder dele nasce de uma limitação antiga, e a ficha diz qual. O livro separa as coisas: nem o corpo nem a mistura fizeram dele um tirano. Foi uma escolha. O desenho segue o mesmo princípio: ele usa a paleta e os traços da fada-de-ferro comum (pele malva, aro rebitado, barba roxa, asas lilás), e as duas caras são uma máscara, não o corpo. "A 3ª" foi lido como a terceira princesa da Corte de Prata, que é também a terceira das cinco cortes.
- **A Paciente do Quarto 7.** A afeição do filhote é uma conta secreta com cinco critérios de desempate, e o último sempre decide. Quem não ganha o grimório também leva algo, pra ninguém sair de uma aventura de resgate com a sensação de ter perdido.

**Dificuldade medida.** No simulador, com um grupo que só bate, as gárgulas dão 99% de vitória, o último andar dá 37%, e Quebranto com Cromo dá perto de 0%, porque o gato cai primeiro e solta o modo berserker. O simulador ignora os poderes especiais e o cansaço entre um combate e outro, então a mesa real deve sofrer mais do que esses números mostram.

## 22. Diagramação: cada verbete é uma caixa fechada

Na versão anterior, o texto corria em duas colunas e a figura flutuava à direita. Entre um povo e outro não havia fronteira, e a figura de um caía ao lado do texto do vizinho. Agora:

- **Nome em cima, figura à esquerda, texto à direita**, com uma linha fina separando do próximo. O verbete não quebra de uma página pra outra.
- **Página "Quem é quem"** no Livro do Mundo, com os 21 povos e o nome embaixo de cada figura. As linhagens que têm desenho também ganharam legenda.
- **Híbridos em grade**, sempre com o nome e os dois povos da mistura.
- **Bestiário por nível de desafio**, com a variante recuada embaixo da espécie dela.
- **Índice em dois níveis com número de página.** O gerador imprime cada livro duas vezes: na primeira descobre as páginas, na segunda escreve o índice, e depois confere os dois.
- **Capítulo grande abre página nova.** Os livros ficaram mais longos por isso. A troca vale: num livro de consulta, achar importa mais do que economizar folha.

## 23. O Enjeitado virou uma história em atos

A primeira versão era uma ficha de chefe com uma conversa na frente. Agora são duas sessões: boatos, bosque, porta, jantar em três pratos, lista, luta em fases e cinco finais. O que guiou a escrita:

- **Ele é gentil de verdade.** O anfitrião não ameaça ninguém e não mente nenhuma vez. O medo vem de frases verdadeiras com dois fundos, e a mesa é que faz a soma.
- **Todo mundo age no jantar.** Cada prato tem uma pergunta e uma rodada de ações, pra cena não virar monólogo do mestre. O que se faz ali muda números na luta.
- **Quatro formas, um rosto.** Anfitrião, mascarado, sem máscara e irado. Quando a máscara cai, o rosto é o de quem serviu a sopa.
- **Cromo é a pista viva.** Quebranto nunca teve nome, mas deu um ao gato. Quem perceber isso achou a fraqueza dele. As partes da fera vêm dos andares de *Abaixo da Raiz*, onde ele foi costurado.
- **Cromo morre de verdade, com um sim.** Na primeira versão ele desmaiava com 0 de Vida. Agora o mestre pergunta "você quer matar o gato?" no golpe que o derrubaria, até em golpe em área: com um sim ele morre na forma em que estiver, com um não fica com 1 de Vida e segue lutando. Assim a morte é fácil, mas nunca por acidente, e o modo berserker é sempre consequência de uma escolha. O aviso à mesa vem da ficção: Quebranto se distrai olhando pro gato. O Pacto da Mesa cita o tema antes de começar.

**O berserker foi corrigido pela simulação.** Na primeira regra, matar o gato com Quebranto já ferido dava 87% de vitória: era um atalho, e o livro dizia o contrário. Agora ele recupera metade da Vida, que é a que tinha emprestado ao gato, e a chance cai pra 30% mesmo se ele estiver com um quarto da Vida. O caminho bom é outro: tirar Cromo da luta sem matar e dar um nome a Quebranto chega perto de 60%.

*A Paciente do Quarto 7* e *Abaixo da Raiz* seguiram a mesma ideia: falas por situação, ações com teste e efeito, e uma cena em cada patamar da descida.

## 24. O grimório

A primeira arte era um caderno verde com um panda na capa. A nova é um tomo de casca e bronze, abraçado por raízes vivas, com galhada, cogumelos acesos e uma árvore com um olho dentro de um anel de runas. A pata do panda ficou só no fecho.

## 25. Fugir de Quebranto tem preço

Antes, fugir terminava numa frase: "o relógio anda". Agora são três rotas, contadas em campanhas, e cada uma leva a um jogo próprio em [`12_Tres_Futuros`](../12_Tres_Futuros/README.md).

- **Duas perguntas decidem a rota:** houve luta? Cromo morreu? Assim o mestre não precisa escolher um castigo.
- **Uma campanha vale mais ou menos um ano** [PREMISSA]. O pedido conta o tempo em campanhas, e o mundo precisa de datas.
- **As Garras Demoníacas só aparecem se o grupo lutar e fugir.** Elas não entram na luta do casebre nem na simulação dela: ele facilitou, e o livro diz isso.
- **Quebranto só sobrevive na rota do Abismo.** Nas outras duas ele morre: em batalha, na do Vinho; na última noite da guerra, junto com Cromo, na do Cemitério. A primeira versão o deixava vivo no Cemitério, e isso esvaziava o que o mundo virou.
- **Dá pra curar.** Três noites de vigília de alguém que ama a pessoa. O pedido não falava de cura; sem ela, um personagem contaminado seria só uma contagem regressiva.
- **A morte sem dado, na rota do Abismo,** foi mantida como pedida. Acrescentei uma conversa no começo da campanha e a volta como Eco no jogo seguinte.
