-- ============================================
-- SCHEMA DO BANCO DE DADOS - POKÉMON RPG
-- ============================================

-- Tabela principal de saves
CREATE TABLE game_save (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_criacao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ultima_jogada DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tempo_total_segundos INTEGER NOT NULL DEFAULT 0,
    andar_atual INTEGER NOT NULL DEFAULT 1,
    ativo BOOLEAN NOT NULL DEFAULT 1  -- Soft delete
);

-- Índice para buscar último save mais rápido
CREATE INDEX idx_game_save_ultima_jogada ON game_save(ultima_jogada DESC);

-- ============================================
-- POKÉMON DO JOGADOR
-- ============================================

CREATE TABLE pokemon_jogador (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_save INTEGER NOT NULL,
    pokedex_number INTEGER NOT NULL,  -- Referência à pokedex JSON
    nome VARCHAR(50) NOT NULL,        -- Nome pode ser customizado
    nivel INTEGER NOT NULL DEFAULT 5,
    xp_atual INTEGER NOT NULL DEFAULT 0,
    xp_max INTEGER NOT NULL DEFAULT 0,
    hp_atual INTEGER NOT NULL,
    hp_max INTEGER NOT NULL,
    ataque INTEGER NOT NULL,
    defesa INTEGER NOT NULL,
    
    FOREIGN KEY (id_save) REFERENCES game_save(id) ON DELETE CASCADE
);

CREATE INDEX idx_pokemon_save ON pokemon_jogador(id_save);

-- ============================================
-- MOVIMENTOS DO POKÉMON
-- ============================================

CREATE TABLE pokemon_movimentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_pokemon INTEGER NOT NULL,
    movimento_id INTEGER NOT NULL,  -- Referência ao JSON
    pp_atual INTEGER NOT NULL,
    pp_max INTEGER NOT NULL,
    ordem INTEGER NOT NULL CHECK(ordem BETWEEN 1 AND 2),  -- Posição (1-2)
    
    FOREIGN KEY (id_pokemon) REFERENCES pokemon_jogador(id) ON DELETE CASCADE,
    UNIQUE(id_pokemon, ordem)
);

CREATE INDEX idx_movimentos_pokemon ON pokemon_movimentos(id_pokemon);

-- ============================================
-- INVENTÁRIO
-- ============================================

CREATE TABLE inventario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_save INTEGER NOT NULL,
    dinheiro INTEGER NOT NULL DEFAULT 10,
    
    FOREIGN KEY (id_save) REFERENCES game_save(id) ON DELETE CASCADE,
    UNIQUE(id_save)  -- Um inventário por save
);

CREATE TABLE inventario_itens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_inventario INTEGER NOT NULL,
    item_id INTEGER NOT NULL,  -- Referência ao JSON
    quantidade INTEGER NOT NULL DEFAULT 0,
    
    FOREIGN KEY (id_inventario) REFERENCES inventario(id) ON DELETE CASCADE,
    UNIQUE(id_inventario, item_id)
);

CREATE INDEX idx_itens_inventario ON inventario_itens(id_inventario);

-- ============================================
-- POKÉDEX
-- ============================================

CREATE TABLE pokedex_registro (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_save INTEGER NOT NULL,
    pokedex_number INTEGER NOT NULL,
    
    FOREIGN KEY (id_save) REFERENCES game_save(id) ON DELETE CASCADE,
    UNIQUE(id_save, pokedex_number)
);

CREATE INDEX idx_pokedex_save ON pokedex_registro(id_save);

-- ============================================
-- CONQUISTAS
-- ============================================

CREATE TABLE conquista_desbloqueada (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_save INTEGER NOT NULL,
    achievement_id VARCHAR(50) NOT NULL,  -- Referência ao JSON
    
    FOREIGN KEY (id_save) REFERENCES game_save(id) ON DELETE CASCADE,
    UNIQUE(id_save, achievement_id)
);

CREATE INDEX idx_conquistas_save ON conquista_desbloqueada(id_save);

-- ============================================
-- VIEWS ÚTEIS
-- ============================================

-- View para listar saves com informações resumidas
CREATE VIEW v_saves_resumo AS
SELECT 
    gs.id,
    gs.data_criacao,
    gs.ultima_jogada,
    gs.tempo_total_segundos,
    gs.andar_atual,
    pj.nome AS pokemon_nome,
    pj.nivel AS pokemon_nivel,
    pj.hp_atual AS pokemon_hp,
    pj.hp_max AS pokemon_hp_max,
    i.dinheiro
FROM game_save gs
LEFT JOIN pokemon_jogador pj ON gs.id = pj.id_save
LEFT JOIN inventario i ON gs.id = i.id_save
WHERE gs.ativo = 1
ORDER BY gs.ultima_jogada DESC;

-- View para estatísticas completas
-- NOTA: Esta view está desabilitada pois depende da tabela 'estatisticas' que não foi implementada
-- CREATE VIEW v_estatisticas_completas AS
-- SELECT 
--     gs.nome AS save_nome,
--     e.*,
--     ROUND(CAST(e.batalhas_vencidas AS FLOAT) / NULLIF(e.batalhas_totais, 0) * 100, 2) AS taxa_vitoria,
--     (SELECT COUNT(DISTINCT pokedex_number) FROM pokedex_registro WHERE id_save = gs.id) AS pokemon_encontrados,
--     (SELECT COUNT(*) FROM conquista_desbloqueada WHERE id_save = gs.id AND desbloqueado = 1) AS conquistas_desbloqueadas
-- FROM estatisticas e
-- JOIN game_save gs ON e.id_save = gs.id
-- WHERE gs.ativo = 1;

-- ============================================
-- TRIGGERS PARA CONSISTÊNCIA
-- ============================================

-- Atualizar ultima_jogada automaticamente
CREATE TRIGGER trg_atualizar_ultima_jogada
AFTER UPDATE ON game_save
FOR EACH ROW
BEGIN
    UPDATE game_save 
    SET ultima_jogada = CURRENT_TIMESTAMP 
    WHERE id = NEW.id;
END;

-- Criar inventário automaticamente ao criar save
CREATE TRIGGER trg_criar_inventario
AFTER INSERT ON game_save
FOR EACH ROW
BEGIN
    INSERT INTO inventario (id_save, dinheiro) 
    VALUES (NEW.id, 100);
END;
