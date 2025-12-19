"""
db_manager.py - Gerenciador de Banco de Dados SQLite
Responsável por todas as operações CRUD no banco de dados do jogo.
"""

import sqlite3
from typing import Optional, List, Dict, Tuple
from datetime import datetime
from contextlib import contextmanager


class DatabaseManager:
    """Gerencia todas as operações com o banco de dados SQLite"""
    
    def __init__(self, db_path: str = "db/pokegame.db"):
        """
        Inicializa o gerenciador do banco de dados.
        
        Args:
            db_path: Caminho para o arquivo do banco de dados
        """
        self.db_path = db_path
        self._ensure_connection()
    
    def _ensure_connection(self):
        """Garante que o banco existe e está acessível"""
        try:
            with self.get_connection() as conn:
                conn.execute("SELECT 1")
        except sqlite3.Error as e:
            raise Exception(f"Erro ao conectar ao banco: {e}")
    
    @contextmanager
    def get_connection(self):
        """
        Context manager para conexão com o banco.
        Garante que a conexão será fechada automaticamente.
        
        Usage:
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM game_save")
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Permite acesso por nome de coluna
        conn.execute("PRAGMA foreign_keys = ON")  # Ativa foreign keys
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    # ========================================
    # OPERAÇÕES DE SAVE
    # ========================================
    
    def criar_save(self) -> int:
        """
        Cria um novo save no banco.
        O inventário é criado automaticamente via trigger.
        
        Returns:
            ID do save criado
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO game_save (andar_atual) 
                VALUES (1)
            """)
            return cursor.lastrowid
    
    def obter_save(self, save_id: int) -> Optional[Dict]:
        """
        Busca informações de um save específico.
        
        Args:
            save_id: ID do save
            
        Returns:
            Dicionário com dados do save ou None se não existir
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM game_save 
                WHERE id = ? AND ativo = 1
            """, (save_id,))
            
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def listar_saves(self) -> List[Dict]:
        """
        Lista todos os saves ativos ordenados por última jogada.
        
        Returns:
            Lista de dicionários com dados dos saves
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM v_saves_resumo
            """)
            
            return [dict(row) for row in cursor.fetchall()]
    
    def obter_ultimo_save(self) -> Optional[Dict]:
        """
        Retorna o save jogado mais recentemente.
        
        Returns:
            Dicionário com dados do save ou None
        """
        saves = self.listar_saves()
        return saves[0] if saves else None
    
    def atualizar_save(self, save_id: int, andar: int, tempo_segundos: int):
        """
        Atualiza informações do save.
        
        Args:
            save_id: ID do save
            andar: Andar atual
            tempo_segundos: Tempo total jogado em segundos
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE game_save 
                SET andar_atual = ?,
                    tempo_total_segundos = ?,
                    ultima_jogada = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (andar, tempo_segundos, save_id))
    
    def deletar_save(self, save_id: int):
        """
        Realiza soft delete do save (marca como inativo).
        
        Args:
            save_id: ID do save
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE game_save 
                SET ativo = 0 
                WHERE id = ?
            """, (save_id,))
    
    # ========================================
    # OPERAÇÕES DE POKÉMON
    # ========================================
    
    def criar_pokemon(self, save_id: int, pokedex_number: int, nome: str,
                     nivel: int, xp_atual: int, xp_max: int,
                     hp_atual: int, hp_max: int, ataque: int, defesa: int) -> int:
        """
        Cria um novo Pokémon para o jogador.
        
        Args:
            save_id: ID do save
            pokedex_number: Número da Pokédex (referência ao JSON)
            nome: Nome do Pokémon
            nivel: Nível atual
            xp_atual: XP atual
            xp_max: XP necessário para próximo nível
            hp_atual: HP atual
            hp_max: HP máximo
            ataque: Valor de ataque
            defesa: Valor de defesa
            
        Returns:
            ID do Pokémon criado
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO pokemon_jogador (
                    id_save, pokedex_number, nome, nivel, xp_atual, xp_max,
                    hp_atual, hp_max, ataque, defesa
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (save_id, pokedex_number, nome, nivel, xp_atual, xp_max,
                  hp_atual, hp_max, ataque, defesa))
            return cursor.lastrowid
    
    def obter_pokemon(self, save_id: int) -> Optional[Dict]:
        """
        Busca o Pokémon do jogador.
        
        Args:
            save_id: ID do save
            
        Returns:
            Dicionário com dados do Pokémon ou None
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM pokemon_jogador 
                WHERE id_save = ?
            """, (save_id,))
            
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def atualizar_pokemon(self, pokemon_id: int, nivel: int = None, 
                         xp_atual: int = None, xp_max: int = None,
                         hp_atual: int = None, hp_max: int = None,
                         ataque: int = None, defesa: int = None):
        """
        Atualiza estatísticas do Pokémon.
        Apenas os parâmetros fornecidos serão atualizados.
        
        Args:
            pokemon_id: ID do Pokémon
            nivel: Novo nível (opcional)
            xp_atual: Novo XP atual (opcional)
            xp_max: Novo XP máximo (opcional)
            hp_atual: Novo HP atual (opcional)
            hp_max: Novo HP máximo (opcional)
            ataque: Novo ataque (opcional)
            defesa: Nova defesa (opcional)
        """
        updates = []
        params = []
        
        if nivel is not None:
            updates.append("nivel = ?")
            params.append(nivel)
        if xp_atual is not None:
            updates.append("xp_atual = ?")
            params.append(xp_atual)
        if xp_max is not None:
            updates.append("xp_max = ?")
            params.append(xp_max)
        if hp_atual is not None:
            updates.append("hp_atual = ?")
            params.append(hp_atual)
        if hp_max is not None:
            updates.append("hp_max = ?")
            params.append(hp_max)
        if ataque is not None:
            updates.append("ataque = ?")
            params.append(ataque)
        if defesa is not None:
            updates.append("defesa = ?")
            params.append(defesa)
        
        if not updates:
            return
        
        params.append(pokemon_id)
        query = f"UPDATE pokemon_jogador SET {', '.join(updates)} WHERE id = ?"
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
    
    # ========================================
    # OPERAÇÕES DE MOVIMENTOS
    # ========================================
    
    def adicionar_movimento(self, pokemon_id: int, movimento_id: int, 
                           pp_atual: int, pp_max: int, ordem: int):
        """
        Adiciona um movimento ao Pokémon.
        
        Args:
            pokemon_id: ID do Pokémon
            movimento_id: ID do movimento (referência ao JSON)
            pp_atual: PP atual do movimento
            pp_max: PP máximo do movimento
            ordem: Posição do movimento (1 ou 2)
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO pokemon_movimentos (
                    id_pokemon, movimento_id, pp_atual, pp_max, ordem
                ) VALUES (?, ?, ?, ?, ?)
            """, (pokemon_id, movimento_id, pp_atual, pp_max, ordem))
    
    def obter_movimentos(self, pokemon_id: int) -> List[Dict]:
        """
        Busca todos os movimentos de um Pokémon.
        
        Args:
            pokemon_id: ID do Pokémon
            
        Returns:
            Lista de dicionários com movimentos ordenados
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM pokemon_movimentos 
                WHERE id_pokemon = ?
                ORDER BY ordem
            """, (pokemon_id,))
            
            return [dict(row) for row in cursor.fetchall()]
    
    def atualizar_pp_movimento(self, movimento_id: int, pp_atual: int):
        """
        Atualiza o PP atual de um movimento.
        
        Args:
            movimento_id: ID do movimento
            pp_atual: Novo valor de PP
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE pokemon_movimentos 
                SET pp_atual = ?
                WHERE id = ?
            """, (pp_atual, movimento_id))
    
    def restaurar_pp_todos(self, pokemon_id: int):
        """
        Restaura PP de todos os movimentos do Pokémon.
        
        Args:
            pokemon_id: ID do Pokémon
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE pokemon_movimentos 
                SET pp_atual = pp_max
                WHERE id_pokemon = ?
            """, (pokemon_id,))
    
    # ========================================
    # OPERAÇÕES DE INVENTÁRIO
    # ========================================
    
    def obter_inventario(self, save_id: int) -> Optional[Dict]:
        """
        Busca o inventário de um save.
        
        Args:
            save_id: ID do save
            
        Returns:
            Dicionário com id_inventario e dinheiro
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM inventario 
                WHERE id_save = ?
            """, (save_id,))
            
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def atualizar_dinheiro(self, save_id: int, novo_valor: int):
        """
        Atualiza a quantidade de dinheiro.
        
        Args:
            save_id: ID do save
            novo_valor: Novo valor de dinheiro
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE inventario 
                SET dinheiro = ?
                WHERE id_save = ?
            """, (novo_valor, save_id))
    
    def adicionar_dinheiro(self, save_id: int, quantidade: int):
        """
        Adiciona dinheiro ao inventário.
        
        Args:
            save_id: ID do save
            quantidade: Quantidade a adicionar (pode ser negativa)
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE inventario 
                SET dinheiro = dinheiro + ?
                WHERE id_save = ?
            """, (quantidade, save_id))
    
    def obter_itens(self, save_id: int) -> List[Dict]:
        """
        Lista todos os itens do inventário.
        
        Args:
            save_id: ID do save
            
        Returns:
            Lista de dicionários com item_id e quantidade
        """
        inventario = self.obter_inventario(save_id)
        if not inventario:
            return []
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT item_id, quantidade 
                FROM inventario_itens
                WHERE id_inventario = ? AND quantidade > 0
            """, (inventario['id'],))
            
            return [dict(row) for row in cursor.fetchall()]
    
    def adicionar_item(self, save_id: int, item_id: int, quantidade: int = 1):
        """
        Adiciona um item ao inventário.
        Se o item já existe, incrementa a quantidade.
        
        Args:
            save_id: ID do save
            item_id: ID do item (referência ao JSON)
            quantidade: Quantidade a adicionar
        """
        inventario = self.obter_inventario(save_id)
        if not inventario:
            raise Exception(f"Inventário não encontrado para save_id {save_id}")
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Tenta inserir, se já existe, incrementa
            cursor.execute("""
                INSERT INTO inventario_itens (id_inventario, item_id, quantidade)
                VALUES (?, ?, ?)
                ON CONFLICT(id_inventario, item_id) 
                DO UPDATE SET quantidade = quantidade + ?
            """, (inventario['id'], item_id, quantidade, quantidade))
    
    def remover_item(self, save_id: int, item_id: int, quantidade: int = 1):
        """
        Remove um item do inventário.
        
        Args:
            save_id: ID do save
            item_id: ID do item
            quantidade: Quantidade a remover
            
        Raises:
            Exception: Se não houver quantidade suficiente
        """
        inventario = self.obter_inventario(save_id)
        if not inventario:
            raise Exception(f"Inventário não encontrado para save_id {save_id}")
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Verifica quantidade atual
            cursor.execute("""
                SELECT quantidade FROM inventario_itens
                WHERE id_inventario = ? AND item_id = ?
            """, (inventario['id'], item_id))
            
            row = cursor.fetchone()
            if not row or row['quantidade'] < quantidade:
                raise Exception(f"Quantidade insuficiente do item {item_id}")
            
            # Remove
            nova_quantidade = row['quantidade'] - quantidade
            cursor.execute("""
                UPDATE inventario_itens
                SET quantidade = ?
                WHERE id_inventario = ? AND item_id = ?
            """, (nova_quantidade, inventario['id'], item_id))
    
    def tem_item(self, save_id: int, item_id: int, quantidade: int = 1) -> bool:
        """
        Verifica se o inventário possui quantidade suficiente de um item.
        
        Args:
            save_id: ID do save
            item_id: ID do item
            quantidade: Quantidade mínima necessária
            
        Returns:
            True se possui, False caso contrário
        """
        inventario = self.obter_inventario(save_id)
        if not inventario:
            return False
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT quantidade FROM inventario_itens
                WHERE id_inventario = ? AND item_id = ?
            """, (inventario['id'], item_id))
            
            row = cursor.fetchone()
            return row and row['quantidade'] >= quantidade
    
    # ========================================
    # OPERAÇÕES DE POKÉDEX
    # ========================================
    
    def registrar_pokedex(self, save_id: int, pokedex_number: int):
        """
        Registra um Pokémon na Pokédex.
        Se já existe, ignora.
        
        Args:
            save_id: ID do save
            pokedex_number: Número da Pokédex
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO pokedex_registro (id_save, pokedex_number)
                VALUES (?, ?)
            """, (save_id, pokedex_number))
    
    def obter_pokedex(self, save_id: int) -> List[int]:
        """
        Lista todos os números da Pokédex registrados.
        
        Args:
            save_id: ID do save
            
        Returns:
            Lista de números da Pokédex
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT pokedex_number FROM pokedex_registro
                WHERE id_save = ?
                ORDER BY pokedex_number
            """, (save_id,))
            
            return [row['pokedex_number'] for row in cursor.fetchall()]
    
    def pokemon_registrado(self, save_id: int, pokedex_number: int) -> bool:
        """
        Verifica se um Pokémon está registrado na Pokédex.
        
        Args:
            save_id: ID do save
            pokedex_number: Número da Pokédex
            
        Returns:
            True se registrado, False caso contrário
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT 1 FROM pokedex_registro
                WHERE id_save = ? AND pokedex_number = ?
            """, (save_id, pokedex_number))
            
            return cursor.fetchone() is not None
    
    # ========================================
    # OPERAÇÕES DE CONQUISTAS
    # ========================================
    
    def desbloquear_conquista(self, save_id: int, achievement_id: str):
        """
        Desbloqueia uma conquista.
        Se já existe, ignora.
        
        Args:
            save_id: ID do save
            achievement_id: ID da conquista (referência ao JSON)
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO conquista_desbloqueada (id_save, achievement_id)
                VALUES (?, ?)
            """, (save_id, achievement_id))
    
    def obter_conquistas(self, save_id: int) -> List[str]:
        """
        Lista todas as conquistas desbloqueadas.
        
        Args:
            save_id: ID do save
            
        Returns:
            Lista de IDs de conquistas
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT achievement_id FROM conquista_desbloqueada
                WHERE id_save = ?
            """, (save_id,))
            
            return [row['achievement_id'] for row in cursor.fetchall()]
    
    def conquista_desbloqueada(self, save_id: int, achievement_id: str) -> bool:
        """
        Verifica se uma conquista foi desbloqueada.
        
        Args:
            save_id: ID do save
            achievement_id: ID da conquista
            
        Returns:
            True se desbloqueada, False caso contrário
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT 1 FROM conquista_desbloqueada
                WHERE id_save = ? AND achievement_id = ?
            """, (save_id, achievement_id))
            
            return cursor.fetchone() is not None


# Singleton para uso global
_db_instance = None

def get_db_manager(db_path: str = "db/pokegame.db") -> DatabaseManager:
    """
    Retorna uma instância singleton do DatabaseManager.
    
    Args:
        db_path: Caminho para o banco de dados
        
    Returns:
        Instância do DatabaseManager
    """
    global _db_instance
    if _db_instance is None:
        _db_instance = DatabaseManager(db_path)
    return _db_instance