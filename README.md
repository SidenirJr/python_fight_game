# RPG Game - Jogo de Combate por Turnos

## Visão Geral do Projeto

Jogo de combate por turnos desenvolvido em Python utilizando programação orientada a objetos e seguindo boas práticas de organização de código. O jogador controla um herói que batalha contra inimigos controlados pelo computador, utilizando ataques normais e habilidades especiais com sistema de cooldown e buffs.

## Estrutura do Projeto

O projeto está organizado seguindo boas práticas de desenvolvimento Python, com separação clara de responsabilidades e modularização do código:

```
jogoPython/
├── rpg_game/                    # Pacote principal do jogo
│   ├── __init__.py             # Inicializador do pacote
│   ├── models/                 # Modelos de dados (entidades do jogo)
│   │   ├── __init__.py        # Exporta classes Personagem, Heroi, Inimigo
│   │   ├── personagem.py      # Classe base abstrata para todos os personagens
│   │   ├── heroi.py           # Classe Heroi com sistema de buffs e cooldowns
│   │   └── inimigo.py         # Classe Inimigo com mecânica de congelamento
│   ├── core/                   # Lógica central do jogo
│   │   ├── __init__.py        # Exporta classe Jogo
│   │   ├── jogo.py            # Gerenciador do loop principal e fluxo do jogo
│   │   └── combate.py         # Sistema de combate e cálculo de danos
│   ├── utils/                  # Utilitários e helpers
│   │   ├── __init__.py        # Exporta funções de display
│   │   └── display.py         # Funções de interface e exibição no terminal
│   └── config/                 # Configurações do jogo
│       ├── __init__.py        # Exporta constantes de configuração
│       └── constantes.py      # Valores de balanceamento e configurações
├── tests/                      # Diretório para testes unitários
│   └── __init__.py
├── main.py                     # Ponto de entrada da aplicação
├── setup.py                    # Configuração de instalação do pacote
├── requirements.txt            # Dependências do projeto (biblioteca padrão apenas)
├── .python-version            # Especifica versão Python 3.8+
├── .gitignore                 # Arquivos ignorados pelo git
└── README.md                  # Este arquivo
```

### Descrição dos Módulos

#### models/
Contém as classes que representam as entidades do jogo:

- **personagem.py**: Classe base `Personagem` com atributos compartilhados (nome, vida, nível) e métodos comuns (receber dano, calcular dano base, verificar se está vivo).

- **heroi.py**: Classe `Heroi` que herda de `Personagem`. Implementa:
  - Sistema de cooldowns para três ataques especiais
  - Sistema de buffs temporários (queimadura, super força)
  - Métodos para gerenciar e aplicar efeitos de habilidades

- **inimigo.py**: Classe `Inimigo` que herda de `Personagem`. Adiciona:
  - Atributo de tipo (goblin, orc, dragão)
  - Sistema de congelamento (perder turno)
  - Configuração de dano específica por tipo

#### core/
Contém a lógica principal do jogo:

- **jogo.py**: Classe `Jogo` que gerencia:
  - Inicialização do herói e geração de inimigos aleatórios
  - Loop principal alternando turnos entre herói e inimigo
  - Processamento de cooldowns e buffs a cada turno
  - Validação de entradas do jogador
  - Verificação de condições de vitória/derrota
  - Sistema de reinício de partida

- **combate.py**: Classe `SistemaCombate` responsável por:
  - Cálculo de dano de ataques normais
  - Implementação dos três ataques especiais do herói
  - Aplicação de buffs e debuffs
  - Execução de ataques do inimigo com verificação de status

#### utils/
Funções utilitárias para interface:

- **display.py**: Funções para:
  - Exibir status dos combatentes (HP, nível, buffs ativos)
  - Renderizar menu de ações com indicação de cooldowns
  - Mostrar resultados de ataques e efeitos
  - Exibir telas de vitória/derrota
  - Solicitar entrada do jogador

#### config/
Configurações centralizadas:

- **constantes.py**: Define:
  - Atributos iniciais do herói (vida, nível, dano)
  - Estatísticas dos três tipos de inimigos
  - Parâmetros dos ataques especiais (cooldown, duração, efeitos)

## Requisitos e Mecânicas

### Sistema de Turnos
- O jogo funciona em turnos alternados entre herói e inimigo
- Cada personagem executa uma ação por turno
- Cooldowns são reduzidos no início de cada turno do herói
- Buffs e debuffs têm duração contada em turnos
- O jogo continua até que um dos combatentes tenha vida menor ou igual a zero

### Personagens

#### Herói (Controlado pelo Jogador)
Atributos:
- Nome definido pelo jogador no início da partida
- 100 pontos de vida inicial
- Nível 1 inicial
- Dano base: 5-10 + (nível × 2)
- Sistema de cooldowns independente para cada habilidade especial
- Sistema de buffs para efeitos temporários

Ações disponíveis:
1. Ataque Normal: dano base sem consumir cooldown
2. Bola de Fogo: adiciona dano de queimadura por 2 turnos (cooldown: 3 turnos)
3. Super Força: dobra o dano do próximo ataque (cooldown: 2 turnos)
4. Congelar: chance de fazer o inimigo perder o turno (cooldown: 5 turnos)

#### Inimigo (Controlado pelo Computador)
Três tipos de inimigos com diferentes estatísticas:

- **Goblin**:
  - 50 HP, Nível 1
  - Dano: 3-8 + (nível × 2)

- **Orc**:
  - 80 HP, Nível 2
  - Dano: 5-12 + (nível × 2)

- **Dragão**:
  - 120 HP, Nível 3
  - Dano: 8-15 + (nível × 2)

Ações:
- Apenas ataque normal
- Pode ser afetado por congelamento (perde o turno)

### Sistema de Combate

#### Ataque Normal
- Dano calculado aleatoriamente dentro de um range específico
- Fórmula: `random.randint(dano_min, dano_max) + (nivel * 2)`
- Herói: 5-10 de dano base + bônus de nível
- Pode ser modificado por buffs ativos (Super Força dobra o dano, Queimadura adiciona dano extra)

#### Ataques Especiais do Herói

**1. Bola de Fogo**
- Cooldown: 3 turnos após o uso
- Causa dano normal do ataque imediatamente
- Aplica buff de queimadura no herói por 2 turnos subsequentes
- Dano de queimadura: 1-3 pontos adicionais por ataque durante o efeito
- Implementação: método `bola_de_fogo()` em `SistemaCombate`

**2. Super Força**
- Cooldown: 2 turnos após o uso
- Não causa dano imediatamente
- Ativa buff que dobra o dano do próximo ataque normal
- Multiplicador aplicado: dano × 2
- O buff é consumido após o próximo ataque
- Implementação: método `super_forca()` em `SistemaCombate`

**3. Congelar**
- Cooldown: 5 turnos após o uso (o mais longo)
- Não causa dano
- Chance probabilística de congelar o inimigo
- Mecânica: `random.randint(1, 8)`, sucesso se resultado < 6 (75% de chance)
- Inimigo congelado perde completamente o próximo turno
- Status de congelamento é removido automaticamente após pular o turno
- Implementação: método `congelar()` em `SistemaCombate`

### Fluxo de Execução do Jogo

```
1. Inicialização (método inicializar())
   ├── Exibir tela de boas-vindas
   ├── Solicitar nome do herói ao jogador
   ├── Criar instância de Heroi com valores padrão
   ├── Gerar inimigo aleatório (Goblin/Orc/Dragão)
   └── Configurar atributos do inimigo baseado no tipo

2. Loop Principal (método loop_principal())
   │
   ├── Turno do Herói (método turno_heroi())
   │   ├── Reduzir contadores de cooldown em 1
   │   ├── Reduzir duração de buffs ativos
   │   ├── Exibir status completo (HP, buffs, cooldowns)
   │   ├── Renderizar menu de ações
   │   ├── Validar entrada do jogador
   │   ├── Verificar disponibilidade de habilidades
   │   └── Executar ação escolhida via SistemaCombate
   │
   ├── Verificação de Fim de Jogo (método verificar_fim_jogo())
   │   └── Se inimigo morreu: exibir vitória e sair do loop
   │
   ├── Turno do Inimigo (método turno_inimigo())
   │   ├── Verificar se está congelado
   │   ├── Se congelado: pular turno e descongelar
   │   └── Se não: executar ataque normal contra o herói
   │
   ├── Verificação de Fim de Jogo
   │   └── Se herói morreu: exibir derrota e sair do loop
   │
   └── Incrementar contador de turnos e aguardar input

3. Fim do Jogo
   ├── Exibir tela de resultado (vitória/derrota)
   ├── Perguntar se deseja jogar novamente
   └── Se sim: reiniciar jogo com novo inimigo
```

### Pré-requisitos

- Python 3.8 ou superior
- Biblioteca padrão Python (sem dependências externas)

### Instalação e Execução

#### Método 1: Execução Direta

```bash
# Clone ou baixe o repositório
cd jogoPython

# Execute o jogo
python main.py
```

#### Método 2: Com Ambiente Virtual (Recomendado)

```bash
# Crie o ambiente virtual
python -m venv .venv

# Ative o ambiente virtual
# Linux/Mac:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate

# Execute o jogo
python main.py
```

#### Método 3: Instalação como Pacote

```bash
# Instale o pacote em modo de desenvolvimento
pip install -e .

# Execute o jogo
rpg-game
```

### Interface do Usuário

O jogo utiliza interface de linha de comando (CLI) com feedback visual:

**Exemplo de menu de ações:**
```
============================================================
TURNO 1
============================================================

Herói - HP: 85/100 | Nível: 1
Goblin - HP: 38/50 | Nível: 1

Queimando: +2 dano por 1 turno(s)

============================================================
=== SEU TURNO ===

Escolha sua ação:
1. Ataque Normal
2. Bola de Fogo (Disponível)
3. Super Força (Cooldown: 1 turno)
4. Congelar (Cooldown: 3 turnos)

Sua escolha: _
```

**Exemplo de feedback de combate:**
```
Você lançou BOLA DE FOGO!
   O inimigo está queimando! (+2 de dano por 2 turnos)
   Causou 12 de dano!

--- Turno de Goblin ---

Goblin atacou! Causou 8 de dano!
```

## Aspectos Técnicos

### Padrões de Projeto Utilizados

1. **Orientação a Objetos**
   - Herança: `Heroi` e `Inimigo` herdam de `Personagem`
   - Encapsulamento: atributos e métodos organizados por responsabilidade
   - Polimorfismo: métodos sobrescritos nas classes derivadas

2. **Separação de Responsabilidades (SoC)**
   - Models: apenas lógica de dados e estado
   - Core: lógica de negócio e fluxo do jogo
   - Utils: funções auxiliares de interface
   - Config: parâmetros isolados para fácil balanceamento

3. **Modularização**
   - Código dividido em módulos pequenos e focados
   - Uso de `__init__.py` para controlar exports
   - Imports organizados e explícitos

### Tratamento de Erros e Validações

**Validações implementadas:**
- Entrada do usuário: aceita apenas números de 1-4
- Cooldowns: impede uso de habilidades não disponíveis
- Checagem de None: protege contra objetos não inicializados
- Vida mínima: garante que HP nunca fique negativo
- Conversão de tipos: trata ValueError em inputs

**Edge cases tratados:**
- Múltiplos buffs simultâneos (queimadura + super força)
- Congelamento do inimigo com verificação de estado
- Cooldowns zerados no início do jogo
- Verificação de morte após cada turno

### Convenções de Código

- **Nomenclatura**: variáveis e funções em português para maior clareza
- **Type hints**: uso de annotations para documentação de tipos
- **Docstrings**: todas as classes e funções documentadas
- **Constantes**: valores mágicos isolados em `constantes.py`
- **Formatação**: seguindo convenções PEP 8

## Possíveis Expansões

### Funcionalidades Futuras
- Sistema de experiência e progressão de nível
- Sequência de combates com múltiplos inimigos
- Sistema de inventário com itens de cura e buffs
- Diferentes classes de herói (guerreiro, mago, arqueiro)
- Sistema de defesa/bloqueio e esquiva
- Efeitos de status adicionais (envenenamento, atordoamento)
- Ataques críticos e mecânicas de chance

### Melhorias Técnicas
- Persistência de dados (save/load) com JSON ou SQLite
- Interface gráfica com Pygame ou Tkinter
- Sistema de dificuldade ajustável
- Testes unitários com pytest
- Logging de combate para análise
- Sistema de conquistas/achievements
- Multiplayer local ou em rede

## Desenvolvimento

### Estrutura Implementada

Status das funcionalidades:
- [x] Sistema de turnos alternados
- [x] Criação e gerenciamento de personagens
- [x] Ataque normal com cálculo de dano
- [x] Três ataques especiais funcionais
- [x] Sistema de cooldowns
- [x] Sistema de buffs e debuffs
- [x] Interface CLI interativa
- [x] Validação de entradas
- [x] Condições de vitória/derrota
- [x] Opção de jogar novamente
- [x] Geração aleatória de inimigos

### Arquivos de Configuração

- **.python-version**: especifica Python 3.8 como versão mínima
- **requirements.txt**: lista de dependências (vazio, usa apenas stdlib)
- **.gitignore**: configurado para projetos Python
- **setup.py**: permite instalação do pacote

---

**Versão:** 1.0.0
**Linguagem:** Python 3.8+
**Licença:** MIT
**Status:** Completo e funcional