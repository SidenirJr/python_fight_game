"""
Funções de exibição e interface do usuário
"""
from ..models.heroi import Heroi
from ..models.inimigo import Inimigo


def limpar_tela() -> None:
    """Imprime linhas em branco para simular limpeza de tela"""
    print("\n" * 2)


def exibir_separador() -> None:
    """Exibe uma linha separadora"""
    print("=" * 60)


def exibir_status(heroi: Heroi, inimigo: Inimigo, turno: int) -> None:
    """Exibe o status atual do combate"""
    exibir_separador()
    print(f"⚔️  TURNO {turno} ⚔️")
    exibir_separador()
    print(f"\n👤 {heroi}")
    print(f"🗡️  {inimigo}\n")

    # Exibir buffs ativos do herói
    if heroi.buffs['queimando'] > 0:
        print(f"🔥 Queimando: +{heroi.buffs['queimando_dano']} dano por {heroi.buffs['queimando']} turno(s)")
    if heroi.buffs['super_forca']:
        print("💪 Super Força: Próximo ataque causa 2x dano")

    # Exibir status do inimigo
    if inimigo.esta_congelado():
        print(f"❄️  {inimigo.nome} está congelado!")

    if heroi.buffs['queimando'] > 0 or heroi.buffs['super_forca'] or inimigo.esta_congelado():
        print()


def exibir_menu(heroi: Heroi) -> None:
    """Exibe o menu de ações do herói"""
    exibir_separador()
    print("=== SEU TURNO ===")
    print("\nEscolha sua ação:")
    print("1. ⚔️  Ataque Normal")

    # Bola de Fogo
    if heroi.pode_usar_especial('bola_fogo'):
        print("2. 🔥 Bola de Fogo (Disponível)")
    else:
        print(f"2. 🔥 Bola de Fogo (Cooldown: {heroi.cooldowns['bola_fogo']} turno(s))")

    # Super Força
    if heroi.pode_usar_especial('super_forca'):
        print("3. 💪 Super Força (Disponível)")
    else:
        print(f"3. 💪 Super Força (Cooldown: {heroi.cooldowns['super_forca']} turno(s))")

    # Congelar
    if heroi.pode_usar_especial('congelar'):
        print("4. ❄️  Congelar (Disponível)")
    else:
        print(f"4. ❄️  Congelar (Cooldown: {heroi.cooldowns['congelar']} turno(s))")

    print()


def exibir_resultado_ataque(mensagem: str) -> None:
    """Exibe o resultado de um ataque"""
    print(f"\n{mensagem}\n")


def exibir_vitoria(heroi: Heroi) -> None:
    """Exibe a mensagem de vitória"""
    limpar_tela()
    exibir_separador()
    print("🎉 VITÓRIA! 🎉")
    exibir_separador()
    print(f"\n{heroi.nome} derrotou o inimigo!")
    print(f"HP restante: {heroi.vida}/{heroi.vida_maxima}\n")
    exibir_separador()


def exibir_derrota(inimigo: Inimigo) -> None:
    """Exibe a mensagem de derrota"""
    limpar_tela()
    exibir_separador()
    print("💀 DERROTA! 💀")
    exibir_separador()
    print(f"\nVocê foi derrotado por {inimigo.nome}!\n")
    exibir_separador()


def exibir_inicio_jogo() -> None:
    """Exibe a tela de início do jogo"""
    limpar_tela()
    exibir_separador()
    print("⚔️  BEM-VINDO AO RPG DE COMBATE POR TURNOS ⚔️")
    exibir_separador()
    print()


def solicitar_nome_heroi() -> str:
    """Solicita o nome do herói ao jogador"""
    while True:
        nome = input("Digite o nome do seu herói: ").strip()
        if nome:
            return nome
        print("Por favor, digite um nome válido!\n")