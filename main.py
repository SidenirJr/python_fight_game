#!/usr/bin/env python3
"""
RPG Game - Jogo de Combate por Turnos
Ponto de entrada principal do jogo
"""

from rpg_game.core.jogo import Jogo


def main():
    """Função principal que inicia o jogo"""
    jogo = Jogo()
    jogo.executar()


if __name__ == "__main__":
    main()