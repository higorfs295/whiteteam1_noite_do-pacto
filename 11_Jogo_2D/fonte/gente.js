// Quem dá pra jogar, quem mora na cidade, o que cada um pede e como a história anda.
export const GENTE = {
  corvina: { nome: 'Corvina Vael', titulo: 'Capitã do Espinho', povo: 'fada', cor: '#ff4b5c', vida: 90, tinta: 60, vel: 1.12, dano: 1.1, mina: 1, def: 0, kit: ['lamina_caco', 'besta_bolso'],
    hab: 'Golpe na fresta', habd: 'Atravessa até três blocos de parede e fere quem estiver no caminho.', espera: 5, passiva: 'Plana longe. Ferro queima.' },
  doc: { nome: 'Tobias "Doc" Ferraz', titulo: 'Perito do Espinho', povo: 'humano', cor: '#ff8a5c', vida: 115, tinta: 40, vel: .96, dano: 1, mina: 1, def: 3, kit: ['bastao_ferro', 'revolver_rolha'],
    hab: 'Anel de ferro', habd: 'Onda que apaga magia, empurra e machuca, mais ainda se for coisa de fada.', espera: 10, passiva: 'Vê a vida e a fraqueza de todo monstro. Defesa +3.' },
  lirio: { nome: 'Lírio Maré', titulo: 'Vigia da Maré', povo: 'trocado', cor: '#5aa9ff', vida: 95, tinta: 60, vel: 1.05, dano: 1, mina: 1, def: 0, kit: ['funda_plasma', 'lamina_caco'], tiro: 1.2,
    hab: 'Turno da madrugada', habd: 'Por 12 segundos, enxerga minério, baú e monstro através da parede.', espera: 25, passiva: 'Tiro +20%. Plana um pouco. Ferro só incomoda.' },
  ivone: { nome: 'Dona Ivone Arraial', titulo: 'Mestre das bombas', povo: 'humano', cor: '#f0b44c', vida: 120, tinta: 40, vel: .92, dano: 1, mina: 1.45, def: 2, kit: ['chave_cano'],
    hab: 'Ouvir a parede', habd: 'Por 8 segundos, cada batida quebra um quadrado de 3 por 3.', espera: 28, passiva: 'Minera 45% mais rápido. Defesa +2.' },
  ysolde: { nome: 'Ysolde de Prata', titulo: 'Juíza da Noite', povo: 'fada', cor: '#eef2fa', vida: 80, tinta: 120, vel: 1, dano: 1, mina: .9, def: 0, kit: ['pena_prata', 'caderno_pesado'], magia: 1.25,
    hab: 'PAUSA', habd: 'Todos os monstros param por 4 segundos. Chefe para por 2.', espera: 22, passiva: 'Cláusula +25%. Tinta 120. Plana longe. Ferro queima.' },
  bene: { nome: 'Benedito "Bené" Takeda', titulo: 'Escriba de Prata', povo: 'humano', cor: '#b28dff', vida: 100, tinta: 70, vel: .98, dano: 1, mina: 1, def: 1, kit: ['caderno_pesado', 'besta_bolso'], sorte: 1.6,
    hab: 'Está anotado', habd: 'Volta pro lugar e pra vida de cinco segundos atrás.', espera: 18, passiva: 'Monstro solta 60% mais coisa. Seu Tião dá desconto.' },
};
export const RETRATO = { corvina: 'sp_corvina', doc: 'sp_doc', lirio: 'sp_lirio', ivone: 'sp_ivone', ysolde: 'sp_ysolde', bene: 'sp_bene' };

// Falas por fase: 0 começo, 1 depois da bomba, 2 depois da Mãe-Espinho, 3 depois do Leviatã, 4 depois do fim
export const FALAS = {
  corvina: [['Verde demais, essa noite.', 'Você quer entrar numa parede? Descobre onde ela se acha forte. É lá que ninguém olha.', 'A Baixa-Maré? Já fui. Uma vez. Não era passeio.'], ['Então a bomba canta sozinha. Eu sussurrei uma ordem pra ela, sabia? Só não lembro de ter pensado na ordem.'], ['Ela contou sobre um cargo sem dono. Tem uma casa que me chama pelo nome que eu vendi. Juntei as duas coisas agora.'], ['Se eu demorar pra falar com o Lírio é porque a frase precisa ser verdadeira. Tenho treinado.'], ['Contei. Ele ficou quieto um tempão. Depois me deu caldo.']],
  doc: [['Documentou? Se não tá no papel, não aconteceu.', 'Tem folha faltando num laudo meu. Assinei assim mesmo. Faz catorze anos que essa frase não me deixa dormir.', 'Antes de bater, pergunta o que ele prometeu.'], ['Válvula-mestra. Data de 313. Alguém guardou isso muito bem pra quem não queria que achassem.'], ['Uma mentira escrita só com verdade. Nunca peguei um laudo desses.'], ['Vou achar as folhas de 398. Você já deve ter percebido de quem é a letra.'], ['Laudo encerrado. Com todas as folhas.']],
  lirio: [['A tela tá verde. Quando tudo tá verde eu olho de novo.', 'Minha avó faz o melhor caldo da cidade. Ela não é minha avó. É, sim, mas é uma história comprida.', 'A Corvina me tirou de um elevador quando eu tinha nove anos. Devo uma a ela.'], ['Eu vi a pressão cair no painel um segundo antes. Um segundo dá tempo, sabia?'], ['O Espinhal parou de sussurrar. Agora ele só respira.'], ['Quem me trocou no berço fala por gelo. Acho que queriam ter alguém aqui fora.'], ['Ela me contou do apagão. Não tô bravo. Tô pensando.']],
  ivone: [['Meu filho, se você ouvir o cano cantar, não canta junto.', 'Tem uma casa de bombas embaixo da casa de bombas. Entra pelo bueiro da praça e vai descendo. Não falei nada.', 'Come alguma coisa. Depois a gente vê o fim do mundo.'], ['Eu conhecia essa música. Minha mãe cantava lavando roupa. Agora me diz quem ensinou pra ela.'], ['Cinco selos na placa, e só três cortes. Conta de criança, e ninguém fez.'], ['O poço não puxa água pra cima. Ele empurra. Quarenta anos em cima disso e eu avisei tarde.'], ['Amanhã tem plantão. O mundo continua, a bomba também.']],
  ysolde: [['Regras lidas em voz alta. Ninguém ataca fora do Véu. Quem disser Ferro para a noite inteira.', 'Você ia me perguntar uma coisa. Quase perguntou. Tente de novo outra hora.', 'Eu inventei esta Noite. Nunca disse que era só um exercício. Também nunca me perguntaram.'], ['Então você ouviu. É o texto da Primeira Cláusula. Faltam duas linhas.'], ['Fui eu que julguei aquele caso. Era verdadeiro em cada palavra. Errei por acreditar em cada palavra.'], ['Noventa e nove anos e uma noite. Esta noite. Desculpe por não ter assustado ninguém.'], ['Está registrado.']],
  bene: [['E o que você acha?', 'Tem uma linha no livro de prata com letra que não é de ninguém daqui. Igualzinha à minha.', 'Marquei três coisas pra agora. Ajudei nas três. Cheguei atrasado nas três.'], ['Copiei a música em partitura. A última nota fica aberta, como pergunta.'], ['Um cargo inventado pra assinar uma vez. Ninguém cancelou. Coitado.'], ['Ele aprendeu a escrever lendo os meus registros. Todas as noites. Isso me deixa triste de um jeito novo.'], ['Deixei uma cadeira vazia na mesa. Nunca se sabe.']],
  tiao: [['Sem pressa. Quer ver o que eu trouxe no barco?', 'Compro qualquer coisa que tenha saído de promessa quebrada. Colecionador é um povo estranho.'], ['Fala-se de você no porto. Bem, em geral.'], ['A mata tá deixando passar gente. Cobrei frete em dobro só por costume.'], ['O mar parou de atrasar o reflexo. Dá até pra fazer a barba.'], ['Vai querer alguma coisa? É por conta. Mentira, não é.']],
};
export const PEDIDOS = {
  corvina: { pede: ['s_espinheiro', 4], da: [['luvas_couro', 1], ['gotas', 80]], antes: 'Quatro espinhos longos. Não pergunte pra quê e eu não vou precisar desviar da resposta.', depois: 'Eram pra costurar uma asa. Não a minha. Fica com as luvas.' },
  doc: { pede: ['s_cobrador', 3], da: [['kit', 3], ['gotas', 80]], antes: 'Me traz três boletos vencidos. Quero comparar a assinatura de quem cobra.', depois: 'A mesma letra nos três. E nenhuma delas tem nome. Toma, isso aqui é pra quando doer.' },
  lirio: { pede: ['s_pixel', 5], da: [['lente', 1], ['gotas', 60]], antes: 'Preciso de cinco cacos de tela. Tô montando um painel que não mente.', depois: 'Ele mostrou uma luz vermelha. Fiquei feliz. Fica com a minha lente antiga.' },
  ivone: { pede: ['s_rato', 6], da: [['lanterna_mina', 1], ['gotas', 60]], antes: 'Os ratos levaram a fibra da bomba quatro. Me traz seis pedaços que eu emendo.', depois: 'Ficou bom. Ficou feio, mas ficou bom. Leva a lanterna, lá embaixo é escuro.' },
  ysolde: { pede: ['s_recibo', 3], da: [['frasco_tinta', 6], ['pagina', 2]], antes: 'Três recibos em chamas. São dívidas que alguém disse que acertaria depois.', depois: 'Acertadas. Você leu os nomes antes de me entregar? Eu também não.' },
  bene: { pede: ['s_cogumelo', 3], da: [['coracao', 2], ['gotas', 60]], antes: 'O pessoal do Bosque de Baixo lembra de tudo. Três esporos salgados e eu descubro de quem é aquela letra.', depois: 'Eles lembram de alguém sem rosto pedindo um nome emprestado. Quinhentos anos pedindo. Toma, isso faz bem.' },
};
// O caminho principal. `ok` recebe o jogo e diz se já foi.
export const CAMINHO = [
  ['Junte 10 tábuas e monte uma bancada', 'Os três postes da praça dão nove, e ninguém está olhando. A décima está nas palafitas da Baixa-Maré, a oeste. Depois abra a mochila (E).', j => j.marcos.bancada],
  ['Construa uma forja e derreta cobre', 'Pedra e minério ficam nas cavernas. A forja precisa de 20 pedras.', j => j.marcos.barra_cobre],
  ['Monte a chave de cobre', 'Ela quebra ferro e vidro-néon.', j => j.marcos.chave_cobre],
  ['Desça pela casa de bombas velha e cale a bomba sete', 'O bueiro da praça leva às galerias. Leve a Partitura, feita na forja.', j => j.chefes.bomba],
  ['Monte uma mesa de cartório', 'Pede 5 barras de ferro. Fada pode usar vidro-néon em quase tudo, mas aqui vai ferro.', j => j.marcos.cartorio],
  ['Faça a pergunta certa à Mãe-Espinho', 'A clareira fica no meio do Espinhal. Vá preparado.', j => j.chefes.rainha],
  ['Solte o Leviatã no fundo da Fossa', 'Mar de Vidro, a oeste. Um botijão ajuda muito.', j => j.chefes.leviata],
  ['Quebre a barreira do poço e chegue à mesa das cinco cadeiras', 'A chave de prata abre a Pedra da Brasa. Leve a Convocação.', j => j.chefes.tabeliao],
];
export const FINAIS = {
  renovar: { nome: 'Renovar', texto: 'Você assina. Noventa e nove anos e uma noite, com o seu nome verdadeiro, dado de graça.', fim: 'A água continua correndo. Toda madrugada, por volta das três, a bomba sete canta o seu nome, e a cidade dorme melhor sem saber por quê.' },
  reescrever: { nome: 'Reescrever', texto: 'As cinco cadeiras se ocupam: três cortes, um cinzarro e um eco. Escreva você a Primeira Cláusula.', fim: 'A tinta aceita. Lá em cima, uma fada diz uma frase falsa pela primeira vez, ri, e tapa a boca.', pede: 'A partir de hoje, toda promessa…' },
  vencer: { nome: 'Deixar vencer', texto: 'Ninguém assina. A noite passa.', fim: 'Os monstros se deitam e não levantam. De manhã, cada pessoa de Arrebol descobre que pode ir embora. Quase todo mundo fica, e agora é porque quer.' },
  nome: { nome: 'Dar um nome a ele', texto: 'Você põe o envelope na mesa. Não pede nada. Ele procura o campo do formulário pra isso e não acha.', fim: 'Ele lê o nome em voz baixa, muitas vezes. Depois pergunta como se escreve "obrigado".', pede: 'O nome que vocês escolheram' },
};
