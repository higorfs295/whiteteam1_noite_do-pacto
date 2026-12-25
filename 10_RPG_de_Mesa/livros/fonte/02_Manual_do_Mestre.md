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

{{SIMULACAO}}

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

{{TABELA_MONSTROS}}

## 7. Recompensas

- **Gotas:** cerca de 20 × nível por pessoa a cada sessão com trabalho pago.
- **Saque de monstro:** vale 10 × ND gotas pra quem souber vender, ou uma melhoria improvisada pra quem tiver Ofício.
- **Dívidas a favor:** a melhor recompensa. Um capitão que deve ao grupo vale mais do que uma espada.
- **Respostas:** entregue um pedaço de um segredo por sessão. O mundo tem de sobra.
- **Nível:** a cada duas ou três sessões, no fim de um capítulo.

### Dez objetos com história

{{RELIQUIAS}}

## 8. Quem é quem

Os seis da Noite do Pacto podem ser personagens dos jogadores ou aparecer nas suas mãos. Se alguém joga com a Corvina, ela não aparece como coadjuvante.

{{ELENCO}}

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

{{T_GANCHOS}}

### O que acontece na rua de Nova Aurora (1d20)

{{T_RUA}}

### Encontros por lugar (1d6)

{{T_ENCONTROS}}

### Nomes na ponta da língua (1d10)

{{T_NOMES}}

### Complicações (1d10)

{{T_COMPLICACOES}}

### Uma cláusula escondida no contrato (1d8)

{{T_CLAUSULAS}}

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
