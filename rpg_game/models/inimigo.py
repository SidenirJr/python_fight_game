"""
Classe Inimigo
"""
from .personagem import Personagem


class Inimigo(Personagem):
    """Classe do inimigo controlado pelo computador"""

    def __init__(self, nome: str, vida: int, nivel: int, tipo: str):
        super().__init__(nome, vida, nivel)
        self.tipo = tipo
        self.congelado = False
        self.dano_min = 0
        self.dano_max = 0

    def congelar(self) -> None:
        """Congela o inimigo (perderá o próximo turno)"""
        self.congelado = True

    def esta_congelado(self) -> bool:
        """Verifica se o inimigo está congelado"""
        return self.congelado

    def descongelar(self) -> None:
        """Remove o efeito de congelamento"""
        self.congelado = False

    def configurar_dano(self, dano_min: int, dano_max: int) -> None:
        """Configura os valores de dano do inimigo"""
        self.dano_min = dano_min
        self.dano_max = dano_max