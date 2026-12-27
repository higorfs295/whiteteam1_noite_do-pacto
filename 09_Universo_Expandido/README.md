# Universo expandido: Arrebol

A história da Noite do Pacto ganhou um mundo em volta: oito terras, 21 povos e os híbridos deles, um bestiário, cinco mapas, quatro séculos de cronologia e um motivo pra bomba continuar cantando depois que o exercício acabou.

Esta pasta é a **base comum** de dois projetos, desenvolvidos cada um na sua branch:

| Branch | O que é | Pasta |
|---|---|---|
| `rpg-de-mesa` | RPG de mesa completo: livros, ficha, mapas, tela de dados, aventura | `10_RPG_de_Mesa/` |
| `jogo-pixel-2d` | Jogo 2D de exploração e construção em pixel art, no navegador | `11_Jogo_2D/` |

## O que tem aqui

| Arquivo | Conteúdo |
|---|---|
| [`01_Historia_do_Mundo.md`](01_Historia_do_Mundo.md) | O mundo, as oito terras, as cinco cortes, a Quebra, a chuva e a linha do tempo |
| [`02_Povos.md`](02_Povos.md) | 21 povos inteligentes, 77 linhagens e 16 tipos de híbrido |
| [`03_Bestiario.md`](03_Bestiario.md) | 62 espécies, sendo 9 chefes, e 34 variantes e mutantes |
| [`04_Lugares.md`](04_Lugares.md) | 8 terras, 38 lugares e os 11 bairros de Nova Aurora |
| [`05_Segredos.md`](05_Segredos.md) | **Spoiler.** A verdade por trás de tudo e os finais. Só pro mestre |
| [`Mapas/`](Mapas/) | Mundo, Fundura, Cortes (mesa e mestre) e Nova Aurora, em PNG 1920 × 1080 |
| [`Arte/`](Arte/) | 154 figuras em pixel art, com folhas de animação. [Catálogo](Arte/catalogo.png). Mais 30 ícones de objetos em `Arte/achados/` e 39 figuras dos eventos secretos (**spoiler**: `catalogo_segredos.png`) |
| [`dados/`](dados/) | Os JSON de onde sai tudo |
| [`ferramentas/`](ferramentas/) | Os scripts que geram arte, mapas e documentos |
| [`DECISOES.md`](DECISOES.md) | O que foi decidido e por quê |

## Como mudar alguma coisa

Mude o JSON em `dados/` e gere de novo. Precisa de Python 3.10 ou mais novo, com Pillow e NumPy:

```bash
pip install pillow numpy
```

```bash
cd 09_Universo_Expandido/ferramentas && python3 gerar_arte.py && python3 gerar_mapas.py && python3 gerar_documentos.py
```

Pra um povo novo: entradas em `dados/povos.json` e `dados/linhagens.json` e a aparência em `POVOS`, em `ferramentas/gente.py`. Pra um monstro novo: acrescente a entrada em `dados/monstros.json` e uma função com o mesmo `id` em `ferramentas/feras.py`.

## Licença da arte

Os sprites e mapas desta pasta foram desenhados por script, do zero. As **cores** dos seis personagens vieram dos sprites da pasta 06, alguns deles derivados de Oracles 1.1 (CC BY-SA 3.0); por cautela, as folhas de `Arte/personagens/` seguem a mesma licença CC BY-SA 3.0, com os créditos do README principal. O resto acompanha a licença que a equipe definir pro conteúdo, ainda pendente.
