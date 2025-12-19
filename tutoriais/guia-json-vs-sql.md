# 📚 Guia de Boas Práticas: JSON vs SQL

## 🎯 Regra Geral

**JSON** = Dados que **não mudam durante o jogo** (configuração, regras)  
**SQL** = Dados que **mudam durante o jogo** (estado, progresso)

---

## ✅ JSON (Dados Estáticos/Configuração)

### 📋 data/pokemons.json
**Por quê?** Definições de Pokémons não mudam. São "moldes".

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
      "descricao": "Um Pokémon réptil...",
      "altura": 0.6,
      "peso": 8.5,
      "movimentos_iniciais": [1, 5],
      "movimentos_aprendiveis": {
        "7": 2,
        "13": 3,
        "19": 4
      },
      "evolui_para": 5,
      "nivel_evolucao": 16
    }
  ]
}
```

**Uso:** Carregar na memória no início do jogo

---

### ⚔️ data/movimentos.json
**Por quê?** Propriedades de ataques são fixas.

```json
{
  "movimentos": [
    {
      "id": 1,
      "nome": "Tackle",
      "tipo": "Normal",
      "categoria": "Fisico",
      "poder": 35,
      "precisao": 95,
      "pp": 35,
      "prioridade": 0,
      "descricao": "Investida básica",
      "efeito_secundario": null
    },
    {
      "id": 2,
      "nome": "Ember",
      "tipo": "Fogo",
      "categoria": "Especial",
      "poder": 40,
      "precisao": 100,
      "pp": 25,
      "prioridade": 0,
      "descricao": "Ataque de fogo",
      "efeito_secundario": {
        "tipo": "queimar",
        "chance": 10
      }
    }
  ]
}
```

---

### 💊 data/itens.json
**Por quê?** Propriedades de itens são constantes.

```json
{
  "itens": [
    {
      "id": 1,
      "nome": "Poção",
      "tipo": "Curativo",
      "efeito": "hp",
      "valor": 50,
      "preco_compra": 30,
      "preco_venda": 15,
      "descricao": "Recupera 50 HP",
      "pode_usar_batalha": true,
      "pode_usar_fora": true
    },
    {
      "id": 2,
      "nome": "Super Poção",
      "tipo": "Curativo",
      "efeito": "hp",
      "valor": 100,
      "preco_compra": 60,
      "preco_venda": 30,
      "descricao": "Recupera 100 HP",
      "pode_usar_batalha": true,
      "pode_usar_fora": true
    }
  ]
}
```

---

### 🏆 data/achievements.json
**Por quê?** Definições de conquistas são fixas.

```json
{
  "achievements": [
    {
      "id": "primeira_vitoria",
      "nome": "Primeira Vitória",
      "descricao": "Vença sua primeira batalha",
      "icone": "⚔️",
      "tipo": "combate",
      "objetivo": 1,
      "recompensa": {
        "tipo": "dinheiro",
        "valor": 100
      }
    },
    {
      "id": "aventureiro",
      "nome": "Aventureiro",
      "descricao": "Alcance o andar 5",
      "icone": "🏔️",
      "tipo": "progressao",
      "objetivo": 5,
      "recompensa": {
        "tipo": "item",
        "valor": 1
      }
    }
  ]
}
```

---

### 💬 data/dialogos.json
**Por quê?** Textos não mudam.

```json
{
  "introducao": "Bem-vindo ao mundo Pokémon!...",
  "andar_1": "Sua jornada começa aqui...",
  "andar_5": "Você já percorreu um longo caminho...",
  "andar_10": "Poucos treinadores chegaram até aqui...",
  "vendedor_boas_vindas": "Olá! Posso ajudar?",
  "vendedor_despedida": "Volte sempre!",
  "game_over": "Sua jornada termina aqui..."
}
```

---

### 🎨 data/tipos.json
**Por quê?** Tabela de efetividade é regra do jogo.

```json
{
  "tipos": ["Normal", "Fogo", "Agua", "Planta"],
  "efetividade": {
    "Fogo": {
      "Planta": 1.3,
      "Agua": 0.7,
      "Fogo": 0.7,
      "Normal": 1.0
    },
    "Agua": {
      "Fogo": 1.3,
      "Planta": 0.7,
      "Agua": 0.7,
      "Normal": 1.0
    },
    "Planta": {
      "Agua": 1.3,
      "Fogo": 0.7,
      "Planta": 0.7,
      "Normal": 1.0
    },
    "Normal": {
      "Fogo": 1.0,
      "Agua": 1.0,
      "Planta": 1.0,
      "Normal": 1.0
    }
  }
}
```

---

## ✅ SQL (Dados Dinâmicos/Estado)

### 💾 game_save
**Por quê?** Cada save é único, muda constantemente.
- Nome do save
- Data de criação
- Última vez jogado
- Tempo total
- Andar atual
- Progresso

### 🐉 pokemon_jogador
**Por quê?** O Pokémon do jogador tem estado mutável.
- HP atual (muda em batalha)
- XP atual (aumenta)
- Nível (sobe)
- Stats calculadas (mudam com nível)
- Movimentos equipados (podem mudar)

**❗ IMPORTANTE:** Guarda `pokedex_number` (referência ao JSON), não duplica dados estáticos.

### 💰 inventario
**Por quê?** Dinheiro e itens mudam constantemente.
- Quantidade de dinheiro
- Itens possuídos
- Quantidades de cada item

**❗ IMPORTANTE:** Guarda `item_id` (referência ao JSON), não duplica nome/efeito.

### 📊 estatisticas
**Por quê?** Contadores que aumentam durante o jogo.
- Batalhas vencidas
- Pokémons derrotados
- Dinheiro ganho
- Etc.

### 📖 pokedex_registro
**Por quê?** Registra interações específicas deste save.
- Quais Pokémons foram encontrados
- Quantas vezes
- Quando foi a primeira vez

### 🏆 conquista_desbloqueada
**Por quê?** Estado de conquistas é individual por save.
- Progresso atual (ex: 3/10 batalhas)
- Se foi desbloqueada
- Quando foi desbloqueada

---

## 🔗 Como Relacionar JSON ↔ SQL

### ✅ Padrão Correto: Chave Estrangeira Lógica

**SQL guarda apenas o ID, dados completos no JSON**

```python
# Exemplo: Carregar Pokémon do jogador

# 1. Buscar do SQL
pokemon_jogador = db.execute("""
    SELECT pokedex_number, nivel, hp_atual, xp_atual 
    FROM pokemon_jogador 
    WHERE id_save = ? AND is_ativo = 1
""", [save_id]).fetchone()

# 2. Carregar configuração do JSON
pokemon_config = carregar_json('data/pokemons.json')
config = next(p for p in pokemon_config['pokemons'] 
              if p['numero_pokedex'] == pokemon_jogador['pokedex_number'])

# 3. Combinar
pokemon_completo = {
    # Do SQL (estado mutável)
    'nivel': pokemon_jogador['nivel'],
    'hp_atual': pokemon_jogador['hp_atual'],
    'xp_atual': pokemon_jogador['xp_atual'],
    
    # Do JSON (configuração estática)
    'nome': config['nome'],
    'tipo_primario': config['tipo_primario'],
    'base_hp': config['base_hp'],
    'base_ataque': config['base_ataque'],
    'descricao': config['descricao'],
    # ... etc
}
```

---

## ❌ Antipadrões (O que NÃO fazer)

### ❌ Duplicar dados estáticos no SQL
```sql
-- ERRADO: Guardar nome do Pokémon na tabela
CREATE TABLE pokemon_jogador (
    id INTEGER,
    nome VARCHAR(50),  -- ❌ Isso está no JSON!
    tipo VARCHAR(20),  -- ❌ Isso está no JSON!
    ...
);
```

**Por quê é ruim?**
- Se mudar nome no JSON, não atualiza no SQL
- Ocupa espaço desnecessário
- Dificulta manutenção

### ❌ Guardar estado mutável em JSON
```json
// ERRADO: Guardar HP atual em JSON
{
  "meu_pokemon": {
    "nome": "Charmander",
    "hp_atual": 35,  // ❌ Muda durante o jogo!
    "xp_atual": 150  // ❌ Muda durante o jogo!
  }
}
```

**Por quê é ruim?**
- JSON não é otimizado para escrita frequente
- Dificulta queries (não pode fazer SELECT)
- Não tem transações/locks

---

## 🎯 Resumo das Regras

| Critério | JSON | SQL |
|----------|------|-----|
| **Frequência de mudança** | Nunca/Raro | Constantemente |
| **Escopo** | Global (todos os jogadores) | Individual (por save) |
| **Tipo de dado** | Configuração/Regras | Estado/Progresso |
| **Exemplos** | Stats base, descrições | HP atual, XP, itens |
| **Modificação** | Dev edita manualmente | Jogo modifica automaticamente |
| **Queries** | Não precisa | Sim (SELECT, JOIN) |
| **Relacionamentos** | Referências simples (ID) | Chaves estrangeiras reais |

---

## 📊 Fluxo de Dados Completo

```
┌─────────────┐     carrega      ┌─────────────┐
│   JSON      │  ─────────────>  │   Memória   │
│ (configs)   │     na init      │  (objetos)  │
└─────────────┘                  └─────────────┘
                                        │
                                        │ combina
                                        │
                                        ▼
┌─────────────┐     lê/escreve   ┌─────────────┐
│     SQL     │  <─────────────>  │   Jogo      │
│  (estado)   │    frequente      │  (lógica)   │
└─────────────┘                  └─────────────┘
```

---

## ✅ Benefícios dessa Abordagem

1. **Performance**: JSON carregado uma vez, SQL acessado rapidamente
2. **Manutenção**: Alterar stats base não afeta saves existentes
3. **Escalabilidade**: Fácil adicionar novos Pokémons/itens
4. **Backup**: SQL guarda progresso, JSON é versionável (git)
5. **Debug**: Fácil testar com diferentes configs sem afetar saves
6. **Modding**: Comunidade pode criar JSONs custom facilmente