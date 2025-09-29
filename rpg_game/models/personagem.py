"""
Classe base Personagem
"""
import random


class Personagem:
    """Classe base para todos os personagens do jogo"""

    def __init__(self, nome: str, vida: int, nivel: int):
        self.nome = nome
        self.vida = vida
        self.vida_maxima = vida
        self.nivel = nivel
        self.vivo = True

    def receber_dano(self, dano: int) -> None:
        """Aplica dano ao personagem"""
        self.vida -= dano
        if self.vida <= 0:
            self.vida = 0
            self.vivo = False

    def esta_vivo(self) -> bool:
        """Verifica se o personagem está vivo"""
        return self.vivo

    def calcular_dano_base(self, dano_min: int, dano_max: int) -> int:
        """Calcula o dano base do ataque"""
        dano = random.randint(dano_min, dano_max)
        dano += self.nivel * 2
        return dano

    def __str__(self) -> str:
        return f"{self.nome} - HP: {self.vida}/{self.vida_maxima} | Nível: {self.nivel}"