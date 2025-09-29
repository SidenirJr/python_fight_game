"""
Classe principal do jogo
"""
import random
import time
from ..models.heroi import Heroi
from ..models.inimigo import Inimigo
from ..config.constantes import HEROI_CONFIG, INIMIGOS_CONFIG
from ..utils.display import (
    exibir_status,
    exibir_menu,
    exibir_resultado_ataque,
    exibir_vitoria,
    exibir_derrota,
    exibir_inicio_jogo,
    solicitar_nome_heroi
)
from .combate import SistemaCombate


class Jogo:
    """Gerencia o fluxo principal do jogo"""

    def __init__(self):
        self.heroi = None
        self.inimigo = None
        self.turno = 1
        self.jogo_ativo = True
        self.sistema_combate = SistemaCombate()

    def inicializar(self) -> None:
        """Inicializa o jogo criando herói e inimigo"""
        exibir_inicio_jogo()

        # Criar herói
        nome_heroi = solicitar_nome_heroi()
        self.heroi = Heroi(
            nome=nome_heroi,
            vida=HEROI_CONFIG['vida_inicial'],
            nivel=HEROI_CONFIG['nivel_inicial']
        )

        # Criar inimigo aleatório
        self._criar_inimigo_aleatorio()

        print(f"\n✨ {self.heroi.nome} está pronto para a batalha!")
        if self.inimigo:
            print(f"🗡️  Um {self.inimigo.tipo} apareceu: {self.inimigo.nome}!\n")
        input("Pressione ENTER para começar a batalha...")

    def _criar_inimigo_aleatorio(self) -> None:
        """Cria um inimigo aleatório"""
        tipo_inimigo = random.choice(list(INIMIGOS_CONFIG.keys()))
        config = INIMIGOS_CONFIG[tipo_inimigo]

        self.inimigo = Inimigo(
            nome=config['nome'],
            vida=config['vida'],
            nivel=config['nivel'],
            tipo=tipo_inimigo
        )
        self.inimigo.configurar_dano(config['dano_min'], config['dano_max'])

    def obter_escolha_jogador(self) -> int:
        """Obtém a escolha do jogador com validação"""
        while True:
            try:
                escolha = input("Sua escolha: ").strip()
                escolha = int(escolha)

                if 1 <= escolha <= 4:
                    if self.heroi is None:
                        print("❌ Erro: Herói não inicializado!\n")
                        continue
                    
                    if escolha == 2 and not self.heroi.pode_usar_especial('bola_fogo'):
                        print(f"❌ Bola de Fogo em cooldown! ({self.heroi.cooldowns['bola_fogo']} turno(s) restantes)\n")
                        continue
                    elif escolha == 3 and not self.heroi.pode_usar_especial('super_forca'):
                        print(f"❌ Super Força em cooldown! ({self.heroi.cooldowns['super_forca']} turno(s) restantes)\n")
                        continue
                    elif escolha == 4 and not self.heroi.pode_usar_especial('congelar'):
                        print(f"❌ Congelar em cooldown! ({self.heroi.cooldowns['congelar']} turno(s) restantes)\n")
                        continue

                    return escolha
                else:
                    print("❌ Opção inválida! Escolha entre 1 e 4.\n")
            except ValueError:
                print("❌ Por favor, digite um número válido!\n")

    def turno_heroi(self) -> None:
        """Executa o turno do herói"""
        if self.heroi is None or self.inimigo is None:
            return
            
        # Reduzir cooldowns
        self.heroi.reduzir_cooldowns()

        # Processar buffs (reduzir duração)
        self.heroi.processar_buffs()

        # Exibir status
        exibir_status(self.heroi, self.inimigo, self.turno)

        # Exibir menu e obter escolha
        exibir_menu(self.heroi)
        escolha = self.obter_escolha_jogador()

        # Executar ação escolhida
        if escolha == 1:
            # Ataque normal
            dano, mensagem = self.sistema_combate.ataque_normal_heroi(self.heroi, self.inimigo)
            exibir_resultado_ataque(mensagem)
        elif escolha == 2:
            # Bola de Fogo
            dano, mensagem = self.sistema_combate.bola_de_fogo(self.heroi, self.inimigo)
            exibir_resultado_ataque(mensagem)
        elif escolha == 3:
            # Super Força
            mensagem = self.sistema_combate.super_forca(self.heroi)
            exibir_resultado_ataque(mensagem)
        elif escolha == 4:
            # Congelar
            sucesso, mensagem = self.sistema_combate.congelar(self.heroi, self.inimigo)
            exibir_resultado_ataque(mensagem)

    def turno_inimigo(self) -> None:
        """Executa o turno do inimigo"""
        if self.inimigo is None or not self.inimigo.esta_vivo() or self.heroi is None:
            return

        print(f"\n--- Turno de {self.inimigo.nome} ---\n")

        dano, mensagem = self.sistema_combate.ataque_inimigo(self.inimigo, self.heroi)
        exibir_resultado_ataque(mensagem)

    def verificar_fim_jogo(self) -> bool:
        """Verifica se o jogo terminou"""
        if self.heroi is None:
            return True
        if not self.heroi.esta_vivo():
            if self.inimigo is not None:
                exibir_derrota(self.inimigo)
            return True
        elif self.inimigo is not None and not self.inimigo.esta_vivo():
            exibir_vitoria(self.heroi)
            return True
        return False

    def loop_principal(self) -> None:
        """Loop principal do jogo"""
        while self.jogo_ativo:
            # Turno do herói
            self.turno_heroi()

            # Verificar se o inimigo morreu
            if self.verificar_fim_jogo():
                break

            # Turno do inimigo
            self.turno_inimigo()

            # Verificar se o herói morreu
            if self.verificar_fim_jogo():
                break

            # Incrementar contador de turnos
            self.turno += 1

            # Pausa antes do próximo turno
            input("\nPressione ENTER para continuar...")

    def jogar_novamente(self) -> bool:
        """Pergunta se o jogador quer jogar novamente"""
        while True:
            resposta = input("\nDeseja jogar novamente? (s/n): ").strip().lower()
            if resposta in ['s', 'sim']:
                return True
            elif resposta in ['n', 'nao', 'não']:
                return False
            else:
                print("Por favor, responda com 's' para sim ou 'n' para não.")

    def executar(self) -> None:
        """Executa o jogo completo"""
        while True:
            self.inicializar()
            self.loop_principal()

            if not self.jogar_novamente():
                print("\nObrigado por jogar!\n")
                break

            # Resetar o jogo para uma nova partida
            self.turno = 1
            self.jogo_ativo = True