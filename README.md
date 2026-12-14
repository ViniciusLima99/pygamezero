# Coleta no Céu

Jogo 2D feito em Python com Pygame Zero: o herói precisa pegar as 3 moedas e chegar à área verde, desviando dos demônios que voam pela tela.

| Menu | Partida |
|---|---|
| ![Menu](docs/menu.png) | ![Partida](docs/jogo.png) |

**Stack:** Python · Pygame Zero

## Como jogar

- Setas para mover o herói
- Pegue as 3 moedas e vá até a área verde no canto inferior direito
- Cada demônio que encostar tira uma vida; com 2 toques, fim de jogo
- Espaço volta ao menu depois de ganhar ou perder

## Rodando

```bash
python -m venv .venv
source .venv/bin/activate      # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
pgzrun game.py
```

O Pygame ainda não tem versão para Python 3.14; use Python 3.12 ou 3.13.

## Como funciona

- **Animação por quadros:** o herói alterna entre os sprites parado (5 quadros) e correndo (8 quadros) conforme se move; os inimigos têm 4 quadros de voo.
- **Movimento dos inimigos:** velocidade aleatória que muda de vez em quando e rebate nas bordas da tela.
- **Colisão:** distância entre os centros (círculo), mais justa do que o retângulo dos sprites, que tem muita área transparente.
- **Início justo:** os inimigos nascem a pelo menos 150 pixels do herói.
- **Menu:** iniciar, ligar ou desligar a música e sair, com sons de moeda e de dano gerados pelo próprio Pygame Zero.
