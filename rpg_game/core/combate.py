"""
Sistema de combate do jogo
"""
import random
from typing import Tuple
from ..models.heroi import Heroi
from ..models.inimigo import Inimigo
from ..config.constantes import HEROI_CONFIG, COOLDOWNS_CONFIG


class SistemaCombate:
    """Gerencia todas as ações de combate"""

    @staticmethod
    def ataque_normal_heroi(heroi: Heroi, inimigo: Inimigo) -> Tuple[int, str]:
        """
        Executa ataque normal do herói
        Retorna: (dano_total, mensagem)
        """
        dano = heroi.calcular_dano_base(HEROI_CONFIG['dano_min'], HEROI_CONFIG['dano_max'])

        # Aplicar super força se estiver ativa
        if heroi.tem_super_forca():
            dano *= COOLDOWNS_CONFIG['super_forca']['multiplicador']
            heroi.desativar_super_forca()
            mensagem = f"💪 {heroi.nome} atacou com SUPER FORÇA! "
        else:
            mensagem = f"⚔️  {heroi.nome} atacou! "

        # Aplicar dano de queimadura se estiver ativo
        dano_queimando = heroi.obter_dano_queimando()
        if dano_queimando > 0:
            dano += dano_queimando
            mensagem += f"(+{dano_queimando} de queimadura) "

        inimigo.receber_dano(dano)
        mensagem += f"Causou {dano} de dano!"

        return dano, mensagem

    @staticmethod
    def bola_de_fogo(heroi: Heroi, inimigo: Inimigo) -> Tuple[int, str]:
        """
        Ataque especial: Bola de Fogo
        Adiciona dano de queimadura por 2 turnos
        """
        config = COOLDOWNS_CONFIG['bola_fogo']

        # Ativar cooldown
        heroi.ativar_cooldown('bola_fogo', config['duracao'])

        # Calcular dano da bola de fogo
        dano = heroi.calcular_dano_base(HEROI_CONFIG['dano_min'], HEROI_CONFIG['dano_max'])
        dano_queimando = random.randint(config['dano_min'], config['dano_max'])

        # Aplicar buff de queimadura
        heroi.aplicar_buff_queimando(dano_queimando, config['efeito_turnos'])

        inimigo.receber_dano(dano)

        mensagem = f"🔥 {heroi.nome} lançou BOLA DE FOGO!\n"
        mensagem += f"   O inimigo está queimando! (+{dano_queimando} de dano por {config['efeito_turnos']} turnos)\n"
        mensagem += f"   Causou {dano} de dano!"

        return dano, mensagem

    @staticmethod
    def super_forca(heroi: Heroi) -> str:
        """
        Ataque especial: Super Força
        Dobra o dano do próximo ataque
        """
        config = COOLDOWNS_CONFIG['super_forca']

        # Ativar cooldown
        heroi.ativar_cooldown('super_forca', config['duracao'])

        # Ativar buff
        heroi.ativar_super_forca()

        mensagem = f"💪 {heroi.nome} ativou SUPER FORÇA!\n"
        mensagem += f"   O próximo ataque causará {config['multiplicador']}x mais dano!"

        return mensagem

    @staticmethod
    def congelar(heroi: Heroi, inimigo: Inimigo) -> Tuple[bool, str]:
        """
        Ataque especial: Congelar
        Chance de fazer o inimigo perder o turno
        Retorna: (sucesso, mensagem)
        """
        config = COOLDOWNS_CONFIG['congelar']

        # Ativar cooldown
        heroi.ativar_cooldown('congelar', config['duracao'])

        # Verificar se o congelamento foi bem-sucedido
        chance = random.randint(1, 8)
        sucesso = chance < config['chance_sucesso']

        if sucesso:
            inimigo.congelar()
            mensagem = f"❄️  {heroi.nome} usou CONGELAR!\n"
            mensagem += f"   {inimigo.nome} está congelado e perderá o próximo turno!"
        else:
            mensagem = f"❄️  {heroi.nome} tentou congelar, mas falhou!"

        return sucesso, mensagem

    @staticmethod
    def ataque_inimigo(inimigo: Inimigo, heroi: Heroi) -> Tuple[int, str]:
        """
        Executa ataque do inimigo
        Retorna: (dano, mensagem)
        """
        # Verificar se está congelado
        if inimigo.esta_congelado():
            inimigo.descongelar()
            mensagem = f"❄️  {inimigo.nome} está congelado e perdeu o turno!"
            return 0, mensagem

        # Ataque normal
        dano = inimigo.calcular_dano_base(inimigo.dano_min, inimigo.dano_max)
        heroi.receber_dano(dano)

        mensagem = f"💥 {inimigo.nome} atacou! Causou {dano} de dano!"

        return dano, mensagem