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

O Livro do Mundo pode ir pra mão de qualquer jogador. Spoiler só existe no Manual do Mestre, no Bestiário, na aventura, na campanha e na terceira página dos mapas.
