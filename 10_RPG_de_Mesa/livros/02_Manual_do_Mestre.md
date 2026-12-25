<!-- Gerado por ferramentas/gerar_livros.py. Edite livros/fonte/ ou dados/, não este arquivo. -->

# Manual do Mestre

> *A White Team não joga. Mas é ela quem faz a noite valer.*

> **Contém segredos do mundo.** Se você vai jogar na mesa de outra pessoa, pare aqui.

## 1. O seu trabalho

Você é a Corte de Prata da mesa. Isso quer dizer três coisas:

1. **Diga a verdade sobre o mundo.** Quando alguém procurar no lugar certo, entregue a informação. Mistério bom é o que os jogadores resolvem, não o que o dado esconde.
2. **Escreva regra sem brecha, e admita quando houver.** Decidiu algo na hora? Decidiu pra todo mundo, inclusive pros monstros, até o fim da sessão.
3. **Cuide da sala.** Se o jogo desandou, badale a PAUSA. Conversa de cinco minutos resolve mais do que regra.

Os defeitos das personagens também são avisos pra quem mestra: não seja a Ysolde, que trava quando algo sai do escrito, nem o Bené, que se atrasa porque quer ajudar todo mundo.

## 2. Antes da primeira sessão: o Pacto da Mesa

Leiam em voz alta, juntos, a folha **Pacto da Mesa** (`mesa/Folhas_de_Apoio.pdf`). Ela combina horário, tom, assuntos que ficam fora e assuntos que acontecem fora de cena.

**"Ferro!"** funciona como na história: qualquer pessoa diz, a cena para, e ninguém precisa explicar. Avance, corte ou mude. É de longe a regra mais importante do livro.

Depois façam as fichas e respondam em grupo:

- Por que vocês confiam uns nos outros o bastante pra dividir um elevador?
- Quem aqui deve a quem?
- Qual promessa quebrada cada um viu de perto?

## 3. Como preparar uma sessão

Prepare **situações**, não roteiros. Uma sessão de três horas pede:

- **uma abertura** já em movimento;
- **três lugares** com alguém que quer alguma coisa em cada um;
- **uma complicação** que chega sozinha se ninguém fizer nada;
- **uma promessa quebrada** no centro de tudo.

Escreva a promessa primeiro. "Amanhã eu conserto" já dá uma vizinhança sem luz, um eletricista culpado e um ninho de Ratos de Fibra.

### O relógio

Desenhe seis badaladas. Cada vez que o grupo demora, falha feio ou faz barulho, risque uma. Na sexta, a complicação chega. Deixe o relógio à vista: jogador que vê o tempo passar decide melhor.

## 4. Decidir na hora

| Situação | O que fazer |
|---|---|
| Não sei a CD | 13. Se for pra dar medo, 16 |
| Falharam no teste que destrava a história | Conseguem, com um custo: tempo, barulho, dívida |
| Discutem uma regra há dois minutos | Decida, anote, confira depois da sessão |
| O plano é absurdo e lindo | Jogada Boa |
| O plano é absurdo e só absurdo | Pergunte o que esperam que aconteça. Quase sempre há um mal-entendido |
| Alguém está calado | Dê a cena seguinte a essa pessoa, com uma pergunta fácil |
| Uma fada precisa dizer algo falso | Ela não diz. Cale, desvie ou responda outra pergunta |

### Suas Brechas

Você começa a sessão com 1 por jogador e ganha 1 a cada 1 natural da mesa. Gaste pra um inimigo rolar de novo, pra um reforço aparecer ou pra uma brecha de contrato surgir. **Toda Brecha sua usada contra um jogador vira dele.**

## 5. Montar combates

Some o ND dos monstros e compare com o grupo. A tabela é pra **quatro personagens**; com três, use 3/4 do valor, com cinco, 5/4.

| Encontro | Soma de ND | Como costuma ser |
|---|---|---|
| **Leve** | nível × 2 | Gasta um pouco de Tinta |
| **Justo** | nível × 3 | Alguém se assusta; às vezes alguém cai |
| **Duro** | nível × 4 | Pode dar errado. Deixe uma saída |
| **Cruel** | nível × 5 | Provável derrota no braço. Só com aviso |

Nenhum monstro sozinho deve passar do nível do grupo + 2, a não ser chefe.

**De onde vêm esses números.** O script `ferramentas/simular.py` roda dois mil combates de cada tipo com um grupo que só bate e concentra golpes, sem cláusula nem plano. É um modelo simples e não substitui teste em mesa, que **ainda não foi feito**. Repare que o **nível 3 sofre mais que os vizinhos**, porque os personagens só ganham o segundo dado de dano no 5: ali, trate "duro" como "cruel".

| Nível | Encontro | Soma de ND | Vitória | Rodadas | Vida que sobra | Caídos |
|---|---|---|---|---|---|---|
| 1 | leve | 2 (2) | 100% | 2.2 | 91% | 0.1 |
| 1 | justo | 3 (3) | 100% | 3.1 | 85% | 0.1 |
| 1 | duro | 4 (4) | 97% | 4.3 | 70% | 0.5 |
| 1 | cruel | 5 (5) | 77% | 5.7 | 43% | 1.5 |
| 3 | leve | 6 (2) | 100% | 3.5 | 83% | 0.1 |
| 3 | justo | 9 (3) | 94% | 6.6 | 54% | 0.8 |
| 3 | duro | 12 (4) | 36% | 8.5 | 13% | 3.0 |
| 3 | cruel | 15 (5) | 4% | 6.4 | 1% | 3.9 |
| 5 | leve | 10 (2) | 100% | 3.4 | 84% | 0.1 |
| 5 | justo | 15 (3) | 99% | 5.0 | 68% | 0.3 |
| 5 | duro | 20 (4) | 85% | 6.8 | 43% | 1.2 |
| 5 | cruel | 25 (5) | 39% | 7.4 | 15% | 2.8 |
| 7 | leve | 14 (2) | 100% | 3.9 | 77% | 0.1 |
| 7 | justo | 21 (3) | 90% | 7.1 | 47% | 0.9 |
| 7 | duro | 28 (4) | 56% | 8.2 | 21% | 2.3 |
| 7 | cruel | 35 (5) | 8% | 6.2 | 2% | 3.8 |
| 9 | leve | 18 (2) | 100% | 4.0 | 77% | 0.1 |
| 9 | justo | 27 (3) | 96% | 5.8 | 57% | 0.6 |
| 9 | duro | 36 (4) | 62% | 7.6 | 26% | 2.0 |
| 9 | cruel | 45 (5) | 18% | 6.4 | 6% | 3.4 |
| 3 | chefe: Bomba | 4 (1) | 71% | 7.7 | 30% | 1.8 |
| 6 | chefe: Mãe-Espinho | 7 (1) | 84% | 6.7 | 37% | 1.3 |
| 8 | chefe: Leviatã | 9 (1) | 73% | 7.3 | 27% | 1.8 |
| 10 | chefe: Tabelião | 12 (1) | 58% | 7.1 | 19% | 2.4 |

### Combate que não é só conta

- Todo monstro tem uma fraqueza que se descobre **conversando, observando ou lendo**. Mostre pistas dela em toda rodada.
- Monstro quer alguma coisa. Se conseguir, vai embora.
- Metade da Vida é hora de mudar a cena: o chão cede, a luz cai, ele oferece um trato.
- Cumprir a promessa que o monstro representa sempre funciona. É o jeito mais difícil e o melhor.

## 6. Criar monstros

1. Escreva **a frase** que alguém disse e não cumpriu.
2. Dê corpo a ela com coisas de Arrebol: cabo, papel, água, ferro, luz.
3. Escolha **ND** e **papel** e copie os números.
4. Invente **uma habilidade** que faça o grupo mudar de plano e **uma fraqueza** ligada à frase.
5. Mutante? +1 a +3 de ND, cor nova e uma regra quebrada.

**Números por ND**

| ND | Vida | Defesa | Ataque | Dano (média) | CD |
|---|---|---|---|---|---|
| **1** | 14 | 12 | +3 | 1d6+1 (4,5) | 12 |
| **2** | 22 | 12 | +3 | 1d8+2 (6,5) | 13 |
| **3** | 30 | 13 | +4 | 2d6+1 (8) | 13 |
| **4** | 38 | 13 | +4 | 2d6+3 (10) | 14 |
| **5** | 46 | 14 | +5 | 2d8+3 (12) | 14 |
| **6** | 54 | 14 | +5 | 3d6+3 (13,5) | 15 |
| **7** | 62 | 15 | +6 | 3d6+5 (15,5) | 15 |
| **8** | 70 | 15 | +6 | 3d8+4 (17,5) | 16 |
| **9** | 78 | 16 | +7 | 4d6+5 (19) | 16 |
| **10** | 86 | 16 | +7 | 4d8+3 (21) | 17 |
| **11** | 94 | 17 | +8 | 4d8+5 (23) | 17 |
| **12** | 102 | 17 | +8 | 5d8+4 (26,5) | 18 |

**Ajuste pelo papel**

| Papel | Vida | Defesa | Ataque | Dano | Anda | Como joga |
|---|---|---|---|---|---|---|
| **Bruto** | ×1,25 | -1 | · | um degrau acima | 9 m | Aguenta muito e bate forte. Fácil de acertar. |
| **Ágil** | ×0,8 | +2 | +1 | · | 15 m | Difícil de acertar, cai rápido. |
| **Atirador** | ×0,8 | · | +1 | · | 9 m | Ataca de longe, a até 18 m. |
| **Conjurador** | ×0,75 | · | +1 | · | 9 m | Atrapalha mais do que machuca. Vem primeiro na lista de alvos. |
| **Enxame** | ×0,8 | +1 | · | · | 9 m | Com metade da Vida, causa metade do dano. |
| **Guardião** | ×1,1 | +2 | · | um degrau abaixo | 6 m | Protege os outros e ocupa espaço. |
| **Chefe** | ×2,7 | +1 | +1 | · | 9 m | Age duas vezes por rodada: no próprio turno e no fim da rodada. |

## 7. Recompensas

- **Gotas:** cerca de 20 × nível por pessoa a cada sessão com trabalho pago.
- **Saque de monstro:** vale 10 × ND gotas pra quem souber vender, ou uma melhoria improvisada pra quem tiver Ofício.
- **Dívidas a favor:** a melhor recompensa. Um capitão que deve ao grupo vale mais do que uma espada.
- **Respostas:** entregue um pedaço de um segredo por sessão. O mundo tem de sobra.
- **Nível:** a cada duas ou três sessões, no fim de um capítulo.

### Dez objetos com história

| Objeto | O que é | O que faz |
|---|---|---|
| **Caderno que se atrasa** | Escreve sozinho o que aconteceu há uma hora no lugar onde está aberto. | Uma vez por sessão, pergunte o que houve ali na última hora. |
| **Chave da porta que não foi** | Abre qualquer porta que alguém prometeu consertar. | Três usos. Depois é preciso cumprir uma dessas promessas. |
| **Anel de ferro do avô do Doc** | Feio, pesado e honesto. | Uma vez por cena, cancele uma ilusão que você tocar. |
| **Lanterna de tinta** | A chama é uma frase queimando devagar. | Revela texto escondido a 6 m. Consome 1 Tinta por cena. |
| **Apito do Capataz** | Todo mundo para e olha. | Uma vez por sessão, um aliado age de novo agora. |
| **Vidro de chuva de antes de 372** | Água, só água. | Quem beber fica livre de uma condição e chora um pouco. |
| **Crachá de Ninguém** | A foto muda pra quem olha. | +3 pra entrar onde não deve; −3 pra provar quem você é. |
| **Elo do fundo** | Um elo de corrente do tamanho de um pão. | Quem o segura não pode ser movido nem derrubado. |
| **Fita da rede do leste** | Oitenta anos de gente falando de almoço. | Uma pergunta sobre o ano 330, respondida com sinceridade. |
| **Rosa de vidro** | Fecha quando alguém mente por perto. | Percebe toda mentira a 9 m. Não diz qual frase. |

## 8. Quem é quem

Os seis da Noite do Pacto podem ser personagens dos jogadores ou aparecer nas suas mãos. Se alguém joga com a Corvina, ela não aparece como coadjuvante.

#### Corvina Vael, "Espinho"

<img src="../../09_Universo_Expandido/Arte/grandes/corvina.png" alt="Corvina Vael, Espinho" align="right" height="80">

Fale rápido, sorria antes de responder e nunca minta. Se a pergunta for perigosa, elogie a roupa de quem perguntou.

- **Quer:** Recuperar o próprio nome sem admitir que se arrependeu de vendê-lo.
- **Deve:** Deve a verdade sobre o apagão a Lírio.
- **Brecha:** Ela nunca disse que não foi ela.

#### Tobias Ferraz, "Doc"

<img src="../../09_Universo_Expandido/Arte/grandes/doc.png" alt="Tobias Ferraz, Doc" align="right" height="80">

Pausas longas. Pergunta "tem isso por escrito?" até pro garçom. Por baixo, é quem mais se preocupa com os outros.

- **Quer:** Achar quem tirou as folhas do laudo de 398.
- **Deve:** Deve a Corvina o segundo emprego que teve na vida.
- **Brecha:** Ele assinou o laudo incompleto.

#### Lírio Maré

<img src="../../09_Universo_Expandido/Arte/grandes/lirio.png" alt="Lírio Maré" align="right" height="80">

Olha pra uma tela enquanto fala. Fica preciso e calmo quando o assunto é técnico e desmonta quando é pessoal.

- **Quer:** Provar que merece estar ali. Descobrir quem o trocou.
- **Deve:** Deve a vida a Corvina.
- **Brecha:** Confia mais na tela do que nas pessoas ao lado.

#### Dona Ivone Arraial

<img src="../../09_Universo_Expandido/Arte/grandes/ivone.png" alt="Dona Ivone Arraial" align="right" height="80">

Chama todo mundo de "meu filho". Dá a notícia grave no fim, depois do café, como se fosse detalhe.

- **Quer:** Descobrir de onde conhece a música da bomba sete.
- **Deve:** Ninguém. Metade da Vila das Bombas deve a ela.
- **Brecha:** Só avisa quando já está grave.

#### Ysolde de Prata

<img src="../../09_Universo_Expandido/Arte/grandes/ysolde.png" alt="Ysolde de Prata" align="right" height="80">

Frases completas, nenhuma sobrando. Se alguém errar uma palavra do Pacto, ela espera a correção em silêncio.

- **Quer:** Que alguém faça a pergunta certa.
- **Deve:** Deve uma explicação ao mundo inteiro.
- **Brecha:** Jurou não assustar ninguém, e está cumprindo.

#### Benedito "Bené" Takeda

<img src="../../09_Universo_Expandido/Arte/grandes/bene.png" alt="Benedito Bené Takeda" align="right" height="80">

Pergunta "e o que você acha?" antes de explicar. Sempre chega correndo e com um caderno a mais.

- **Quer:** Entender de quem é a outra letra no livro de prata.
- **Deve:** Deve a Lírio um pedido de desculpa por ter parado de dar aula.
- **Brecha:** Ajuda quem não devia e se atrasa por isso.

### Facções

| Facção | Quer | Oferece | Teme |
|---|---|---|---|
| Corte do Espinho | Provar que qualquer muro cai | Acesso, equipamento, mau exemplo | Ter causado algo que não pode desfazer |
| Corte da Maré | Que ninguém perceba o esforço | Proteção, água, plantão | Uma noite sem ninguém na tela |
| Corte de Prata | Que a palavra valha | Contratos, julgamento, arquivo | A pergunta certa |
| Casa Vésper | Passar na próxima auditoria | Trabalho, mapas dos túneis | Os relatórios da Dona Ivone |
| Casa Nenhures | Nomes | Qualquer coisa, à vista | Um presente |
| Sindicato da Vila das Bombas | Que parem de morrer lá embaixo | Gente, memória, caldo | Automação sem conversa |
| Povo de Baixo (miceliais) | Silêncio e umidade | Lembranças do lugar onde você pisa | Que perguntem sobre o dia da Quebra |
| Resto da Brasa | Um lugar pra ficar aceso | Coragem que beira a imprudência | Chuva |

## 9. Tabelas pra quando faltar ideia

### Por que alguém chama vocês (1d12)

| 1d12 | Gancho |
|---|---|
| 1 | Um elevador da Baixa-Maré pede socorro em código. Ele não sabe que é nomeado. |
| 2 | A avó do Lírio paga em caldo por alguém que descubra quem anda deixando berços vazios na palafita 9. |
| 3 | O sindicato da Vila das Bombas perdeu contato com o turno das três. O relógio do bairro atrasou. |
| 4 | Uma fada quer contratar gente pra dizer uma mentira no lugar dela. |
| 5 | Seu Tião precisa levar uma caixa ao Planalto de Prata e não gosta do jeito como a caixa respira. |
| 6 | Um cobrador está cobrando a dívida certa da pessoa errada, e ela tem o mesmo nome de alguém do grupo. |
| 7 | Metade dos urutaus da Viela dos Postes parou de cantar na mesma noite. |
| 8 | A Casa Nenhures devolveu um nome. Sem explicação e sem nota fiscal. |
| 9 | Um arquivista da Geada desceu a pé até a cidade e só fala com quem já esqueceu alguma coisa. |
| 10 | Vai haver um casamento entre um eco e uma pessoa viva. O cartório exige testemunha armada. |
| 11 | O Jardim Suspenso está pagando caro por água suja. Muito suja. |
| 12 | Alguém do grupo recebe um contrato assinado com a própria letra. A data é de amanhã. |

### O que acontece na rua de Nova Aurora (1d20)

| 1d20 | Na rua |
|---|---|
| 1 | Um letreiro cai e continua anunciando do chão. |
| 2 | Procissão de nomeados em festa de aniversário de um portão. Tem bolo de graxa. |
| 3 | Uma criança vende guarda-chuva furado: "é pra quem gosta". |
| 4 | Dois advogados do Espinho escalam um prédio por esporte. |
| 5 | A chuva fica verde por um minuto. Quem olha pra cima lê uma palavra. |
| 6 | Um caldo é oferecido de graça. A cozinheira só quer ouvir uma novidade. |
| 7 | Um eco pergunta que horas são há oitenta anos. |
| 8 | Apagão de quatro segundos. No escuro, alguém coloca um bilhete na sua mão. |
| 9 | Um cachorro de sucata segue o grupo e finge que não. |
| 10 | Fila enorme sem ninguém saber pra quê. O primeiro da fila é um sapo. |
| 11 | Um capivano atravessa a avenida sem pressa. O trânsito inteiro se acalma. |
| 12 | Alguém chama um de vocês por um nome que ninguém daqui deveria saber. |
| 13 | Uma poça de néon forma uma assinatura completa e depois se desfaz. |
| 14 | Um poste pisca os olhos, percebe que foi visto e volta a ser poste. |
| 15 | Um fiscal pede a licença do seu guarda-chuva. Ele está perdido, não é mau. |
| 16 | Fadas adolescentes apostam quem plana mais baixo sobre o canal. |
| 17 | Um elevador público recusa passageiros: hoje está de luto. |
| 18 | Cai papel picado do Distrito do Espinho. Colando, dá meia página de contrato. |
| 19 | O sino da Praça dá uma badalada fora de hora. Ninguém comenta. |
| 20 | Nada acontece por cinco minutos inteiros. É a coisa mais estranha do dia. |

### Encontros por lugar (1d6)

| Lugar | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **Nova Aurora** | Lodo de Néon (ND 1) | Pixel Morto (ND 1) | Vira-Lata de Cobre (ND 2) | Vendedor de senhas antigas, com uma que ainda funciona | Casal de fada e humana discutindo o contrato de aluguel | Um andaime nomeado que quer ver o mar |
| **Baixa-Maré** | Rato de Fibra (ND 1) | Lodo de Néon (ND 1) | Sapo-Cartório (ND 2) | Menino trocado que ouve o canal e traduz por uma moeda | Barqueira vende travessia e fofoca pelo mesmo preço | Reunião do processo de regularização, sessão 4.112 |
| **O Espinhal** | Lodo de Néon (ND 1) | Espinheiro Andante (ND 2) | Recibo-Fátuo (ND 2) | Grupo de caminhantes cantando pra não afirmar nada | Fada velha que podou os próprios galhos e se arrependeu | Uma placa honesta: "não é por aqui" |
| **Serra do Ferro-Velho** | Vira-Lata de Cobre (ND 2) | Mineiro Oco (ND 4) | Golem de Sucata (ND 5) | Ferrenha polindo uma lápide que é a avó dela | Feira de peças onde se paga em promessa pequena | Robô de guerra aposentado criando abelhas |
| **Deserto de Sal-Estático** | Escorpião de Sal (ND 4) | Miragem (ND 5) | Verme de Dados (ND 6) | Eco que narra o próprio almoço de 330 | Catadores de dados com um arquivo de música inédita | Um telefone tocando, sem fio, no meio do nada |
| **Geleira da Memória** | Cupim de Memória (ND 3) | Lobo de Geada (ND 4) | Arquivista Congelado (ND 6) | Cinzarro perdido, derretendo o caminho atrás de si | Guichê de imposto de lembrança, com senha | Bloco de gelo com o rosto de alguém do grupo criança |
| **Mar de Vidro** | Caranguejo-Cofre (ND 3) | Medusa de Lâmpada (ND 3) | Afogado de Contrato (ND 4) | Pescadora de reflexos | Mareanos limpando a janela de uma torre submersa | Barco sem ninguém, com a mesa posta |
| **Fossa das Marés** | Sapo-Cartório (ND 2) | Medusa de Lâmpada (ND 3) | Enguia de Alta Tensão (ND 4) | Coral de crianças mareanas, de cabeça pra baixo | Escafandrista que esqueceu de subir e gostou | Mercado de luz engarrafada |
| **Arquipélago das Âncoras** | Caranguejo-Cofre (ND 3) | Caranguejo-Cofre, em par | Caranguejo-Cofre, em bando | Leilão de um contrato que ninguém deixa ler | Capivano ensina a ancorar uma conversa | Ilha alugada por engano a dois donos |
| **Bosque de Baixo** | Morcego de Eco (ND 2) | Cogumelo Carpideiro (ND 2) | Cupim de Memória (ND 3) | O chão pede desculpa antes de vocês pisarem | Micelial jovem com medo de barulho | Velório alegre de um cogumelo de 600 anos |
| **Campos Sem Nome** | Recibo-Fátuo (ND 2) | Cobrador (ND 3) | Sem-Rosto (ND 5) | Mulher gentil que oferece a casa e não sabe se é dela | Escola onde a chamada é feita em silêncio | Placa em branco com alguém tentando lembrar |
| **Planalto de Prata** | Gárgula de Antena (ND 4) | Cupim de Memória (ND 3) | Arquivista Congelado (ND 6) | Capivano com livros no lombo e nenhum atraso | Bibliotecária procurando a página 0 | Poça de néon onde nunca choveu |
| **Os Túneis de Vésper** | Rato de Fibra (ND 1) | Goteira (ND 1) | Aranha de Cláusula (ND 3) | Turma da manutenção jogando truco numa bomba desligada | Desenho infantil na parede, com data de 313 | Uma porta quente |
| **O Núcleo e as Crateras da Brasa** | Salamandra de Brasa (ND 5) | Quebra-Jura (ND 7) | Quebra-Jura, em par | Cinzarro guardião que não vê visita há séculos | Mesa de banquete posta pra cinco cortes | Eco da Brasa pagando uma dívida que já foi perdoada |

### Nomes na ponta da língua (1d10)

| 1d10 | Feéricos | Humanos e trocados | Ferrenhos e nomeados | Mareanos e capivanos | Lugares |
|---|---|---|---|---|---|
| 1 | Aurélio Sarça | Neide Prates | Parafusina | Maré-Alta | Bar do Meio-Fio |
| 2 | Ondina Vidro | Cícero Lopes | Biela | Tainha | Pensão Boa Rescisão |
| 3 | Selene Cardo | Jurema Dias | Tico-Tico Seis | Corrente Mansa | Edifício Quase |
| 4 | Ferdinando Orvalho | Wanderley Souza | Dobradiça | Dona Isca | Beco da Rubrica |
| 5 | Lilás Contrário | Marta Onofre | Bigorna | Salmora | Oficina Três Irmãos |
| 6 | Caio Penumbra | Zé da Válvula | Solda | Espuma | Lavanderia Néon |
| 7 | Iris Senão | Rosa Kimura | Porteira | Remanso | Escadaria do Recibo |
| 8 | Tomé Geada-Fina | Ademir Paz | Manivela | Brilhante | Estação Sem Aviso |
| 9 | Violeta Aditivo | Cláudia Teles | Motor Antônio | Funda | Padaria Última Via |
| 10 | Otávio Entrelinha | Severino Brito | Rebite | Lua d'Água | Cais do Troco |

### Complicações (1d10)

| 1d10 | Complicação |
|---|---|
| 1 | Começa a chover néon do lado de dentro. |
| 2 | Alguém está fazendo o mesmo serviço, com um contrato mais bem escrito. |
| 3 | A testemunha principal é um nomeado e está em greve. |
| 4 | A Corte de Prata mandou um observador. Ele anota tudo e não ajuda. |
| 5 | O contratante não mentiu, mas também não contou. |
| 6 | Uma dívida de alguém do grupo vence hoje. |
| 7 | O caminho de volta mudou de dono. |
| 8 | O monstro é parente de alguém presente. |
| 9 | Falta energia por três minutos. Quando volta, há uma pessoa a mais. |
| 10 | Uma mariposa do Véu entrou no exercício. Agora dói de verdade. |

### Uma cláusula escondida no contrato (1d8)

| 1d8 | Letra miúda |
|---|---|
| 1 | "Até o fim do serviço": ninguém definiu qual serviço. |
| 2 | O pagamento é "em até" trinta dias. Zero também é até. |
| 3 | A palavra "todos" inclui quem ler o contrato. |
| 4 | O prazo conta em marés, e a maré está atrasando. |
| 5 | Rescisão só com a assinatura de alguém que vendeu o nome. |
| 6 | Quem recusar água durante a vigência perde a causa. |
| 7 | "Boa-fé" está escrito em letra que só trocado enxerga. |
| 8 | A última cláusula repete a primeira, com uma vírgula a menos. |

## 10. Usar em aula ou no grupo de estudos

A história nasceu pra explicar exercícios de segurança, e a mesa pode voltar a esse uso. Os papéis continuam valendo: quem ataca é Red, quem defende é Blue, quem lê o Pacto e julga é White.

| Na mesa | Pra conversar depois |
|---|---|
| O Pacto da Mesa | Regras de engajamento: escopo, horário, o que está proibido |
| "Ferro!" | Parada por mundo real |
| O painel verde da bomba sete | Interface que mostra o que o atacante quer |
| Dívida entre personagens | Conflito de interesse |
| O diário da sessão | Registro com hora, não repúdio |

Reserve quinze minutos no fim: o que vimos, o que decidimos com o que sabíamos, o que faríamos diferente. É o que a Corte de Prata faz ao amanhecer.
