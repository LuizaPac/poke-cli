-- ============================================
-- SEED DATA - Dados de teste para desenvolvimento
-- ============================================

-- Criar um save de teste
INSERT INTO game_save (andar_atual) 
VALUES (1);

-- Pegar o ID do save criado (SQLite usa last_insert_rowid())
-- Para simplificar, vamos assumir que é ID 1

-- Criar Pokémon do jogador (Charmander inicial)
INSERT INTO pokemon_jogador (
    id_save,
    pokedex_number,
    nome,
    nivel,
    xp_atual,
    hp_atual,
    hp_max,
    ataque,
    defesa
) VALUES (
    1,           -- id_save
    4,           -- Charmander
    'Charmander',
    5,           -- nível inicial
    0,           -- XP
    45,          -- HP atual
    45,          -- HP max
    24,          -- ataque
    20            -- defesa
);

-- Adicionar movimentos ao Pokémon
-- Assumindo que o Charmander criado tem ID 1
INSERT INTO pokemon_movimentos (id_pokemon, movimento_id, pp_atual, pp_max, ordem)
VALUES 
    (1, 1, 35, 35, 1),  -- Tackle
    (1, 2, 25, 25, 2);  -- Ember

-- Inventário já é criado automaticamente pelo trigger
-- Vamos adicionar alguns itens

-- Adicionar itens ao inventário
INSERT INTO inventario_itens (id_inventario, item_id, quantidade)
VALUES 
    (1, 1, 3),  -- 3 Poções
    (1, 2, 1);  -- 1 Super Poção

-- Atualizar dinheiro
UPDATE inventario SET dinheiro = 500 WHERE id_save = 1;

-- ============================================
-- Criar um segundo save para teste
-- ============================================

INSERT INTO game_save (andar_atual, tempo_total_segundos) 
VALUES (5, 3600);

INSERT INTO pokemon_jogador (
    id_save,
    pokedex_number,
    nome,
    nivel,
    xp_atual,
    hp_atual,
    hp_max,
    ataque,
    defesa
) VALUES (
    2,           -- id_save
    7,           -- Squirtle
    'Squirtle',
    12,          -- nível mais alto
    450,         -- XP
    62,          -- HP atual
    70,          -- HP max
    35,          -- ataque
    40            -- defesa
);

INSERT INTO pokemon_movimentos (id_pokemon, movimento_id, pp_atual, pp_max, ordem)
VALUES 
    (2, 1, 35, 35, 1),  -- Tackle
    (2, 3, 25, 25, 2);  -- Water Gun

-- Adicionar registros na Pokédex
INSERT INTO pokedex_registro (id_save, pokedex_number)
VALUES 
    (2, 4),   -- Charmander
    (2, 19),  -- Rattata
    (2, 16);  -- Pidgey

-- Desbloquear conquista
INSERT INTO conquista_desbloqueada (id_save, achievement_id)
VALUES 
    (2, 'primeira_vitoria'),
    (2, 'aventureiro');

-- ============================================
-- Verificações úteis
-- ============================================

-- Ver todos os saves criados
SELECT '=== SAVES CRIADOS ===' AS info;
SELECT * FROM v_saves_resumo;

-- Ver Pokémon do primeiro save
SELECT '=== POKÉMON DO SAVE 1 ===' AS info;
SELECT 
    p.*,
    GROUP_CONCAT(pm.movimento_id) as movimentos
FROM pokemon_jogador p
LEFT JOIN pokemon_movimentos pm ON p.id = pm.id_pokemon
WHERE p.id_save = 1
GROUP BY p.id;

-- Ver inventário
SELECT '=== INVENTÁRIO DO SAVE 1 ===' AS info;
SELECT 
    i.dinheiro,
    ii.item_id,
    ii.quantidade
FROM inventario i
LEFT JOIN inventario_itens ii ON i.id = ii.id_inventario
WHERE i.id_save = 1;
