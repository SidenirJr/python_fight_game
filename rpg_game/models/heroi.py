"""
Classe Heroi
"""
from .personagem import Personagem


class Heroi(Personagem):
    """Classe do herói controlado pelo jogador"""

    def __init__(self, nome: str, vida: int, nivel: int):
        super().__init__(nome, vida, nivel)

        # Sistema de cooldowns dos ataques especiais
        self.cooldowns = {
            'bola_fogo': 0,
            'super_forca': 0,
            'congelar': 0
        }

        # Sistema de buffs ativos
        self.buffs = {
            'queimando': 0,  # Turnos restantes do efeito
            'queimando_dano': 0,  # Dano extra por turno
            'super_forca': False  # Se está com super força ativa
        }

    def reduzir_cooldowns(self) -> None:
        """Reduz o contador de cooldown de todos os ataques especiais"""
        for ataque in self.cooldowns:
            if self.cooldowns[ataque] > 0:
                self.cooldowns[ataque] -= 1

    def pode_usar_especial(self, ataque: str) -> bool:
        """Verifica se o ataque especial está disponível"""
        return self.cooldowns.get(ataque, 1) == 0

    def ativar_cooldown(self, ataque: str, duracao: int) -> None:
        """Ativa o cooldown de um ataque especial"""
        self.cooldowns[ataque] = duracao

    def aplicar_buff_queimando(self, dano: int, turnos: int) -> None:
        """Aplica o buff de queimadura (Bola de Fogo)"""
        self.buffs['queimando'] = turnos
        self.buffs['queimando_dano'] = dano

    def ativar_super_forca(self) -> None:
        """Ativa o buff de super força"""
        self.buffs['super_forca'] = True

    def desativar_super_forca(self) -> None:
        """Desativa o buff de super força"""
        self.buffs['super_forca'] = False

    def processar_buffs(self) -> None:
        """Processa e reduz a duração dos buffs ativos"""
        # Reduzir turnos de queimadura
        if self.buffs['queimando'] > 0:
            self.buffs['queimando'] -= 1
            if self.buffs['queimando'] == 0:
                self.buffs['queimando_dano'] = 0

    def obter_dano_queimando(self) -> int:
        """Retorna o dano extra de queimadura, se houver"""
        if self.buffs['queimando'] > 0:
            return self.buffs['queimando_dano']
        return 0

    def tem_super_forca(self) -> bool:
        """Verifica se está com super força ativa"""
        return self.buffs['super_forca']