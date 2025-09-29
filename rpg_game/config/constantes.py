"""
Constantes e configurações do jogo
"""

# Configuração do Herói
HEROI_CONFIG = {
    'vida_inicial': 100,
    'nivel_inicial': 1,
    'dano_min': 5,
    'dano_max': 10
}

# Configuração dos Inimigos por tipo
INIMIGOS_CONFIG = {
    'goblin': {
        'nome': 'Goblin',
        'vida': 50,
        'nivel': 1,
        'dano_min': 3,
        'dano_max': 8
    },
    'orc': {
        'nome': 'Orc',
        'vida': 80,
        'nivel': 2,
        'dano_min': 5,
        'dano_max': 12
    },
    'dragao': {
        'nome': 'Dragão',
        'vida': 120,
        'nivel': 3,
        'dano_min': 8,
        'dano_max': 15
    }
}

# Configuração de Cooldowns
COOLDOWNS_CONFIG = {
    'bola_fogo': {
        'duracao': 3,
        'efeito_turnos': 2,
        'dano_min': 1,
        'dano_max': 3
    },
    'super_forca': {
        'duracao': 2,
        'multiplicador': 2
    },
    'congelar': {
        'duracao': 5,
        'chance_sucesso': 6
    }
}