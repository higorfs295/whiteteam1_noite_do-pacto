# Decisões do jogo

O que foi escolhido, por quê, e o que se perdeu com a escolha.

## Ferramentas

**Motor próprio em JavaScript, sem Godot, Unity ou Phaser.** O jogo precisava abrir como o resto do repositório: dois cliques, sem instalar, sem internet, no notebook de qualquer pessoa da equipe. Godot e Unity exportam pra web, mas geram vários arquivos que o navegador não abre direto do disco. Phaser funcionaria, só que o difícil deste gênero (mundo de blocos, luz por bloco, água) teria que ser escrito de qualquer jeito. Custo: não há editor visual, e quem for mexer precisa ler código.

**Canvas 2D, sem WebGL.** A tela é desenhada pequena e ampliada em número inteiro, então o pixel sai nítido e o trabalho por quadro é pouco. No computador de teste, 60 quadros por segundo. Em telas pequenas a ampliação é de 1,67, pra caber mundo suficiente, e alguns pixels saem desiguais.

**esbuild como única dependência.** Junta código, imagens e fontes num HTML de 371 KB. Só é preciso pra recompilar.

**Interface em HTML sobre o canvas.** Texto nítido, acentos, rolagem, foco de teclado e leitor de tela vêm prontos.

## Mundo

**O mapa virou uma linha.** O mundo de `09_Universo_Expandido` é visto de cima; este é de lado. As regiões foram postas em ordem de oeste pra leste, com a cidade no meio, porque é onde a história começa. As terras das fadas são o Espinhal, o Mar de Vidro e o Planalto de Prata, no mesmo mundo, sem portal.

**900 por 280 blocos.** Bem menor que um mundo pequeno de Terraria. Dá pra atravessar em minutos, gerar em cerca de um décimo de segundo e guardar no navegador.

**A gravação guarda só o que você mudou.** O mundo é refeito pela semente e as diferenças entram por cima. Consequência importante: **mudar `mundo.js` estraga partidas antigas.** Ao mexer ali, aumente `VERSAO` em `jogo.js`; o jogo recusa o arquivo velho com um aviso, em vez de abrir um mundo torto.

**O Núcleo é fechado por uma barreira** que só a última ferramenta quebra. Minério dentro dela furava a regra, um teste pegou, e o minério saiu.

## Regras

**Fraqueza virou elemento.** No RPG, a fraqueza de um monstro é uma frase ("barulho agudo", "alguém cumprir a promessa"). Num jogo de ação isso precisa ser algo que se segura na mão, então cada frase foi ligada a um elemento: ferro, fogo, som, luz e assim por diante. O bestiário mostra as duas coisas.

**Arma de tiro não gasta munição.** Contar flecha seria mais uma coisa pra gerenciar sem acrescentar à história. O limite é a cadência. Cláusula gasta Tinta, como no RPG.

**Ferro queima Corvina e Ysolde.** Vem da história e muda a rota delas: precisam de luva ou de outro material. Lírio se incomoda menos, por causa dos anos na cidade.

**Morrer custa gotas, não itens.** Perder a mochila afasta quem nunca jogou o gênero, e boa parte do público do projeto é esse.

**"Ferro!" é a pausa.** É a palavra de segurança da mesa de RPG, com o mesmo sentido.

**Os personagens não jogados viram vizinhos.** Assim a história aparece em qualquer escolha, e os cinco pedidos levam ao final sem luta.

## História

- **Quatro finais.** Renovar, reescrever e deixar vencer já estavam no universo expandido. *Dar um nome* é o caminho do Tabelião Oco, que não tem um.
- **O tempo foi esticado.** Na história o contrato vence numa noite; aqui os dias passam até você chegar à mesa. É licença de jogo e não muda o cânone.
- **Nada do Valorant.** Nem nomes, nem sprites: a política da Riot não permite usar a propriedade dela em jogo de fã, como já registra o aviso da pasta 08. A logo da UrutauSec também ficou de fora.

## Arte e som

**Sprites da pasta 09, blocos e ícones por código.** Os 55 monstros e as folhas de andar já existiam em pixel art. Blocos, paredes e os ícones dos itens são desenhados por funções ao abrir, com quatro variações por bloco pra parede não parecer carimbo. Fica consistente e leve, com menos personalidade do que um artista daria.

**Som sintetizado.** Efeitos e música são gerados na hora, sem arquivo e sem licença de terceiros. A melodia é a "Cláusula", a mesma música da história.

**Silkscreen nos títulos, Pixelify só no nome do jogo e nas promessas.** Em Pixelify, "55" se lê "SS" e "C" parece "G".
