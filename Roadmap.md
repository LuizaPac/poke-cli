# 🗺️ Roadmap de Desenvolvimento - Pokémon RPG

## 📋 Índice de Fases
- [Fase 0: Setup e Fundação](#fase-0)
- [Fase 1: Estruturas Básicas](#fase-1)
- [Fase 2: Sistema de Batalha Core](#fase-2)
- [Fase 3: Sistema de Progressão](#fase-3)
- [Fase 4: Interface e Menus](#fase-4)
- [Fase 5: Persistência](#fase-5)
- [Fase 6: Features Avançadas](#fase-6)
- [Fase 7: Polimento e Finalização](#fase-7)

---

## <a name="fase-0"></a>🏗️ FASE 0: Setup e Fundação

### ✅ Objetivo
Garantir que o ambiente Docker + pybind11 + comunicação C++/Python está funcionando perfeitamente.

### 📦 Tarefa 0.1: Validar Docker + pybind11
- [x] ~~Testar Dockerfile existente~~
- [x] ~~Validar compilação com Makefile~~
- [x] ~~Confirmar comunicação básica C++ ↔ Python~~

**Entregável:** Container rodando, imprimindo resultado de `soma(2,3)` e `next_event()`

---

### 📦 Tarefa 0.2: Estrutura de Diretórios
```
pokegame/
├── Dockerfile
├── Makefile
├── README.md
├── .dockerignore
├── py/
│   └── engine.py
├── src/
│   └── main.cpp
├── data/           # NOVO
└── saves/          # NOVO
```

**Ações:**
- [ ] Criar diretório `data/` para JSONs de configuração
- [ ] Criar diretório `saves/` para arquivos de save
- [ ] Atualizar `.dockerignore` para não copiar saves

**Entregável:** Estrutura de pastas criada

---

### 📦 Tarefa 0.3: Funções Utilitárias C++
Criar `src/utils.cpp` e `src/utils.h` com funções básicas **SEM usar system()**

**Funções necessárias:**
```cpp
// utils.h
void limpar_tela();           // Usando ANSI escape codes
void aguardar_entrada();       // cin.get() simples
void exibir_barra_hp(int atual, int max, int largura);
void exibir_mensagem(const std::string& msg);
void exibir_titulo(const std::string& titulo);
int obter_escolha_menu(int min, int max);
```

**Implementação:**
- [ ] Criar `utils.h` com declarações
- [ ] Criar `utils.cpp` com implementações
- [ ] Implementar `limpar_tela()` com `\033[2J\033[1;1H`
- [ ] Implementar `aguardar_entrada()` com `cin.ignore()` e `cin.get()`
- [ ] Implementar `exibir_barra_hp()` com caracteres █ e ░
- [ ] Atualizar Makefile para compilar utils.cpp

**Entregável:** Funções utilitárias funcionando

---

### 📦 Tarefa 0.4: Teste de Integração Básica
Criar teste simples que usa todas as funções utilitárias

**Ações:**
- [ ] Modificar `main.cpp` para testar todas as funções utils
- [ ] Testar entrada/saída de menus
- [ ] Testar exibição de barras de HP
- [ ] Validar que tudo compila e roda no Docker

**Entregável:** Programa de teste funcionando

---

## <a name="fase-1"></a>🏗️ FASE 1: Estruturas Básicas de Dados

### 📦 Tarefa 1.1: Criar Classes Python Base
Criar `py/pokemon.py` com classe Pokemon básica

**Estrutura:**
```python
class Pokemon:
    def __init__(self, id, nome, nivel):
        self.id = id
        self.nome = nome
        self.nivel = nivel
        self.hp_atual = None
        self.hp_max = None
        self.ataque = None
        self.defesa = None
        self.velocidade = None
        self.tipo_primario = None
    
    def calcular_stats(self):
        # Implementar cálculo baseado em nível
        pass
    
    def to_dict(self):
        # Serializar para dict (para C++)
        pass
    
    @staticmethod
    def from_dict(data):
        # Desserializar de dict
        pass
```

**Ações:**
- [ ] Criar `py/pokemon.py`
- [ ] Implementar classe Pokemon
- [ ] Implementar `calcular_stats()`
- [ ] Implementar `to_dict()` e `from_dict()`
- [ ] Criar teste unitário Python

**Entregável:** Classe Pokemon funcionando

---

### 📦 Tarefa 1.2: Criar Classe Movimento
Criar `py/movimento.py`

**Estrutura:**
```python
class Movimento:
    def __init__(self, id, nome, tipo, poder, precisao):
        self.id = id
        self.nome = nome
        self.tipo = tipo
        self.poder = poder
        self.precisao = precisao
    
    def to_dict(self):
        pass
```

**Ações:**
- [ ] Criar `py/movimento.py`
- [ ] Implementar classe Movimento
- [ ] Criar 4 movimentos básicos: Tackle, Ember, Water Gun, Vine Whip

**Entregável:** Classe Movimento funcionando

---

### 📦 Tarefa 1.3: Sistema de Tipos
Criar `py/tipos.py` com tabela de efetividade

**Estrutura:**
```python
class TipoPokemon:
    NORMAL = "Normal"
    FOGO = "Fogo"
    AGUA = "Agua"
    PLANTA = "Planta"

def calcular_efetividade(tipo_ataque, tipo_defensor):
    """Retorna multiplicador de dano (0.7, 1.0, 1.3)"""
    tabela = {
        (TipoPokemon.FOGO, TipoPokemon.PLANTA): 1.3,
        (TipoPokemon.FOGO, TipoPokemon.AGUA): 0.7,
        # ... resto da tabela
    }
    return tabela.get((tipo_ataque, tipo_defensor), 1.0)
```

**Ações:**
- [ ] Criar `py/tipos.py`
- [ ] Implementar enum de tipos
- [ ] Implementar função `calcular_efetividade()`
- [ ] Criar testes para todas as combinações

**Entregável:** Sistema de tipos funcionando

---

### 📦 Tarefa 1.4: Database de Pokémons Inicial
Criar `data/pokemons.json` com 6 Pokémons iniciais

**Pokémons:**
1. Charmander (Fogo)
2. Squirtle (Água)
3. Bulbasaur (Planta)
4. Rattata (Normal)
5. Pidgey (Normal)
6. Caterpie (Normal)

**Formato:**
```json
{
  "pokemons": [
    {
      "id": 1,
      "numero_pokedex": 4,
      "nome": "Charmander",
      "tipo_primario": "Fogo",
      "tipo_secundario": null,
      "base_hp": 39,
      "base_ataque": 52,
      "base_defesa": 43,
      "base_velocidade": 65,
      "movimentos_iniciais": [1, 2]
    }
  ]
}
```

**Ações:**
- [ ] Criar `data/pokemons.json`
- [ ] Adicionar dados dos 6 Pokémons
- [ ] Criar `py/database.py` para carregar JSONs
- [ ] Implementar função `carregar_pokemon(id)` 

**Entregável:** Database de Pokémons carregando

---

### 📦 Tarefa 1.5: Database de Movimentos
Criar `data/movimentos.json`

**Movimentos iniciais:**
1. Tackle (Normal, 35 poder)
2. Ember (Fogo, 40 poder)
3. Water Gun (Água, 40 poder)
4. Vine Whip (Planta, 40 poder)
5. Scratch (Normal, 40 poder)

**Ações:**
- [ ] Criar `data/movimentos.json`
- [ ] Adicionar 5 movimentos básicos
- [ ] Implementar função `carregar_movimento(id)` em database.py

**Entregável:** Database de movimentos carregando

---

## <a name="fase-2"></a>⚔️ FASE 2: Sistema de Batalha Core

### 📦 Tarefa 2.1: Motor de Cálculo de Dano
Criar `py/batalha.py` com lógica de combate

**Funções:**
```python
def calcular_dano(atacante, defensor, movimento):
    """
    Retorna: {
        'dano': int,
        'critico': bool,
        'efetividade': float,
        'acertou': bool
    }
    """
    pass

def verificar_acerto(precisao):
    """Retorna True se o ataque acerta"""
    pass

def verificar_critico():
    """5% de chance, retorna True se crítico"""
    pass
```

**Ações:**
- [ ] Criar `py/batalha.py`
- [ ] Implementar `verificar_acerto()`
- [ ] Implementar `verificar_critico()`
- [ ] Implementar `calcular_dano()` completo
- [ ] Criar testes unitários para todas as combinações

**Entregável:** Motor de dano funcionando

---

### 📦 Tarefa 2.2: Estado de Batalha
Implementar sistema de estado de batalha

**Estrutura:**
```python
class EstadoBatalha:
    def __init__(self, pokemon_jogador, pokemon_inimigo):
        self.jogador = pokemon_jogador
        self.inimigo = pokemon_inimigo
        self.turno = 1
        self.log_batalha = []
        self.finalizada = False
        self.vencedor = None
    
    def executar_turno_jogador(self, acao):
        pass
    
    def executar_turno_inimigo(self):
        pass
    
    def verificar_fim_batalha(self):
        pass
    
    def to_dict(self):
        pass
```

**Ações:**
- [ ] Implementar classe `EstadoBatalha` em batalha.py
- [ ] Implementar `executar_turno_jogador()` para ação "atacar"
- [ ] Implementar IA simples para `executar_turno_inimigo()`
- [ ] Implementar `verificar_fim_batalha()`

**Entregável:** Sistema de batalha por turnos funcionando

---

### 📦 Tarefa 2.3: API Python para Batalha
Atualizar `py/engine.py` com funções de batalha

**Funções:**
```python
def iniciar_batalha(pokemon_jogador_dict, nivel_inimigo):
    """Cria batalha e retorna estado inicial"""
    pass

def executar_acao_batalha(estado_dict, acao, parametros):
    """
    acao: "atacar", "item", "fugir"
    parametros: {"movimento_id": 1} ou {"item_id": 1}
    Retorna novo estado
    """
    pass

def obter_resultado_batalha(estado_dict):
    """Retorna XP, dinheiro, item se venceu"""
    pass
```

**Ações:**
- [ ] Implementar `iniciar_batalha()` em engine.py
- [ ] Implementar `executar_acao_batalha()`
- [ ] Implementar `obter_resultado_batalha()`
- [ ] Testar todas as funções com dados mockados

**Entregável:** API Python de batalha funcionando

---

### 📦 Tarefa 2.4: Interface C++ de Batalha
Criar `src/batalha_ui.cpp` com interface de batalha

**Funções:**
```cpp
void exibir_tela_batalha(py::dict estado);
int menu_batalha();  // Retorna 1=atacar, 2=item, 3=fugir
int menu_ataques(py::list movimentos);
void exibir_resultado_ataque(py::dict resultado);
void exibir_fim_batalha(py::dict resultado);
```

**Layout:**
```
╔════════════════════════════════════════╗
║  BATALHA                               ║
╠════════════════════════════════════════╣
║  Inimigo: Rattata Nv.5                 ║
║  HP: ████████░░  40/50                 ║
║                                        ║
║  Você: Charmander Nv.5                 ║
║  HP: ██████████  45/45                 ║
╠════════════════════════════════════════╣
║  1. Atacar                             ║
║  2. Usar Item                          ║
║  3. Fugir                              ║
╚════════════════════════════════════════╝
```

**Ações:**
- [ ] Criar `src/batalha_ui.h` e `src/batalha_ui.cpp`
- [ ] Implementar `exibir_tela_batalha()`
- [ ] Implementar `menu_batalha()`
- [ ] Implementar `menu_ataques()`
- [ ] Implementar `exibir_resultado_ataque()`
- [ ] Atualizar Makefile

**Entregável:** Interface de batalha funcionando

---

### 📦 Tarefa 2.5: Loop de Batalha Completo
Integrar tudo em um loop de batalha funcional

**Ações:**
- [ ] Criar função `loop_batalha()` em main.cpp
- [ ] Integrar interface C++ com API Python
- [ ] Testar batalha completa do início ao fim
- [ ] Validar todos os casos: vitória, derrota, fuga

**Entregável:** Batalha jogável fim-a-fim

---

## <a name="fase-3"></a>📈 FASE 3: Sistema de Progressão

### 📦 Tarefa 3.1: Sistema de Experiência
Implementar ganho de XP e level up

**Em `py/pokemon.py`:**
```python
def ganhar_xp(self, quantidade):
    """
    Retorna: {
        'level_up': bool,
        'novo_nivel': int,
        'stats_aumentadas': {...}
    }
    """
    pass

def calcular_xp_necessario(nivel):
    return int(4 * (nivel ** 3) / 5)
```

**Ações:**
- [ ] Implementar `ganhar_xp()` em Pokemon
- [ ] Implementar `calcular_xp_necessario()`
- [ ] Implementar aumento de stats no level up
- [ ] Criar testes para progressão de níveis

**Entregável:** Sistema de XP funcionando

---

### 📦 Tarefa 3.2: Sistema de Recompensas
Implementar cálculo de recompensas pós-batalha

**Em `py/batalha.py`:**
```python
def calcular_recompensas(inimigo, andar, bonus_risco):
    """
    Retorna: {
        'xp': int,
        'dinheiro': int,
        'item': dict ou None
    }
    """
    pass
```

**Ações:**
- [ ] Implementar `calcular_recompensas()`
- [ ] Implementar multiplicadores de andar e risco
- [ ] Implementar chance de drop de item
- [ ] Testar balanceamento

**Entregável:** Sistema de recompensas funcionando

---

### 📦 Tarefa 3.3: Seleção de Pokémon Inicial
Criar sistema de escolha de starter

**Interface C++:**
```cpp
// src/selecao_ui.cpp
py::dict selecionar_pokemon_inicial(py::module_ engine);
void exibir_opcoes_starters(py::list starters);
```

**API Python:**
```python
# engine.py
def obter_starters():
    """Retorna lista de 3 pokémons iniciais"""
    return [
        criar_pokemon(1, 5),  # Charmander
        criar_pokemon(2, 5),  # Squirtle
        criar_pokemon(3, 5),  # Bulbasaur
    ]
```

**Ações:**
- [ ] Implementar `obter_starters()` em engine.py
- [ ] Criar `src/selecao_ui.cpp`
- [ ] Implementar interface de seleção
- [ ] Integrar com início do jogo

**Entregável:** Seleção de starter funcionando

---

### 📦 Tarefa 3.4: Sistema de Andares
Implementar lógica de progressão por andares

**Em `py/engine.py`:**
```python
def gerar_inimigo_andar(andar, bonus_risco=0):
    """Gera inimigo apropriado para o andar"""
    nivel = andar + bonus_risco
    # Pool de pokémons baseado no andar
    pass

def verificar_conclusao_andar(batalhas_vencidas):
    """Retorna True se completou as 2 batalhas obrigatórias"""
    pass
```

**Ações:**
- [ ] Implementar `gerar_inimigo_andar()`
- [ ] Criar pools de Pokémons por andar
- [ ] Implementar `verificar_conclusao_andar()`
- [ ] Criar sistema de risco/recompensa (batalhas extras)

**Entregável:** Sistema de andares funcionando

---

## <a name="fase-4"></a>🎮 FASE 4: Interface e Menus

### 📦 Tarefa 4.1: Menu Principal
Criar menu inicial do jogo

**Interface:**
```
╔════════════════════════════════╗
║      🎮 POKÉMON RPG            ║
╠════════════════════════════════╣
║  1. Continue Game              ║
║  2. New Game                   ║
║  3. Load Game                  ║
║  4. Achievements               ║
║  5. Pokédex                    ║
║  0. Exit                       ║
╚════════════════════════════════╝
```

**Ações:**
- [ ] Criar `src/menu.cpp` e `src/menu.h`
- [ ] Implementar `menu_principal()`
- [ ] Implementar navegação entre opções
- [ ] Implementar validação de entrada

**Entregável:** Menu principal funcionando

---

### 📦 Tarefa 4.2: Sistema de Base
Criar área de descanso entre andares

**Opções:**
1. Vendedor
2. Descansar
3. Ver Bolsa
4. Status do Pokémon
5. Continuar

**Em `src/base_ui.cpp`:**
```cpp
int menu_base(py::dict save_data);
void menu_vendedor(py::dict& inventario);
void descansar_pokemon(py::dict& pokemon);
void exibir_status_pokemon(py::dict pokemon);
```

**Ações:**
- [ ] Criar `src/base_ui.cpp`
- [ ] Implementar todos os menus da base
- [ ] Implementar sistema de compra de itens
- [ ] Implementar recuperação de HP

**Entregável:** Sistema de base funcionando

---

### 📦 Tarefa 4.3: Sistema de Itens Básico
Criar sistema de inventário e uso de itens

**Classes Python:**
```python
# py/item.py
class Item:
    def __init__(self, id, nome, tipo, efeito, preco):
        pass
    
    def usar(self, pokemon):
        """Aplica efeito do item no Pokemon"""
        pass

class Inventario:
    def __init__(self):
        self.itens = {}
        self.dinheiro = 100
    
    def adicionar_item(self, item_id, quantidade=1):
        pass
    
    def remover_item(self, item_id, quantidade=1):
        pass
    
    def tem_item(self, item_id):
        pass
```

**Itens iniciais:**
- Poção (+50 HP, $30)
- Super Poção (+100 HP, $60)
- Hyper Poção (HP cheio, $120)

**Ações:**
- [ ] Criar `py/item.py`
- [ ] Criar `data/itens.json`
- [ ] Implementar classe Item
- [ ] Implementar classe Inventario
- [ ] Adicionar uso de itens em batalha

**Entregável:** Sistema de itens funcionando

---

### 📦 Tarefa 4.4: Interface de Inventário
Criar UI para visualizar e usar itens

**Em `src/inventario_ui.cpp`:**
```cpp
void exibir_inventario(py::dict inventario);
int menu_usar_item(py::list itens);
```

**Layout:**
```
╔════════════════════════════════╗
║      🎒 INVENTÁRIO             ║
║  💰 Dinheiro: $500             ║
╠════════════════════════════════╣
║  1. Poção x3                   ║
║  2. Super Poção x1             ║
║  3. Hyper Poção x0             ║
║                                ║
║  [U] Usar  [V] Voltar          ║
╚════════════════════════════════╝
```

**Ações:**
- [ ] Criar `src/inventario_ui.cpp`
- [ ] Implementar exibição de inventário
- [ ] Implementar seleção e uso de itens
- [ ] Integrar com batalha e base

**Entregável:** Interface de inventário funcionando

---

### 📦 Tarefa 4.5: Sistema de Diálogos
Criar sistema para exibir textos narrativos

**Em `py/dialogos.py`:**
```python
class GerenciadorDialogos:
    def __init__(self):
        self.dialogos = carregar_dialogos()
    
    def obter_dialogo(self, tipo, contexto):
        """
        tipo: 'introducao', 'andar_N', 'vendedor', etc
        contexto: {'andar': 5, 'pokemon': 'Charmander'}
        """
        pass
```

**Em `data/dialogos.json`:**
```json
{
  "introducao": "Bem-vindo ao mundo Pokémon!...",
  "andar_1": "Sua jornada começa aqui...",
  "andar_5": "Você já percorreu um longo caminho...",
  "vendedor_boas_vindas": "Olá! Posso ajudar?...",
  "game_over": "Sua jornada termina aqui..."
}
```

**Ações:**
- [ ] Criar `py/dialogos.py`
- [ ] Criar `data/dialogos.json` com diálogos básicos
- [ ] Criar `src/dialogo_ui.cpp` para exibir texto
- [ ] Implementar sistema de substituição de variáveis

**Entregável:** Sistema de diálogos funcionando

---

## <a name="fase-5"></a>💾 FASE 5: Persistência

### 📦 Tarefa 5.1: Sistema de Save Básico
Implementar salvamento de progresso

**Em `py/save.py`:**
```python
import json
import os
from datetime import datetime

class SaveManager:
    def __init__(self, save_dir='saves'):
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
    
    def salvar(self, nome, dados):
        """
        dados: {
            'andar': int,
            'pokemon': dict,
            'inventario': dict,
            'estatisticas': dict
        }
        """
        pass
    
    def carregar(self, nome):
        pass
    
    def listar_saves(self):
        pass
    
    def save_existe(self, nome):
        pass
```

**Ações:**
- [ ] Criar `py/save.py`
- [ ] Implementar `salvar()` em JSON
- [ ] Implementar `carregar()`
- [ ] Implementar `listar_saves()`
- [ ] Criar testes de salvamento/carregamento

**Entregável:** Sistema de save funcionando

---

### 📦 Tarefa 5.2: Auto-save
Implementar salvamento automático

**Ações:**
- [ ] Salvar automaticamente após completar andar
- [ ] Salvar ao sair do jogo
- [ ] Criar arquivo "last_save.txt" com último save usado
- [ ] Implementar recuperação de save em caso de crash

**Entregável:** Auto-save funcionando

---

### 📦 Tarefa 5.3: Menu de Load/Save
Criar interfaces para gerenciar saves

**Em `src/save_ui.cpp`:**
```cpp
std::string menu_load_game(py::module_ engine);
void exibir_lista_saves(py::list saves);
void exibir_info_save(py::dict save_info);
```

**Layout:**
```
╔════════════════════════════════════════╗
║      📂 CARREGAR JOGO                  ║
╠════════════════════════════════════════╣
║  1. Aventura_Principal                 ║
║     Andar: 15 | Nv: 20 | 5h 30min     ║
║                                        ║
║  2. Teste_Rapido                       ║
║     Andar: 3 | Nv: 8 | 45min          ║
║                                        ║
║  0. Voltar                             ║
╚════════════════════════════════════════╝
```

**Ações:**
- [ ] Criar `src/save_ui.cpp`
- [ ] Implementar listagem de saves
- [ ] Implementar seleção de save
- [ ] Implementar confirmação de sobrescrita

**Entregável:** UI de saves funcionando

---

### 📦 Tarefa 5.4: Validação de Integridade
Implementar verificação de saves corrompidos

**Ações:**
- [ ] Adicionar checksum nos arquivos de save
- [ ] Implementar validação ao carregar
- [ ] Criar sistema de backup automático
- [ ] Implementar recuperação de save corrompido

**Entregável:** Sistema robusto de saves

---

## <a name="fase-6"></a>🌟 FASE 6: Features Avançadas

### 📦 Tarefa 6.1: Sistema de Conquistas
Implementar achievements

**Em `py/achievements.py`:**
```python
class Achievement:
    def __init__(self, id, nome, descricao, tipo, objetivo):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.tipo = tipo  # 'progressao', 'combate', 'economia'
        self.progresso_atual = 0
        self.objetivo = objetivo
        self.desbloqueado = False

class GerenciadorAchievements:
    def verificar_conquistas(self, evento, dados_jogo):
        """Verifica e desbloqueia conquistas"""
        pass
    
    def obter_todas(self):
        pass
```

**Conquistas iniciais:**
- Primeira Vitória
- Aventureiro (Andar 5)
- Rico ($1000)
- Campeão (50 batalhas)

**Ações:**
- [ ] Criar `py/achievements.py`
- [ ] Criar `data/achievements.json`
- [ ] Implementar verificação de conquistas
- [ ] Criar interface para exibir achievements
- [ ] Adicionar notificação ao desbloquear

**Entregável:** Sistema de conquistas funcionando

---

### 📦 Tarefa 6.2: Pokédex Básica
Implementar registro de Pokémons encontrados

**Em `py/pokedex.py`:**
```python
class Pokedex:
    def __init__(self):
        self.registros = {}
    
    def registrar_encontro(self, pokemon_id):
        """Marca pokemon como encontrado"""
        pass
    
    def registrar_derrota(self, pokemon_id):
        """Incrementa contador de derrotas"""
        pass
    
    def obter_entrada(self, pokemon_id):
        """Retorna info do pokemon se já foi encontrado"""
        pass
    
    def obter_estatisticas(self):
        """Retorna quantos foram encontrados, derrotados, etc"""
        pass
```

**Interface:**
```
╔════════════════════════════════════════╗
║         📖 POKÉDEX                     ║
║    Descobertos: 6/150                  ║
╠════════════════════════════════════════╣
║  #001 ??? [Não encontrado]             ║
║  #004 Charmander ✓                     ║
║       Encontrado: 3x | Derrotado: 2x   ║
║  #007 Squirtle ✓                       ║
║       Encontrado: 1x | Derrotado: 1x   ║
╚════════════════════════════════════════╝
```

**Ações:**
- [ ] Criar `py/pokedex.py`
- [ ] Implementar registro de encontros
- [ ] Criar `src/pokedex_ui.cpp`
- [ ] Implementar interface de visualização
- [ ] Integrar com sistema de batalha

**Entregável:** Pokédex funcionando

---

### 📦 Tarefa 6.3: Estatísticas de Jogo
Implementar tracking de estatísticas

**Estatísticas rastreadas:**
- Batalhas totais
- Batalhas vencidas
- Pokémons derrotados
- Vezes que morreu
- Dinheiro total ganho
- Dano total causado
- Dano total recebido
- Tempo total de jogo

**Em `py/estatisticas.py`:**
```python
class Estatisticas:
    def __init__(self):
        self.batalhas_totais = 0
        self.batalhas_vencidas = 0
        self.pokemon_derrotados = 0
        self.vezes_morreu = 0
        self.dinheiro_total_ganho = 0
        self.tempo_inicio = None
        self.tempo_total_segundos = 0
    
    def registrar_vitoria(self):
        self.batalhas_totais += 1
        self.batalhas_vencidas += 1
    
    def registrar_derrota(self):
        self.batalhas_totais += 1
        self.vezes_morreu += 1
    
    def to_dict(self):
        pass
```

**Ações:**
- [ ] Criar `py/estatisticas.py`
- [ ] Integrar com sistema de batalha
- [ ] Adicionar tracking de tempo
- [ ] Criar interface de visualização

**Entregável:** Sistema de estatísticas funcionando

---

### 📦 Tarefa 6.4: Sistema de Evolução
Implementar evolução de Pokémons

**Em `py/evolucao.py`:**
```python
def verificar_evolucao(pokemon):
    """
    Verifica se pokemon pode evoluir
    Retorna: {
        'pode_evoluir': bool,
        'pokemon_evoluido_id': int,
        'nivel_necessario': int
    }
    """
    pass

def evoluir_pokemon(pokemon):
    """Evolui o pokemon e retorna nova instância"""
    pass
```

**Evoluções iniciais:**
- Charmander → Charmeleon (Nv. 16)
- Squirtle → Wartortle (Nv. 16)
- Bulbasaur → Ivysaur (Nv. 16)
- Caterpie → Metapod (Nv. 7)

**Ações:**
- [ ] Criar `py/evolucao.py`
- [ ] Adicionar dados de evolução em pokemons.json
- [ ] Implementar verificação após level up
- [ ] Criar animação/mensagem de evolução
- [ ] Permitir cancelar evolução (opcional)

**Entregável:** Sistema de evolução funcionando

---

### 📦 Tarefa 6.5: IA Melhorada do Inimigo
Aprimorar decisões da IA

**Estratégias:**
1. Escolher ataque mais efetivo baseado em tipo
2. Usar cura se HP < 30%
3. Priorizar ataques de maior dano
4. Adicionar elementos de aleatoriedade (10%)

**Em `py/ia.py`:**
```python
class IAInimigo:
    def escolher_acao(self, pokemon_inimigo, pokemon_jogador):
        """
        Retorna: {
            'acao': 'atacar' ou 'item',
            'movimento_id': int (se atacar),
            'item_id': int (se item)
        }
        """
        pass
    
    def avaliar_movimentos(self, movimentos, alvo):
        """Classifica movimentos por efetividade"""
        pass
```

**Ações:**
- [ ] Criar `py/ia.py`
- [ ] Implementar lógica de seleção de movimento
- [ ] Testar contra diferentes situações
- [ ] Balancear dificuldade

**Entregável:** IA mais desafiadora

---

## <a name="fase-7"></a>✨ FASE 7: Polimento e Finalização

### 📦 Tarefa 7.1: Balanceamento
Ajustar números do jogo

**Aspectos a balancear:**
- Progressão de dificuldade por andar
- Recompensas (XP, dinheiro, itens)
- Estatísticas base dos Pokémons
- Preços na loja
- Chance de drop de itens

**Ações:**
- [ ] Jogar do início ao fim múltiplas vezes
- [ ] Coletar dados de progressão
- [ ] Ajustar multiplicadores
- [ ] Testar diferentes estratégias
- [ ] Criar planilha de balanceamento

**Entregável:** Jogo balanceado

---

### 📦 Tarefa 7.2: Mensagens e Feedback
Melhorar comunicação com jogador

**Melhorias:**
- Mensagens mais claras de combate
- Feedback visual ao tomar dano
- Animações de texto (gradual)
- Cores para diferentes tipos de mensagem
- Sons de notificação (texto simples como "♪" ou "!")

**Ações:**
- [ ] Revisar todas as mensagens do jogo
- [ ] Adicionar cores usando ANSI codes
- [ ] Implementar exibição gradual de texto
- [ ] Adicionar pausas estratégicas
- [ ] Testar usabilidade

**Entregável:** UX melhorada

---

### 📦 Tarefa 7.3: Tratamento de Erros
Tornar o jogo robusto

**Cenários a tratar:**
- Entrada inválida do usuário
- Arquivos corrompidos
- Falta de memória
- Pokemon sem movimentos
- Inventário cheio
- Divisão por zero

**Ações:**
- [ ] Adicionar try/catch em todas as operações críticas
- [ ] Validar entrada do usuário em todos os menus
- [ ] Criar mensagens de erro amigáveis
- [ ] Implementar logs de debug
- [ ] Testar casos extremos

**Entregável:** Jogo estável

---

### 📦 Tarefa 7.4: Documentação
Criar documentação completa

**Documentos necessários:**
1. README.md atualizado
2. Guia de instalação
3. Guia de desenvolvimento
4. Comentários no código
5. API documentation

**Ações:**
- [ ] Atualizar README com instruções completas
- [ ] Documentar todas as funções públicas
- [ ] Criar guia para adicionar novos Pokémons
- [ ] Criar guia para adicionar novos itens
- [ ] Adicionar diagramas de arquitetura

**Entregável:** Documentação completa

---

### 📦 Tarefa 7.5: Testes Finais
Garantir qualidade

**Tipos de teste:**
1. **Testes unitários** - Funções Python
2. **Testes de integração** - C++ ↔ Python
3. **Testes de gameplay** - Jogo completo
4. **Testes de regressão** - Bugs conhecidos

**Ações:**
- [ ] Criar suite de testes unitários Python
- [ ] Testar todas as combinações de tipos
- [ ] Testar todos os fluxos do jogo
- [ ] Verificar saves em diferentes estados
- [ ] Teste de stress (muitos saves, muitos itens)
- [ ] Criar checklist de QA

**Entregável:** Jogo testado e aprovado

---

### 📦 Tarefa 7.6: Expansão de Conteúdo
Adicionar mais Pokémons e conteúdo

**Conteúdo adicional:**
- 20 Pokémons (total 26)
- 10 movimentos novos (total 15)
- 5 itens novos (total 10)
- 10 conquistas adicionais (total 14)
- Diálogos para andares 1-50

**Ações:**
- [ ] Expandir pokemons.json
- [ ] Expandir movimentos.json
- [ ] Expandir itens.json
- [ ] Expandir achievements.json
- [ ] Expandir dialogos.json
- [ ] Testar balanceamento de novos conteúdos

**Entregável:** Jogo com conteúdo expandido

---

### 📦 Tarefa 7.7: Features Opcionais (Futuro)
Lista de features para próximas versões

**Ideas:**
1. Sistema de status (queimado, paralisado, envenenado)
2. Tipos secundários de Pokémon
3. Multiplicidade de ataques (4 ataques por Pokémon)
4. Sistema de captura de Pokémons selvagens
5. Pokémons lendários em andares específicos
6. Boss battles especiais
7. Sistema de rankings online
8. Modo New Game+
9. Diferentes dificuldades
10. Sistema de eventos aleatórios

---

## 📊 Estimativa de Tempo

### Por Fase (para 1 desenvolvedor)

| Fase | Descrição | Tempo Estimado | Prioridade |
|------|-----------|----------------|------------|
| 0 | Setup e Fundação | 1-2 dias | 🔴 Crítico |
| 1 | Estruturas Básicas | 2-3 dias | 🔴 Crítico |
| 2 | Sistema de Batalha | 3-4 dias | 🔴 Crítico |
| 3 | Sistema de Progressão | 2-3 dias | 🔴 Crítico |
| 4 | Interface e Menus | 3-4 dias | 🟡 Alta |
| 5 | Persistência | 2-3 dias | 🟡 Alta |
| 6 | Features Avançadas | 4-5 dias | 🟢 Média |
| 7 | Polimento | 3-4 dias | 🟢 Média |

**Total:** ~20-28 dias de desenvolvimento

---

## ✅ Checklist de Completude

### MVP (Produto Mínimo Viável)
- [ ] Batalhas funcionando
- [ ] Progressão por andares
- [ ] Sistema de XP e level up
- [ ] Inventário básico
- [ ] Sistema de save/load
- [ ] Menu principal funcional

### Versão 1.0 (Jogo Completo)
- [ ] Todos os itens do MVP
- [ ] 20+ Pokémons
- [ ] Sistema de conquistas
- [ ] Pokédex completa
- [ ] Evolução de Pokémons
- [ ] IA melhorada
- [ ] Jogo balanceado
- [ ] Documentação completa

### Versão 1.5+ (Expansões Futuras)
- [ ] Sistema de status
- [ ] Captura de Pokémons
- [ ] Pokémons lendários
- [ ] Boss battles
- [ ] Eventos aleatórios

---

## 🎯 Próximos Passos

**Começar por:**
1. ✅ Validar Fase 0 (já feito)
2. 📝 Tarefa 0.2 - Criar estrutura de diretórios
3. 🛠️ Tarefa 0.3 - Implementar funções utilitárias C++

**Pronto para começar?** Qual tarefa você gostaria de implementar primeiro? 🚀