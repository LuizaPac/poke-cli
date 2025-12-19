# 🎮 Contrato de Produto - Pokémon RPG

## 🌟 Visão Geral

Jogo roguelike de Pokémon onde o jogador sobe andares enfrentando batalhas por turnos. Quanto mais o jogador se arrisca, maiores as recompensas, mas também maior o risco de perder tudo e recomeçar do zero.

**Tecnologias:**
- **C++**: Interface gráfica, gerenciamento de saves e loop principal
- **Python**: Motor de combate, tipos de Pokémon e lógica de batalha
- **Pybind11**: Comunicação entre C++ e Python
- **SQLite**: Persistência de dados (progresso, estatísticas)

---

## 🎯 Menu Inicial

O jogo começa com um menu intuitivo oferecendo as seguintes opções:

```
┌─────────────────────────────┐
│    🎮 POKÉMON RPG           │
├─────────────────────────────┤
│ 1. Continue Game            │
│ 2. New Game                 │
│ 3. Load Game                │
│ 4. Achievements             │
│ 5. Pokédex                  │
│ 0. Exit                     │
└─────────────────────────────┘
```

### 📋 Funcionalidades do Menu

**1. Continue Game** 🔄
- Carrega automaticamente o último save
- Retoma o jogo de onde parou

**2. New Game** ✨
- Inicia nova aventura
- Permite seleção de Pokémon inicial
- Cria novo arquivo de save

**3. Load Game** 📂
- Lista saves disponíveis
- Permite escolher qual save carregar
- Exibe informações (andar, Pokémon, nível)

**4. Achievements** 🏆
- Exibe conquistas desbloqueadas
- Estatísticas gerais:
  - Total de batalhas vencidas
  - Pokémons derrotados
  - Andar máximo alcançado
  - Pokémons capturados (futuro)
  - Tempo total de jogo

**5. Pokédex** 📖
- Visualiza Pokémons encontrados
- Informações detalhadas:
  - Nome, tipo, estatísticas
  - Ataques disponíveis
  - Descrição do Pokémon
  - Status de captura (futuro)

**0. Exit** 🚪
- Encerra o jogo
- Salva progresso automaticamente se necessário

---

## 🎮 Fluxo Principal do Jogo

### 🚀 Inicialização

```
FUNÇÃO iniciar_jogo(nome_save: string) -> Pokemon
    ENTRADA: nome do arquivo de save
    SAÍDA: Pokemon inicial do jogador
    
    1. Exibir diálogo introdutório (contexto da aventura)
    2. Apresentar opções de Pokémon inicial (nível 1):
       - Cada um com tipos diferentes
       - Estatísticas balanceadas
    3. Jogador seleciona seu starter
    4. Criar arquivo de save
    5. Retornar pokemon selecionado com estatísticas iniciais
```

### 🔁 Loop Principal

```
FUNÇÃO main()
    1. pokemon = iniciar_jogo(nome_save)
    2. andar_atual = 1
    3. carteira = 100 (dinheiro inicial)
    4. bolsa = [Poção x3] (itens iniciais)
    
    5. ENQUANTO verdadeiro:
        a. resultado = tentar_avancar_andar(andar_atual, pokemon)
        
        b. SE resultado == SUCESSO:
            - andar_atual++
            - recompensas = calcular_recompensas(andar)
            - carteira += recompensas.dinheiro
            - pokemon.xp += recompensas.experiencia
            - verificar_nivel_up(pokemon)
            - fase_base(pokemon, carteira, bolsa)
            - salvar_progresso(nome_save, andar_atual, pokemon)
            
        c. SENÃO:
            - exibir_dialogo(GAME_OVER)
            - atualizar_estatisticas(andar_atual, pokemon)
            - exibir_menu_game_over()
            - ENCERRAR ou VOLTAR ao menu
```

---

## 🏔️ Sistema de Andares

### 📈 Progressão de Andar

O jogo é estruturado em andares infinitos, onde cada andar aumenta progressivamente a dificuldade.

```
FUNÇÃO tentar_avancar_andar(andar: int, pokemon: Pokemon) -> bool
    ENTRADA: 
        - andar: nível atual (1, 2, 3, ...)
        - pokemon: pokemon do jogador
    SAÍDA: true se sobreviveu ao andar, false se morreu
    
    FLUXO:
    ╔════════════════════════════╗
    ║   ESTRUTURA DE UM ANDAR    ║
    ╚════════════════════════════╝
    
    1. 🎬 Diálogo de Contexto
       - Narrativa do andar
       - Dicas sobre inimigos
    
    2. ⚔️ Batalha Obrigatória #1
       - inimigo = selecionar_pokemon(andar)
       - SE perder: RETORNAR false (Game Over)
       - SE vencer: ganhar recompensas
    
    3. 💬 Diálogo Intermediário
       - Progresso da história
       - Informações sobre o próximo desafio
    
    4. ⚔️ Batalha Obrigatória #2
       - inimigo = selecionar_pokemon(andar)
       - SE perder: RETORNAR false (Game Over)
       - SE vencer: ganhar recompensas
    
    5. 🎲 Sistema de Risco/Recompensa
       contador_risco = 0
       
       ENQUANTO jogador escolher "Desafiar mais um Pokémon":
           - nivel_batalha = andar + random(0, contador_risco)
           - contador_risco++
           - recompensa_multiplicador = 1.0 + (contador_risco * 0.3)
           
           - resultado = batalhar(nivel_batalha, pokemon)
           - SE vitória:
               recompensas *= recompensa_multiplicador
               oferecer_continuar_ou_parar()
           - SE derrota:
               RETORNAR false (Game Over)
    
    6. ✅ Andar Completo
       RETORNAR true
```

### 🎯 Escalonamento de Dificuldade

```
REGRAS DE ESCALONAMENTO:

Nível do Inimigo:
    base_level = andar_atual
    bonus_risco = contador_desafios_extras
    nivel_final = base_level + random(0, bonus_risco)

Pool de Pokémon por Andar:
    Andar 1-2:   Caterpie, Weedle, Pidgey
    Andar 3-5:   Metapod, Kakuna, Pidgeotto, Rattata
    Andar 6-10:  Butterfree, Beedrill, Pidgeot, Raticate
    Andar 11+:   Pool completo de Pokémons evoluídos
    
Estatísticas dos Inimigos:
    HP_base = 50 + (andar * 10)
    Ataque_base = 10 + (andar * 2)
    Defesa_base = 8 + (andar * 1.5)
```

---

## ⚔️ Sistema de Batalha

### 🎲 Estrutura de Combate por Turnos

```
FUNÇÃO batalhar(nivel: int, pokemon_jogador: Pokemon) -> bool
    ENTRADA:
        - nivel: dificuldade da batalha
        - pokemon_jogador: pokemon do jogador
    SAÍDA: true se venceu/fugiu vivo, false se morreu
    
    ╔═══════════════════════════════╗
    ║   INÍCIO DA BATALHA           ║
    ╚═══════════════════════════════╝
    
    1. 🎭 Seleção de Inimigo
       inimigo = selecionar_pokemon_aleatorio(nivel)
       exibir_tela_batalha(pokemon_jogador, inimigo)
    
    2. ⚡ Determinar Ordem de Turno
       SE pokemon_jogador.velocidade > inimigo.velocidade:
           jogador_comeca = true
       SENÃO SE pokemon_jogador.velocidade == inimigo.velocidade:
           jogador_comeca = random_boolean()
       SENÃO:
           jogador_comeca = false
       
       SE NOT jogador_comeca:
           turno_inimigo(inimigo, pokemon_jogador)
           SE pokemon_jogador.hp <= 0: 
               exibir_mensagem("Você foi nocauteado!")
               RETORNAR false
    
    3. 🔄 Loop de Combate
       turno = 1
       ENQUANTO ambos_vivos:
           
           ┌─────────────────────────┐
           │   TURNO DO JOGADOR      │
           └─────────────────────────┘
           
           exibir_status_batalha()
           acao = menu_batalha()
           
           EXECUTAR acao:
               CASO ATACAR:
                   ataque = escolher_ataque()
                   resultado = calcular_dano(pokemon_jogador, inimigo, ataque)
                   inimigo.hp -= resultado.dano
                   exibir_resultado_ataque(resultado)
                   
                   SE inimigo.hp <= 0:
                       exibir_mensagem("Vitória!")
                       recompensas = calcular_recompensas(nivel)
                       RETORNAR true
               
               CASO USAR_ITEM:
                   item = escolher_item_bolsa()
                   SE item existe:
                       aplicar_item(pokemon_jogador, item)
                       remover_item_bolsa(item)
                   SENÃO:
                       exibir_mensagem("Sem itens!")
                       continuar (não conta como turno)
               
               CASO FUGIR:
                   chance_fuga = calcular_chance_fuga()
                   SE random() < chance_fuga:
                       exibir_mensagem("Você fugiu!")
                       carteira = carteira / 2
                       RETORNAR true
                   SENÃO:
                       exibir_mensagem("Não conseguiu fugir!")
                       (inimigo ataca)
           
           ┌─────────────────────────┐
           │   TURNO DO INIMIGO      │
           └─────────────────────────┘
           
           turno_inimigo(inimigo, pokemon_jogador)
           
           SE pokemon_jogador.hp <= 0:
               exibir_mensagem("Você foi derrotado!")
               RETORNAR false
           
           turno++
```

### 💥 Sistema de Tipos e Dano

O combate utiliza um sistema de tipos baseado em fraquezas e resistências.

```
TABELA DE EFETIVIDADE:

Fogo:
    ✓ Super efetivo contra: Planta, Gelo (1.3x)
    ✗ Pouco efetivo contra: Água, Fogo (0.7x)
    = Neutro: demais tipos (1.0x)

Água:
    ✓ Super efetivo contra: Fogo, Terra (1.3x)
    ✗ Pouco efetivo contra: Planta, Água (0.7x)
    = Neutro: demais tipos (1.0x)

Planta:
    ✓ Super efetivo contra: Água, Terra (1.3x)
    ✗ Pouco efetivo contra: Fogo, Planta (0.7x)
    = Neutro: demais tipos (1.0x)

Normal:
    = Neutro contra todos (1.0x)
```

### 🧮 Cálculo de Dano

```
FUNÇÃO calcular_dano(atacante: Pokemon, defensor: Pokemon, ataque: Movimento) -> ResultadoAtaque

    ESTRUTURA ResultadoAtaque:
        - dano: int
        - critico: bool
        - efetividade: float
        - acertou: bool
    
    CÁLCULO:
    
    1. Verificar Acerto
       chance_acerto = ataque.precisao
       SE random(0, 100) > chance_acerto:
           RETORNAR ResultadoAtaque(0, false, 1.0, false)
    
    2. Calcular Dano Base
       dano_base = ((atacante.ataque * ataque.poder) / defensor.defesa) / 2
    
    3. Aplicar Multiplicador de Tipo
       efetividade = consultar_tabela_tipos(ataque.tipo, defensor.tipo)
       dano_base *= efetividade
    
    4. Verificar Crítico (5% de chance)
       SE random(0, 100) < 5:
           dano_base *= 1.5
           critico = true
    
    5. Adicionar Variação Aleatória (±10%)
       variacao = random(0.9, 1.1)
       dano_final = floor(dano_base * variacao)
    
    RETORNAR ResultadoAtaque(dano_final, critico, efetividade, true)
```

### 🤖 Inteligência Artificial do Inimigo

```
FUNÇÃO turno_inimigo(inimigo: Pokemon, alvo: Pokemon)
    
    ESTRATÉGIA:
    
    1. Avaliar Situação
       hp_percent = (inimigo.hp / inimigo.hp_max) * 100
    
    2. Escolher Ataque
       ataques_disponiveis = inimigo.movimentos
       
       SE hp_percent < 30 AND tem_ataque_cura:
           usar_ataque_cura()
       SENÃO:
           melhor_ataque = null
           melhor_dano_esperado = 0
           
           PARA CADA ataque EM ataques_disponiveis:
               efetividade = calcular_efetividade(ataque.tipo, alvo.tipo)
               dano_esperado = ataque.poder * efetividade
               
               SE dano_esperado > melhor_dano_esperado:
                   melhor_ataque = ataque
                   melhor_dano_esperado = dano_esperado
           
           executar_ataque(inimigo, alvo, melhor_ataque)
    
    3. Exibir Resultado
       mostrar_animacao_ataque()
       aplicar_dano(alvo)
```

---

## 🏠 Sistema de Base (Entre Andares)

Após completar um andar, o jogador chega a uma área segura onde pode se preparar para o próximo desafio.

### 🗺️ Menu da Base

```
FUNÇÃO fase_base(pokemon: Pokemon, carteira: int, bolsa: [Item])
    
    ┌─────────────────────────────┐
    │    🏠 ÁREA DE DESCANSO      │
    ├─────────────────────────────┤
    │ 1. 🛒 Vendedor              │
    │ 2. 😴 Descansar             │
    │ 3. 🎒 Ver Bolsa             │
    │ 4. 📊 Status do Pokémon     │
    │ 5. ➡️  Continuar Jornada    │
    └─────────────────────────────┘
    
    ENQUANTO não escolher "Continuar":
        opcao = obter_escolha_jogador()
        executar_opcao(opcao)
```

### 🛒 Vendedor

```
OPÇÃO vendedor:
    
    CATALOGO DE ITENS:
    ┌────────────────────────────────────┐
    │ Item          │ Efeito    │ Preço  │
    ├────────────────────────────────────┤
    │ Poção         │ +50 HP    │ $30    │
    │ Super Poção   │ +100 HP   │ $60    │
    │ Hyper Poção   │ HP Cheio  │ $120   │
    │ Reviver       │ Revive    │ $200   │
    │ Elixir        │ +20 todos │ $100   │
    └────────────────────────────────────┘
    
    ENQUANTO não sair:
        exibir_catalogo()
        exibir_dinheiro(carteira)
        
        acao = menu_vendedor()
        
        CASO acao:
            COMPRAR:
                item = selecionar_item()
                
                SE carteira >= item.preco:
                    carteira -= item.preco
                    bolsa.adicionar(item)
                    exibir_mensagem("Item comprado!")
                SENÃO:
                    exibir_mensagem("💰 Dinheiro insuficiente!")
            
            VENDER:
                (funcionalidade futura)
                exibir_mensagem("Em breve!")
            
            CONVERSAR:
                dialogo = dialogo_aleatorio_vendedor()
                exibir_dialogo(dialogo)
                
                Exemplos de diálogos:
                - "Os Pokémons ficam mais fortes a cada andar!"
                - "Dizem que no andar 50 há um Pokémon lendário..."
                - "Não esqueça de descansar antes de continuar!"
            
            SAIR:
                RETORNAR ao menu_base
```

### 😴 Descansar

```
OPÇÃO descansar:
    exibir_animacao_descanso()
    pokemon.hp = pokemon.hp_max
    pokemon.status = NORMAL (remove queimadura, paralisia, etc)
    
    exibir_mensagem("💚 Seu Pokémon está completamente recuperado!")
    aguardar_confirmacao()
```

### 🎒 Ver Bolsa

```
OPÇÃO ver_bolsa:
    exibir_inventario(bolsa)
    
    ┌─────────────────────────────┐
    │    🎒 SEU INVENTÁRIO        │
    ├─────────────────────────────┤
    │ Poção x3                    │
    │ Super Poção x1              │
    │ Reviver x1                  │
    │                             │
    │ [U] Usar  [S] Sair          │
    └─────────────────────────────┘
    
    SE escolher_usar:
        item = selecionar_item()
        SE item.tipo == CURATIVO:
            aplicar_item(pokemon, item)
            remover_item(bolsa, item)
        SENÃO:
            exibir_mensagem("Só pode usar fora de batalha!")
```

### 📊 Status do Pokémon

```
OPÇÃO status_pokemon:
    exibir_ficha_completa(pokemon)
    
    ╔═══════════════════════════════════╗
    ║  🔥 CHARIZARD  ║  Nível: 15       ║
    ╠═══════════════════════════════════╣
    ║  HP:    120/150  [████████░░]     ║
    ║  XP:    450/600  [███████░░░]     ║
    ╠═══════════════════════════════════╣
    ║  ⚔️  Ataque:  45                  ║
    ║  🛡️  Defesa:  38                  ║
    ║  ⚡ Velocidade: 52                ║
    ╠═══════════════════════════════════╣
    ║  ATAQUES:                         ║
    ║  • Ember (Fogo) - 40 poder        ║
    ║  • Scratch (Normal) - 30 poder    ║
    ╚═══════════════════════════════════╝
```

### ➡️ Continuar Jornada

```
OPÇÃO continuar:
    exibir_mensagem("Preparado para o próximo desafio?")
    confirmacao = aguardar_confirmacao()
    
    SE confirmacao:
        exibir_transicao_andar()
        RETORNAR ao loop_principal
    SENÃO:
        RETORNAR ao menu_base
```

---

## 💾 Sistema de Persistência

### 📂 Estrutura de Save

```
ESTRUTURA SaveData:
    metadados:
        - nome_save: string
        - data_criacao: timestamp
        - ultima_jogada: timestamp
        - tempo_total: int (segundos)
    
    progresso:
        - andar_atual: int
        - andares_maximos: int (record)
    
    pokemon:
        - id: int
        - nome: string
        - nivel: int
        - xp_atual: int
        - xp_proximo_nivel: int
        - hp_atual: int
        - hp_max: int
        - ataque: int
        - defesa: int
        - velocidade: int
        - tipo_primario: TipoPokemon
        - tipo_secundario: TipoPokemon (opcional)
        - movimentos: [Movimento] (até 4)
        - status: StatusCondition (normal, queimado, etc)
    
    inventario:
        - carteira: int
        - bolsa: [Item]
        - capacidade_bolsa: int
    
    estatisticas:
        - batalhas_totais: int
        - batalhas_vencidas: int
        - pokemon_derrotados: int
        - vezes_morreu: int
        - dinheiro_total_ganho: int
        - dano_total_causado: int
        - dano_total_recebido: int
    
    achievements:
        - conquistas_desbloqueadas: [Achievement]
        - progresso_conquistas: {achievement_id: progresso}
    
    pokedex:
        - pokemon_encontrados: [int] (IDs)
        - pokemon_derrotados: [int] (IDs)
        - pokemon_capturados: [int] (IDs) (futuro)
```

### 💿 Operações de Save/Load

```
FUNÇÃO salvar_progresso(dados: SaveData) -> bool
    TRY:
        1. Serializar dados para formato JSON ou binário
        2. Criar backup do save anterior (se existir)
        3. Escrever novo arquivo de save
        4. Verificar integridade do arquivo
        5. Atualizar timestamp de última jogada
        6. RETORNAR true
    
    CATCH erro:
        restaurar_backup()
        exibir_erro("Erro ao salvar!")
        RETORNAR false

FUNÇÃO carregar_save(nome: string) -> SaveData
    TRY:
        1. Verificar se arquivo existe
        2. Ler arquivo
        3. Desserializar dados
        4. Validar integridade dos dados
        5. RETORNAR SaveData
    
    CATCH erro:
        tentar_recuperar_backup()
        SE falhar:
            exibir_erro("Save corrompido!")
            RETORNAR null

FUNÇÃO listar_saves() -> [SaveInfo]
    1. Buscar todos os arquivos .save
    2. Ler metadados de cada save
    3. Ordenar por data de modificação
    4. RETORNAR lista formatada:
    
    ┌────────────────────────────────────────┐
    │ SAVES DISPONÍVEIS                      │
    ├────────────────────────────────────────┤
    │ 1. Aventura_Principal                  │
    │    Andar: 15 | Nível: 20 | 5h 30min   │
    │                                        │
    │ 2. Teste_Rapido                        │
    │    Andar: 3 | Nível: 8 | 45min        │
    └────────────────────────────────────────┘

FUNÇÃO criar_save(nome: string) -> bool
    SE save_existe(nome):
        exibir_mensagem("Save já existe! Sobrescrever?")
        SE not confirmar():
            RETORNAR false
    
    dados_iniciais = gerar_save_novo()
    RETORNAR salvar_progresso(dados_iniciais)
```

---

## 💬 Sistema de Diálogos

### 📜 Tipos de Diálogo

```
ENUM DialogoTipo:
    - INTRODUCAO
    - ANDAR_CONTEXTO
    - ANDAR_INTERMEDIARIO
    - VITORIA_BATALHA
    - DERROTA_BATALHA
    - GAME_OVER
    - NPC_VENDEDOR
    - NPC_MISTERIOSO
    - TUTORIAL
    - EVOLUCAO
```

### 💭 Sistema de Narrativa

```
FUNÇÃO exibir_dialogo(tipo: DialogoTipo, contexto: dict)
    
    dialogo = buscar_dialogo(tipo, contexto)
    
    ┌─────────────────────────────────────┐
    │  👤 Narrador                        │
    ├─────────────────────────────────────┤
    │  Você chegou ao andar {andar}.      │
    │  O ar fica mais denso...            │
    │  Pokémons mais poderosos habitam    │
    │  estas terras.                      │
    │                                     │
    │  [Pressione qualquer tecla]         │
    └─────────────────────────────────────┘
    
    exibir_texto_gradualmente(dialogo.texto, velocidade=50)
    aguardar_entrada()
    
    SE dialogo.tem_escolhas:
        escolha = exibir_menu_escolhas(dialogo.opcoes)
        RETORNAR escolha

EXEMPLOS DE DIÁLOGOS:

Andar 1:
    "Sua jornada começa aqui. Pokémons selvagens 
    aguardam por você. Mostre sua coragem!"

Andar 5:
    "Você já percorreu um longo caminho. Os desafios
    ficam mais difíceis, mas as recompensas também!"

Andar 10:
    "Poucos treinadores chegaram até aqui. Você está
    se tornando uma lenda!"

Andar 25:
    "O ar está carregado de energia. Pokémons lendários
    podem estar próximos..."

Game Over:
    "Sua jornada termina aqui... mas toda derrota é
    uma lição. Tente novamente, treinador!"
```

---

## 🎯 Sistema de Conquistas (Achievements)

### 🏆 Categorias de Conquistas

```
ESTRUTURA Achievement:
    - id: string
    - nome: string
    - descricao: string
    - icone: string
    - tipo: TipoConquista
    - progresso_atual: int
    - progresso_necessario: int
    - recompensa: Recompensa
    - desbloqueado: bool
    - data_desbloqueio: timestamp

CONQUISTAS DISPONÍVEIS:

🌟 Progressão:
    ├─ "Primeira Vitória" - Vença sua primeira batalha
    ├─ "Aventureiro" - Alcance o andar 5
    ├─ "Explorador" - Alcance o andar 10
    ├─ "Mestre" - Alcance o andar 25
    └─ "Lenda" - Alcance o andar 50

⚔️ Combate:
    ├─ "Novato" - Vença 10 batalhas
    ├─ "Guerreiro" - Vença 50 batalhas
    ├─ "Campeão" - Vença 100 batalhas
    ├─ "Crítico!" - Cause 10 golpes críticos
    └─ "Efetivo!" - Use ataques super efetivos 50 vezes

💰 Economia:
    ├─ "Primeiros Passos" - Acumule $500
    ├─ "Rico" - Acumule $5000
    ├─ "Milionário" - Acumule $50000
    └─ "Gastador" - Gaste $10000 na loja

🎲 Especiais:
    ├─ "Sobrevivente" - Vença com menos de 10 HP
    ├─ "Sortudo" - Vença 5 batalhas consecutivas
    ├─ "Arriscado" - Complete um andar com 5+ batalhas extras
    ├─ "Imortal" - Alcance andar 10 sem morrer
    └─ "Persistente" - Jogue por 10 horas

📖 Pokédex:
    ├─ "Colecionador" - Encontre 10 espécies diferentes
    ├─ "Pesquisador" - Encontre 25 espécies diferentes
    └─ "Professor" - Encontre 50 espécies diferentes
```

### 🎁 Sistema de Recompensas

```
FUNÇÃO verificar_conquistas(evento: Evento, dados: SaveData)
    
    conquistas_desbloqueadas = []
    
    PARA CADA achievement EM lista_conquistas:
        SE not achievement.desbloqueado:
            atualizar_progresso(achievement, evento, dados)
            
            SE achievement.progresso_atual >= achievement.progresso_necessario:
                desbloquear_conquista(achievement)
                aplicar_recompensa(achievement.recompensa)
                conquistas_desbloqueadas.add(achievement)
    
    SE conquistas_desbloqueadas.length > 0:
        exibir_popup_conquistas(conquistas_desbloqueadas)

FUNÇÃO desbloquear_conquista(achievement: Achievement)
    achievement.desbloqueado = true
    achievement.data_desbloqueio = agora()
    
    ╔═══════════════════════════════════╗
    ║     🏆 CONQUISTA DESBLOQUEADA!    ║
    ╠═══════════════════════════════════╣
    ║  {achievement.nome}                ║
    ║  {achievement.descricao}           ║
    ║                                   ║
    ║  Recompensa: {recompensa}
    ║  Recompensa: {recompensa}         ║
    ╚═══════════════════════════════════╝
    
    tocar_som_conquista()
    salvar_progresso()
```

---

## 📖 Sistema de Pokédex

### 📊 Estrutura da Pokédex

```
ESTRUTURA EntradaPokedex:
    - pokemon_id: int
    - nome: string
    - numero_pokedex: int
    - tipos: [TipoPokemon]
    - descricao: string
    - altura: float
    - peso: float
    - estatisticas_base:
        * hp: int
        * ataque: int
        * defesa: int
        * velocidade: int
    - ataques_aprendiveis: [Movimento]
    - encontrado: bool
    - derrotado: bool
    - vezes_encontrado: int
    - vezes_derrotado: int
    - primeira_vez: timestamp

FUNÇÃO exibir_pokedex()
    
    ╔════════════════════════════════════════╗
    ║         📖 POKÉDEX                     ║
    ║    Descobertos: 15/150                 ║
    ╠════════════════════════════════════════╣
    ║                                        ║
    ║  #001 ??? [Não encontrado]             ║
    ║  #002 ??? [Não encontrado]             ║
    ║  #003 ??? [Não encontrado]             ║
    ║  #004 Charmander ✓                     ║
    ║  #005 Charmeleon ✓                     ║
    ║  #006 ??? [Não encontrado]             ║
    ║  #007 Squirtle ✓                       ║
    ║                                        ║
    ║  [Selecione para ver detalhes]         ║
    ╚════════════════════════════════════════╝

FUNÇÃO exibir_detalhes_pokemon(id: int)
    entrada = buscar_entrada(id)
    
    SE not entrada.encontrado:
        exibir_mensagem("Você ainda não encontrou este Pokémon!")
        RETORNAR
    
    ╔════════════════════════════════════════╗
    ║  #004 CHARMANDER                       ║
    ╠════════════════════════════════════════╣
    ║  Tipo: 🔥 Fogo                         ║
    ║  Altura: 0.6m  |  Peso: 8.5kg          ║
    ╠════════════════════════════════════════╣
    ║  "Um Pokémon réptil com uma chama     ║
    ║  em sua cauda que indica sua           ║
    ║  força vital."                         ║
    ╠════════════════════════════════════════╣
    ║  ESTATÍSTICAS BASE:                    ║
    ║  HP:        39  [███░░░░░░░]           ║
    ║  Ataque:    52  [█████░░░░░]           ║
    ║  Defesa:    43  [████░░░░░░]           ║
    ║  Velocidade: 65 [██████░░░░]           ║
    ╠════════════════════════════════════════╣
    ║  ATAQUES:                              ║
    ║  • Ember (Fogo) - Poder: 40            ║
    ║  • Scratch (Normal) - Poder: 40        ║
    ║  • Growl (Normal) - Diminui Ataque     ║
    ╠════════════════════════════════════════╣
    ║  📊 SEUS REGISTROS:                    ║
    ║  Encontrado: 3 vezes                   ║
    ║  Derrotado: 2 vezes                    ║
    ║  Primeira vez: 15/12/2025              ║
    ╚════════════════════════════════════════╝
```

---

## 📊 Objetos e Estruturas de Dados

### 🐉 Classe Pokemon

```
CLASSE Pokemon:
    
    ATRIBUTOS BÁSICOS:
        - id: int (único identificador)
        - nome: string
        - numero_pokedex: int
        - nivel: int (1-100)
        
    ESTATÍSTICAS:
        - hp_atual: int
        - hp_max: int
        - ataque: int
        - defesa: int
        - velocidade: int
        - xp_atual: int
        - xp_proximo_nivel: int
    
    TIPOS:
        - tipo_primario: TipoPokemon
        - tipo_secundario: TipoPokemon (null se mono-tipo)
    
    MOVIMENTOS:
        - movimentos: [Movimento] (máximo 4)
        - pp_atual: [int] (usos restantes de cada ataque)
        - pp_max: [int] (usos máximos)
    
    STATUS:
        - condicao: StatusCondition (Normal, Queimado, Paralisado, etc)
        - turnos_status: int
    
    ────────────────────────────────────
    
    MÉTODOS:
    
    atacar(alvo: Pokemon, movimento: Movimento) -> ResultadoAtaque
        1. Verificar se pode atacar (status, PP)
        2. Calcular dano
        3. Aplicar dano ao alvo
        4. Reduzir PP do movimento
        5. Retornar resultado
    
    receber_dano(dano: int, tipo_ataque: TipoPokemon) -> void
        1. Aplicar dano
        2. Verificar se desmaiou
        3. Atualizar HP
    
    usar_item(item: Item) -> bool
        1. Verificar se item é aplicável
        2. Aplicar efeito do item
        3. Atualizar estatísticas
        4. Retornar sucesso/falha
    
    ganhar_xp(xp: int) -> bool
        1. Adicionar XP
        2. Verificar level up
        3. SE level up:
            - Aumentar estatísticas
            - Verificar novos ataques
            - Verificar evolução
            - RETORNAR true
        4. RETORNAR false
    
    evoluir() -> Pokemon
        1. Verificar critérios de evolução
        2. SE pode evoluir:
            - Criar novo Pokemon evoluído
            - Transferir dados relevantes
            - Exibir animação de evolução
            - RETORNAR pokemon_evoluido
        3. RETORNAR null
    
    esta_vivo() -> bool
        RETORNAR hp_atual > 0
    
    pode_atacar() -> bool
        SE condicao == PARALISADO:
            RETORNAR random() > 0.25 (75% chance)
        SE condicao == CONGELADO:
            RETORNAR random() > 0.80 (20% chance)
        RETORNAR true
    
    aplicar_efeito_status() -> int
        dano = 0
        SE condicao == QUEIMADO:
            dano = hp_max / 16
        SE condicao == ENVENENADO:
            dano = hp_max / 8
        hp_atual -= dano
        RETORNAR dano
    
    calcular_estatisticas(nivel: int) -> void
        # Fórmula baseada em Pokémon
        hp_max = floor(((2 * base_hp + 31) * nivel) / 100) + nivel + 10
        ataque = floor(((2 * base_ataque + 31) * nivel) / 100) + 5
        defesa = floor(((2 * base_defesa + 31) * nivel) / 100) + 5
        velocidade = floor(((2 * base_velocidade + 31) * nivel) / 100) + 5
```

### 🎯 Classe Movimento

```
CLASSE Movimento:
    
    ATRIBUTOS:
        - id: int
        - nome: string
        - tipo: TipoPokemon
        - categoria: CategoriaMovimento (Físico, Especial, Status)
        - poder: int (0 se status)
        - precisao: int (0-100)
        - pp: int (pontos de poder - usos máximos)
        - prioridade: int (ordem de ataque)
        - efeito_secundario: EfeitoSecundario (optional)
        - chance_efeito: float (0.0-1.0)
        - descricao: string
    
    ────────────────────────────────────
    
    MÉTODOS:
    
    executar(usuario: Pokemon, alvo: Pokemon) -> ResultadoAtaque
        resultado = ResultadoAtaque()
        
        # Verificar acerto
        SE random(0, 100) > precisao:
            resultado.acertou = false
            RETORNAR resultado
        
        # Calcular dano
        SE categoria != STATUS:
            resultado.dano = calcular_dano(usuario, alvo)
        
        # Aplicar efeito secundário
        SE tem_efeito_secundario AND random() < chance_efeito:
            aplicar_efeito(alvo, efeito_secundario)
            resultado.efeito_aplicado = true
        
        RETORNAR resultado
    
    pode_usar() -> bool
        RETORNAR pp > 0

EXEMPLOS DE MOVIMENTOS:

Ember (Brasa):
    - Tipo: Fogo
    - Categoria: Especial
    - Poder: 40
    - Precisão: 100%
    - PP: 25
    - Efeito: 10% de chance de queimar

Scratch (Arranhão):
    - Tipo: Normal
    - Categoria: Físico
    - Poder: 40
    - Precisão: 100%
    - PP: 35
    - Efeito: Nenhum

Water Gun (Pistola d'Água):
    - Tipo: Água
    - Categoria: Especial
    - Poder: 40
    - Precisão: 100%
    - PP: 25
    - Efeito: Nenhum

Tackle (Investida):
    - Tipo: Normal
    - Categoria: Físico
    - Poder: 35
    - Precisão: 95%
    - PP: 35
    - Efeito: Nenhum
```

### 💊 Classe Item

```
CLASSE Item:
    
    ATRIBUTOS:
        - id: int
        - nome: string
        - tipo: TipoItem
        - efeito_valor: int
        - preco_compra: int
        - preco_venda: int
        - descricao: string
        - icone: string
        - pode_usar_batalha: bool
        - pode_usar_fora_batalha: bool
    
    ────────────────────────────────────
    
    MÉTODOS:
    
    usar(alvo: Pokemon) -> ResultadoItem
        resultado = ResultadoItem()
        
        CASO tipo:
            POCAO:
                hp_recuperado = min(efeito_valor, alvo.hp_max - alvo.hp_atual)
                alvo.hp_atual += hp_recuperado
                resultado.sucesso = true
                resultado.mensagem = f"Recuperou {hp_recuperado} HP!"
            
            SUPER_POCAO:
                hp_recuperado = min(efeito_valor, alvo.hp_max - alvo.hp_atual)
                alvo.hp_atual += hp_recuperado
                resultado.sucesso = true
                resultado.mensagem = f"Recuperou {hp_recuperado} HP!"
            
            REVIVER:
                SE alvo.hp_atual <= 0:
                    alvo.hp_atual = alvo.hp_max / 2
                    alvo.condicao = NORMAL
                    resultado.sucesso = true
                    resultado.mensagem = "Pokémon revivido!"
                SENÃO:
                    resultado.sucesso = false
                    resultado.mensagem = "Pokémon já está vivo!"
            
            ELIXIR:
                alvo.ataque += efeito_valor
                alvo.defesa += efeito_valor
                alvo.velocidade += efeito_valor
                resultado.sucesso = true
                resultado.mensagem = "Todas as stats aumentaram!"
                resultado.temporario = true
            
            CURA_STATUS:
                alvo.condicao = NORMAL
                alvo.turnos_status = 0
                resultado.sucesso = true
                resultado.mensagem = "Status curado!"
        
        RETORNAR resultado

CATALOGO COMPLETO:

💚 Curativos:
    Poção: +50 HP ($30)
    Super Poção: +100 HP ($60)
    Hyper Poção: HP completo ($120)
    Poção Máxima: HP completo ($200)

💜 Revivers:
    Reviver: Revive com 50% HP ($200)
    Reviver Máximo: Revive com HP completo ($500)

💙 Status:
    Antídoto: Cura envenenamento ($50)
    Antiqueimadura: Cura queimadura ($50)
    Antiparalisia: Cura paralisia ($50)
    Cura Total: Cura qualquer status ($100)

⭐ Buffs:
    Elixir: +20 todas stats (temporário) ($100)
    X-Attack: +30 ataque (temporário) ($80)
    X-Defense: +30 defesa (temporário) ($80)
    X-Speed: +30 velocidade (temporário) ($80)
```

---

## 🎮 Sistema de Experiência e Level Up

### 📈 Progressão de Nível

```
FUNÇÃO calcular_xp_necessario(nivel: int) -> int
    # Fórmula de crescimento médio
    RETORNAR floor(4 * (nivel ^ 3) / 5)

EXEMPLOS:
    Nível 1 → 2:   8 XP
    Nível 2 → 3:   27 XP
    Nível 5 → 6:   216 XP
    Nível 10 → 11: 800 XP
    Nível 20 → 21: 6400 XP

FUNÇÃO ganhar_xp(pokemon: Pokemon, xp: int) -> LevelUpResult
    pokemon.xp_atual += xp
    niveis_ganhos = 0
    novos_ataques = []
    
    ENQUANTO pokemon.xp_atual >= pokemon.xp_proximo_nivel:
        pokemon.xp_atual -= pokemon.xp_proximo_nivel
        pokemon.nivel++
        niveis_ganhos++
        
        # Aumentar estatísticas
        aumento_stats = calcular_aumento_stats(pokemon)
        aplicar_aumento_stats(pokemon, aumento_stats)
        
        # Verificar novos ataques
        ataque_novo = verificar_aprendizado(pokemon.nivel)
        SE ataque_novo:
            novos_ataques.add(ataque_novo)
        
        # Atualizar XP necessário
        pokemon.xp_proximo_nivel = calcular_xp_necessario(pokemon.nivel)
        
        # Verificar evolução
        SE pode_evoluir(pokemon):
            pokemon_evoluido = evoluir_pokemon(pokemon)
            RETORNAR LevelUpResult(niveis_ganhos, novos_ataques, pokemon_evoluido)
    
    RETORNAR LevelUpResult(niveis_ganhos, novos_ataques, null)

FUNÇÃO calcular_aumento_stats(pokemon: Pokemon) -> StatIncrease
    # Baseado nas stats base do Pokemon
    aumento = StatIncrease()
    
    aumento.hp = random(2, 5) + floor(pokemon.base_hp / 20)
    aumento.ataque = random(1, 3) + floor(pokemon.base_ataque / 20)
    aumento.defesa = random(1, 3) + floor(pokemon.base_defesa / 20)
    aumento.velocidade = random(1, 3) + floor(pokemon.base_velocidade / 20)
    
    RETORNAR aumento
```

### ✨ Sistema de Evolução

```
FUNÇÃO verificar_evolucao(pokemon: Pokemon) -> EvolucaoInfo
    evolucao = buscar_evolucao(pokemon.id)
    
    SE not evolucao:
        RETORNAR null
    
    CASO evolucao.tipo:
        NIVEL:
            SE pokemon.nivel >= evolucao.nivel_necessario:
                RETORNAR evolucao
        
        ITEM:
            SE tem_item(evolucao.item_necessario):
                RETORNAR evolucao
        
        AMIZADE:
            SE pokemon.amizade >= evolucao.amizade_necessaria:
                RETORNAR evolucao
    
    RETORNAR null

FUNÇÃO evoluir_pokemon(pokemon: Pokemon) -> Pokemon
    evolucao = verificar_evolucao(pokemon)
    
    SE not evolucao:
        RETORNAR pokemon
    
    # Exibir sequência de evolução
    ╔════════════════════════════════════╗
    ║    ✨ O QUE? ✨                    ║
    ║                                    ║
    ║    {pokemon.nome} está evoluindo!  ║
    ╚════════════════════════════════════╝
    
    exibir_animacao_evolucao()
    
    # Criar pokemon evoluído
    pokemon_evoluido = Pokemon(evolucao.pokemon_evoluido_id)
    
    # Transferir dados
    pokemon_evoluido.nivel = pokemon.nivel
    pokemon_evoluido.xp_atual = pokemon.xp_atual
    pokemon_evoluido.movimentos = pokemon.movimentos
    
    # Recalcular stats com bases novas
    pokemon_evoluido.calcular_estatisticas(pokemon.nivel)
    pokemon_evoluido.hp_atual = pokemon_evoluido.hp_max
    
    ╔════════════════════════════════════╗
    ║    🎉 PARABÉNS! 🎉                 ║
    ║                                    ║
    ║    {pokemon.nome} evoluiu para     ║
    ║    {pokemon_evoluido.nome}!        ║
    ║                                    ║
    ║    Novas stats:                    ║
    ║    HP: {pokemon_evoluido.hp_max}   ║
    ║    ATK: {pokemon_evoluido.ataque}  ║
    ║    DEF: {pokemon_evoluido.defesa}  ║
    ╚════════════════════════════════════╝
    
    aguardar_confirmacao()
    RETORNAR pokemon_evoluido

EXEMPLOS DE EVOLUÇÃO:

Charmander → Charmeleon (Nível 16)
Charmeleon → Charizard (Nível 36)
Squirtle → Wartortle (Nível 16)
Wartortle → Blastoise (Nível 36)
Bulbasaur → Ivysaur (Nível 16)
Ivysaur → Venusaur (Nível 32)
```

---

## 🎲 Sistema de Recompensas

### 💰 Cálculo de Recompensas

```
FUNÇÃO calcular_recompensas(inimigo: Pokemon, andar: int, bonus_risco: int) -> Recompensas
    
    recompensas = Recompensas()
    
    # XP Base
    xp_base = inimigo.nivel * 15
    multiplicador_andar = 1.0 + (andar * 0.1)
    multiplicador_risco = 1.0 + (bonus_risco * 0.3)
    
    recompensas.xp = floor(xp_base * multiplicador_andar * multiplicador_risco)
    
    # Dinheiro
    dinheiro_base = inimigo.nivel * 10
    recompensas.dinheiro = floor(dinheiro_base * multiplicador_andar * multiplicador_risco)
    
    # Chance de item (aumenta com andar)
    chance_item = min(0.15 + (andar * 0.02), 0.50)
    
    SE random() < chance_item:
        recompensas.item = sortear_item(andar)
    
    # Bônus especiais
    SE vitoria_perfeita (sem dano recebido):
        recompensas.xp *= 1.5
        recompensas.dinheiro *= 1.5
        recompensas.bonus = "Vitória Perfeita!"
    
    SE vitoria_rapida (menos de 5 turnos):
        recompensas.xp *= 1.25
        recompensas.bonus = "Vitória Rápida!"
    
    RETORNAR recompensas

FUNÇÃO sortear_item(andar: int) -> Item
    pool_itens = []
    
    # Itens básicos (sempre disponíveis)
    pool_itens.add({item: "Poção", peso: 50})
    
    # Itens intermediários (andar 5+)
    SE andar >= 5:
        pool_itens.add({item: "Super Poção", peso: 30})
        pool_itens.add({item: "Antídoto", peso: 20})
    
    # Itens avançados (andar 10+)
    SE andar >= 10:
        pool_itens.add({item: "Hyper Poção", peso: 15})
        pool_itens.add({item: "Reviver", peso: 10})
    
    # Itens raros (andar 20+)
    SE andar >= 20:
        pool_itens.add({item: "Elixir", peso: 5})
        pool_itens.add({item: "Reviver Máximo", peso: 3})
    
    RETORNAR sortear_ponderado(pool_itens)

EXEMPLO DE RECOMPENSAS:

Andar 1, sem risco:
    XP: 150
    Dinheiro: $100
    Item: Poção (15% chance)

Andar 5, bonus +2:
    XP: 450 (150 * 1.5 * 1.6)
    Dinheiro: $240 (100 * 1.5 * 1.6)
    Item: Super Poção (35% chance)

Andar 10, bonus +5, vitória perfeita:
    XP: 1800 (150 * 2.0 * 2.5 * 1.5)
    Dinheiro: $600 (100 * 2.0 * 2.5 * 1.5)
    Item: Hyper Poção (45% chance)
```

---

## 🎪 Estados do Jogo

### 🔄 Máquina de Estados

```
ENUM EstadoJogo:
    - MENU_PRINCIPAL
    - SELECAO_POKEMON
    - EXPLORACAO
    - BATALHA
    - BASE
    - INVENTARIO
    - POKEDEX
    - ACHIEVEMENTS
    - GAME_OVER
    - PAUSADO

CLASSE GerenciadorEstados:
    
    estado_atual: EstadoJogo
    estado_anterior: EstadoJogo
    pilha_estados: [EstadoJogo]
    
    transicionar(novo_estado: EstadoJogo):
        estado_anterior = estado_atual
        sair(estado_atual)
        entrar(novo_estado)
        estado_atual = novo_estado
    
    empilhar_estado(estado: EstadoJogo):
        pilha_estados.push(estado_atual)
        transicionar(estado)
    
    desempilhar_estado():
        SE pilha_estados.vazio():
            RETORNAR false
        estado = pilha_estados.pop()
        transicionar(estado)
        RETORNAR true
```

### 🔀 Diagrama de Transições

```
                    ┌──────────────────┐
                    │  MENU_PRINCIPAL  │
                    └────────┬─────────┘
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
          ▼                  ▼                  ▼
    ┌──────────┐    ┌──────────────┐    ┌────────────┐
    │ CARREGAR │    │ NOVO JOGO    │    │  POKEDEX   │
    │  SAVE    │    │              │    │ACHIEVEMENTS│
    └────┬─────┘    └──────┬───────┘    └────────────┘
         │                 │
         │                 ▼
         │         ┌───────────────┐
         │         │   SELECAO     │
         │         │   POKEMON     │
         │         └───────┬───────┘
         │                 │
         └─────────────────┼────────────────┐
                           │                │
                           ▼                ▼
                    ┌──────────────┐  ┌─────────┐
                    │  EXPLORACAO  │◄─┤  BASE   │
                    └──────┬───────┘  └────▲────┘
                           │               │
                           ▼               │
                    ┌──────────────┐       │
                    │   BATALHA    │       │
                    └──────┬───────┘       │
                           │               │
              ┌────────────┼────────────┐  │
              │            │            │  │
              ▼            ▼            │  │
        ┌──────────┐  ┌─────────┐      │  │
        │ VITÓRIA  │  │ DERROTA │      │  │
        └─────┬────┘  └────┬────┘      │  │
              │            │            │  │
              │            ▼            │  │
              │     ┌───────────┐      │  │
              │     │ GAME_OVER │      │  │
              │     └─────┬─────┘      │  │
              │           │            │  │
              │           └────────────┘  │
              │                           │
              └───────────────────────────┘
```

---

## 🛠️ Requisitos Técnicos

### 🏗️ Arquitetura do Sistema

```
pokegame/
├── 🐍 py/ (Motor Python)
│   ├── engine.py          # API principal
│   ├── pokemon.py         # Classe Pokemon
│   ├── batalha.py         # Sistema de combate
│   ├── movimento.py       # Classe Movimento
│   ├── item.py            # Sistema de itens
│   ├── tipos.py           # Tabela de tipos
│   ├── pokedex.py         # Sistema Pokédex
│   ├── achievements.py    # Conquistas
│   ├── save.py            # Persistência
│   └── dados/
│       ├── pokemons.json  # Database de Pokémons
│       ├── movimentos.json
│       ├── itens.json
│       └── dialogos.json
│
├── 💻 src/ (Interface C++)
│   ├── main.cpp           # Loop principal
│   ├── menu.cpp           # Menus
│   ├── batalha_ui.cpp     # Interface de batalha
│   ├── base_ui.cpp        # Interface da base
│   ├── pokedex_ui.cpp     # Interface Pokédex
│   └── utils.cpp          # Utilitários
│
├── 💾 saves/              # Arquivos de save
├── 📦 Dockerfile
├── 🔨 Makefile
└── 📖 README.md
```

### 🔧 Interface Python (engine.py)

```python
# API Principal do Motor

def inicializar_jogo() -> dict:
    """Inicializa novo jogo e retorna estado inicial"""
    
def selecionar_pokemon_inicial() -> list:
    """Retorna lista de starters disponíveis"""

def criar_pokemon(pokemon_id: int, nivel: int) -> dict:
    """Cria instância de um Pokemon"""

def iniciar_batalha(pokemon_jogador: dict, nivel: int) -> dict:
    """Inicia batalha e retorna estado inicial"""

def executar_turno_jogador(
    estado_batalha: dict,
    acao: str,
    parametros: dict
) -> dict:
    """Executa ação do jogador e retorna novo estado"""

def executar_turno_inimigo(estado_batalha: dict) -> dict:
    """IA do inimigo executa turno"""

def calcular_dano(
    atacante: dict,
    defensor: dict,
    movimento: dict
) -> dict:
    """Calcula dano e retorna resultado"""

def aplicar_item(pokemon: dict, item: dict) -> dict:
    """Aplica item e retorna novo estado do Pokemon"""

def ganhar_experiencia(pokemon: dict, xp: int) -> dict:
    """Adiciona XP e retorna resultado (level up, etc)"""

def salvar_jogo(nome: str, dados: dict) -> bool:
    """Salva progresso"""

def carregar_jogo(nome: str) -> dict:
    """Carrega save"""

def listar_saves() -> list:
    """Lista saves disponíveis"""

def obter_pokedex() -> dict:
    """Retorna dados da Pokédex"""

def obter_conquistas() -> dict:
    """Retorna conquistas"""

def verificar_conquistas(evento: dict) -> list:
    """Verifica e retorna conquistas desbloqueadas"""
```

### ⚙️ Interface C++ (main.cpp)

```cpp
// Loop Principal

int main() {
    py::scoped_interpreter guard{};
    
    // Importar módulo Python
    py::module_ engine = py::module_::import("engine");
    
    // Estado do jogo
    EstadoJogo estado = MENU_PRINCIPAL;
    SaveData save_atual;
    
    while (estado != SAIR) {
        switch (estado) {
            case MENU_PRINCIPAL:
                estado = menu_principal(engine);
                break;
            
            case NOVO_JOGO:
                save_atual = novo_jogo(engine);
                estado =EXPLORACAO;
                break;
            
            case EXPLORACAO:
                estado = loop_exploracao(engine, save_atual);
                break;
            
            case BATALHA:
                estado = loop_batalha(engine, save_atual);
                break;
            
            case BASE:
                estado = loop_base(engine, save_atual);
                break;
            
            // ... outros estados
        }
    }
    
    return 0;
}

// Sem uso de system()!
void limpar_tela() {
    // Usar sequências ANSI ou bibliotecas específicas
    std::cout << "\033[2J\033[1;1H";
}

void aguardar_entrada() {
    std::cout << "\nPressione ENTER para continuar...";
    std::cin.ignore();
    std::cin.get();
}
```

---

## 🎨 Considerações de Interface

### 📺 Layout de Tela

```
BATALHA:
╔════════════════════════════════════════════════╗
║  Andar 5 - Batalha #2                          ║
╠════════════════════════════════════════════════╣
║                                                ║
║   INIMIGO: Charmeleon  Nv. 18                  ║
║   HP: ████████████░░░░░  120/150               ║
║                                                ║
║   ═══════════════════════════════════          ║
║                                                ║
║   SEU: Squirtle  Nv. 15                        ║
║   HP: ██████████████░░  85/100                 ║
║   XP: ████████░░░░░░  450/600                  ║
║                                                ║
╠════════════════════════════════════════════════╣
║  O que fazer?                                  ║
║  1. ⚔️  Atacar                                 ║
║  2. 🎒 Usar Item                               ║
║  3. 🏃 Fugir                                   ║
╚════════════════════════════════════════════════╝


BASE:
╔════════════════════════════════════════════════╗
║  🏠 Área de Descanso - Andar 5 Completo        ║
╠════════════════════════════════════════════════╣
║  💰 Dinheiro: $1,250                           ║
║  🎒 Itens: 8/20                                ║
║                                                ║
║  Seu Pokémon:                                  ║
║  Squirtle Nv.15  HP: 85/100  [████████░░]     ║
╠════════════════════════════════════════════════╣
║  1. 🛒 Vendedor                                ║
║  2. 😴 Descansar                               ║
║  3. 🎒 Ver Bolsa                               ║
║  4. 📊 Status do Pokémon                       ║
║  5. ➡️  Continuar Jornada                     ║
╚════════════════════════════════════════════════╝
```

### 🎭 Animações de Texto

```cpp
void exibir_texto_gradual(const std::string& texto, int delay_ms = 30) {
    for (char c : texto) {
        std::cout << c << std::flush;
        std::this_thread::sleep_for(std::chrono::milliseconds(delay_ms));
    }
    std::cout << std::endl;
}

void exibir_barra_progresso(int atual, int maximo, int largura = 20) {
    float percentual = static_cast<float>(atual) / maximo;
    int preenchido = static_cast<int>(percentual * largura);
    
    std::cout << "[";
    for (int i = 0; i < largura; ++i) {
        if (i < preenchido) std::cout << "█";
        else std::cout << "░";
    }
    std::cout << "] " << atual << "/" << maximo;
}
```

---

Fim do documento! 🎮✨</parameter>