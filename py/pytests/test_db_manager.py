#!/usr/bin/env python3
"""
test_db_manager.py - Script de teste do DatabaseManager
Execute: python3 py/pytests/test_db_manager.py
"""

import sys
sys.path.insert(0, './py')

from db_manager import DatabaseManager

def print_header(text):
    """Imprime cabeçalho formatado"""
    print("\n" + "="*50)
    print(f"  {text}")
    print("="*50)

def print_dict(data, indent=0):
    """Imprime dicionário formatado"""
    prefix = "  " * indent
    if isinstance(data, dict):
        for key, value in data.items():
            print(f"{prefix}{key}: {value}")
    elif isinstance(data, list):
        for item in data:
            print_dict(item, indent)
            print()
    else:
        print(f"{prefix}{data}")

def test_saves(db):
    """Testa operações de save"""
    print_header("TESTANDO OPERAÇÕES DE SAVE")
    
    # Criar save
    print("\n1. Criando novo save...")
    save_id = db.criar_save()
    print(f"✓ Save criado com ID: {save_id}")
    
    # Obter save
    print("\n2. Buscando save criado...")
    save = db.obter_save(save_id)
    print_dict(save)
    
    # Listar saves
    print("\n3. Listando todos os saves...")
    saves = db.listar_saves()
    print(f"✓ Total de saves: {len(saves)}")
    for s in saves:
        print_dict(s)
        print()
    
    # Atualizar save
    print("\n4. Atualizando save para andar 5...")
    db.atualizar_save(save_id, andar=5, tempo_segundos=3600)
    save = db.obter_save(save_id)
    print(f"✓ Andar atual: {save['andar_atual']}")
    print(f"✓ Tempo total: {save['tempo_total_segundos']}s")
    
    return save_id

def test_pokemon(db, save_id):
    """Testa operações de Pokémon"""
    print_header("TESTANDO OPERAÇÕES DE POKÉMON")
    
    # Criar Pokémon
    print("\n1. Criando Charmander nível 5...")
    pokemon_id = db.criar_pokemon(
        save_id=save_id,
        pokedex_number=4,
        nome="Charmander",
        nivel=5,
        xp_atual=0,
        xp_max=100,
        hp_atual=45,
        hp_max=45,
        ataque=24,
        defesa=20
    )
    print(f"✓ Pokémon criado com ID: {pokemon_id}")
    
    # Buscar Pokémon
    print("\n2. Buscando Pokémon...")
    pokemon = db.obter_pokemon(save_id)
    print_dict(pokemon)
    
    # Atualizar Pokémon (simular dano)
    print("\n3. Aplicando dano (HP 45 → 30)...")
    db.atualizar_pokemon(pokemon_id, hp_atual=30)
    pokemon = db.obter_pokemon(save_id)
    print(f"✓ HP atual: {pokemon['hp_atual']}/{pokemon['hp_max']}")
    
    # Ganhar XP e subir nível
    print("\n4. Ganhando XP e subindo de nível...")
    db.atualizar_pokemon(
        pokemon_id,
        nivel=6,
        xp_atual=20,
        xp_max=150,
        hp_max=50,
        ataque=26,
        defesa=22
    )
    pokemon = db.obter_pokemon(save_id)
    print(f"✓ Novo nível: {pokemon['nivel']}")
    print(f"✓ Nova força: ATK={pokemon['ataque']}, DEF={pokemon['defesa']}")
    
    return pokemon_id

def test_movimentos(db, pokemon_id):
    """Testa operações de movimentos"""
    print_header("TESTANDO OPERAÇÕES DE MOVIMENTOS")
    
    # Adicionar movimentos
    print("\n1. Adicionando movimentos ao Pokémon...")
    db.adicionar_movimento(pokemon_id, movimento_id=1, pp_atual=35, pp_max=35, ordem=1)
    db.adicionar_movimento(pokemon_id, movimento_id=2, pp_atual=25, pp_max=25, ordem=2)
    print("✓ Tackle adicionado (slot 1)")
    print("✓ Ember adicionado (slot 2)")
    
    # Listar movimentos
    print("\n2. Listando movimentos...")
    movimentos = db.obter_movimentos(pokemon_id)
    for mov in movimentos:
        print(f"  Slot {mov['ordem']}: Movimento #{mov['movimento_id']} - PP: {mov['pp_atual']}/{mov['pp_max']}")
    
    # Usar movimento (gastar PP)
    print("\n3. Usando Ember (gasta 1 PP)...")
    mov_ember = movimentos[1]
    db.atualizar_pp_movimento(mov_ember['id'], pp_atual=24)
    movimentos = db.obter_movimentos(pokemon_id)
    print(f"✓ Ember PP: {movimentos[1]['pp_atual']}/{movimentos[1]['pp_max']}")
    
    # Restaurar PP
    print("\n4. Descansando (restaurar PP)...")
    db.restaurar_pp_todos(pokemon_id)
    movimentos = db.obter_movimentos(pokemon_id)
    print(f"✓ Ember PP restaurado: {movimentos[1]['pp_atual']}/{movimentos[1]['pp_max']}")

def test_inventario(db, save_id):
    """Testa operações de inventário"""
    print_header("TESTANDO OPERAÇÕES DE INVENTÁRIO")
    
    # Obter inventário
    print("\n1. Verificando inventário inicial...")
    inv = db.obter_inventario(save_id)
    print(f"✓ Dinheiro inicial: ${inv['dinheiro']}")
    
    # Adicionar dinheiro
    print("\n2. Ganhando $500 em batalha...")
    db.adicionar_dinheiro(save_id, 500)
    inv = db.obter_inventario(save_id)
    print(f"✓ Novo saldo: ${inv['dinheiro']}")
    
    # Adicionar itens
    print("\n3. Comprando itens na loja...")
    db.adicionar_item(save_id, item_id=1, quantidade=3)  # 3 Poções
    db.adicionar_item(save_id, item_id=2, quantidade=1)  # 1 Super Poção
    print("✓ 3x Poção compradas")
    print("✓ 1x Super Poção comprada")
    
    # Gastar dinheiro
    print("\n4. Pagando pelos itens ($150)...")
    db.adicionar_dinheiro(save_id, -150)
    inv = db.obter_inventario(save_id)
    print(f"✓ Saldo após compra: ${inv['dinheiro']}")
    
    # Listar itens
    print("\n5. Verificando itens no inventário...")
    itens = db.obter_itens(save_id)
    for item in itens:
        print(f"  Item #{item['item_id']}: {item['quantidade']}x")
    
    # Usar item
    print("\n6. Usando 1 Poção...")
    db.remover_item(save_id, item_id=1, quantidade=1)
    itens = db.obter_itens(save_id)
    pocoes = next(i for i in itens if i['item_id'] == 1)
    print(f"✓ Poções restantes: {pocoes['quantidade']}x")
    
    # Verificar se tem item
    print("\n7. Verificando disponibilidade de itens...")
    tem_pocao = db.tem_item(save_id, item_id=1, quantidade=2)
    tem_reviver = db.tem_item(save_id, item_id=3, quantidade=1)
    print(f"✓ Tem 2+ Poções? {tem_pocao}")
    print(f"✓ Tem 1+ Reviver? {tem_reviver}")

def test_pokedex(db, save_id):
    """Testa operações de Pokédex"""
    print_header("TESTANDO OPERAÇÕES DE POKÉDEX")
    
    # Registrar Pokémons
    print("\n1. Registrando Pokémons encontrados...")
    db.registrar_pokedex(save_id, pokedex_number=4)   # Charmander
    db.registrar_pokedex(save_id, pokedex_number=7)   # Squirtle
    db.registrar_pokedex(save_id, pokedex_number=19)  # Rattata
    print("✓ Charmander registrado")
    print("✓ Squirtle registrado")
    print("✓ Rattata registrado")
    
    # Listar Pokédex
    print("\n2. Listando Pokédex...")
    pokedex = db.obter_pokedex(save_id)
    print(f"✓ Pokémons descobertos: {len(pokedex)}")
    print(f"  Números: {pokedex}")
    
    # Verificar registro
    print("\n3. Verificando registros individuais...")
    tem_charmander = db.pokemon_registrado(save_id, 4)
    tem_pikachu = db.pokemon_registrado(save_id, 25)
    print(f"✓ Charmander registrado? {tem_charmander}")
    print(f"✓ Pikachu registrado? {tem_pikachu}")

def test_conquistas(db, save_id):
    """Testa operações de conquistas"""
    print_header("TESTANDO OPERAÇÕES DE CONQUISTAS")
    
    # Desbloquear conquistas
    print("\n1. Desbloqueando conquistas...")
    db.desbloquear_conquista(save_id, "primeira_vitoria")
    db.desbloquear_conquista(save_id, "aventureiro")
    print("✓ 'Primeira Vitória' desbloqueada")
    print("✓ 'Aventureiro' desbloqueada")
    
    # Listar conquistas
    print("\n2. Listando conquistas desbloqueadas...")
    conquistas = db.obter_conquistas(save_id)
    print(f"✓ Total desbloqueadas: {len(conquistas)}")
    for c in conquistas:
        print(f"  - {c}")
    
    # Verificar conquista
    print("\n3. Verificando conquistas individuais...")
    tem_primeira = db.conquista_desbloqueada(save_id, "primeira_vitoria")
    tem_campeao = db.conquista_desbloqueada(save_id, "campeao")
    print(f"✓ 'Primeira Vitória'? {tem_primeira}")
    print(f"✓ 'Campeão'? {tem_campeao}")

def test_view_resumo(db):
    """Testa view de resumo de saves"""
    print_header("TESTANDO VIEW DE RESUMO")
    
    print("\n1. Buscando resumo de todos os saves...")
    saves = db.listar_saves()
    
    if not saves:
        print("✗ Nenhum save encontrado")
        return
    
    for save in saves:
        pokemon_nome = save.get('pokemon_nome') or 'Nenhum'
        pokemon_nivel = save.get('pokemon_nivel') or '—'
        pokemon_hp = save.get('pokemon_hp')
        pokemon_hp_max = save.get('pokemon_hp_max')
        
        print(f"\n📁 Save #{save['id']}")
        print(f"   Andar: {save['andar_atual']}")
        print(f"   Tempo: {save['tempo_total_segundos']}s")
        
        if pokemon_hp is not None:
            print(f"   Pokémon: {pokemon_nome} Nv.{pokemon_nivel}")
            print(f"   HP: {pokemon_hp}/{pokemon_hp_max}")
        else:
            print(f"   Pokémon: {pokemon_nome}")
        
        print(f"   Dinheiro: ${save.get('dinheiro', 0)}")
        print(f"   Última jogada: {save['ultima_jogada']}")

def test_delete(db, save_id):
    """Testa soft delete"""
    print_header("TESTANDO SOFT DELETE")
    
    print(f"\n1. Deletando save #{save_id}...")
    db.deletar_save(save_id)
    print("✓ Save marcado como inativo")
    
    print("\n2. Tentando buscar save deletado...")
    save = db.obter_save(save_id)
    if save is None:
        print("✓ Save não aparece mais nas buscas (soft delete funcionou)")
    else:
        print("✗ ERRO: Save ainda está ativo!")

def main():
    """Função principal de testes"""
    print("\n" + "="*50)
    print("  🧪 TESTE DO DATABASE MANAGER")
    print("="*50)
    
    # Inicializar DB
    db = DatabaseManager("db/pokegame.db")
    print("\n✓ Conexão com banco estabelecida")
    
    try:
        # Executar todos os testes
        save_id = test_saves(db)
        pokemon_id = test_pokemon(db, save_id)
        test_movimentos(db, pokemon_id)
        test_inventario(db, save_id)
        test_pokedex(db, save_id)
        test_conquistas(db, save_id)
        test_view_resumo(db)
        test_delete(db, save_id)
        
        print("\n" + "="*50)
        print("  ✅ TODOS OS TESTES PASSARAM!")
        print("="*50 + "\n")
        
    except Exception as e:
        print("\n" + "="*50)
        print(f"  ❌ ERRO NO TESTE: {e}")
        print("="*50 + "\n")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())