# 🚀 Guia Rápido de Setup - Banco de Dados

## 📋 Pré-requisitos
1. Docker instalado
2. Estrutura de pastas criada

---

## 1️⃣ Criar Estrutura de Pastas

```bash
# Na raiz do projeto pokegame/
mkdir -p sql db data

# Verificar estrutura
tree -L 1
# pokegame/
# ├── Dockerfile
# ├── Makefile
# ├── sql/
# ├── db/
# ├── data/
# ├── py/
# └── src/
```

---

## 2️⃣ Criar Arquivo sql/schema.sql

Copie o schema SQL completo que criei para `sql/schema.sql`

---

## 3️⃣ (Opcional) Criar sql/seed.sql

Copie os dados de teste para `sql/seed.sql`

---

## 4️⃣ Inicializar Banco de Dados

### Opção A: Localmente (sem Docker)
```bash
# Instalar SQLite (se necessário)
# Ubuntu/Debian
sudo apt-get install sqlite3

# macOS
brew install sqlite3

# Criar banco
sqlite3 db/pokegame.db < sql/schema.sql

# (Opcional) Adicionar dados de teste
sqlite3 db/pokegame.db < sql/seed.sql

# Verificar
sqlite3 db/pokegame.db ".tables"
```

### Opção B: Com Docker
```bash
# Construir imagem
docker build -t pokegame .

# Entrar no container
docker run --rm -it \
  -v $(pwd)/db:/app/db \
  -v $(pwd)/sql:/app/sql \
  pokegame /bin/bash

# Dentro do container
sqlite3 /app/db/pokegame.db < /app/sql/schema.sql
sqlite3 /app/db/pokegame.db < /app/sql/seed.sql
exit
```

---

## 5️⃣ Testar o Banco

```bash
# Abrir SQLite
sqlite3 db/pokegame.db

# Dentro do SQLite
.mode column
.headers on

-- Ver tabelas
.tables

-- Ver saves (se usou seed.sql)
SELECT * FROM game_save;

-- Ver Pokémons
SELECT * FROM pokemon_jogador;

-- Ver resumo dos saves
SELECT * FROM v_saves_resumo;

-- Sair
.quit
```

---

## 6️⃣ Comandos Úteis Durante Desenvolvimento

### Resetar banco (apagar tudo)
```bash
rm db/pokegame.db
sqlite3 db/pokegame.db < sql/schema.sql
```

### Ver estrutura de uma tabela
```bash
sqlite3 db/pokegame.db ".schema game_save"
```

### Executar query rápida
```bash
sqlite3 db/pokegame.db "SELECT * FROM game_save;"
```

### Backup
```bash
# Criar backup
cp db/pokegame.db db/backup_$(date +%Y%m%d_%H%M%S).db

# Ou usando SQLite
sqlite3 db/pokegame.db ".backup db/backup.db"
```

### Restaurar backup
```bash
cp db/backup.db db/pokegame.db
```

---

## 7️⃣ Integrar com Docker (Desenvolvimento)

### Criar arquivo `dev.sh`:
```bash
#!/bin/bash
docker run --rm -it \
  -v $(pwd)/db:/app/db \
  -v $(pwd)/py:/app/py \
  -v $(pwd)/src:/app/src \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/sql:/app/sql \
  pokegame /bin/bash
```

### Tornar executável:
```bash
chmod +x dev.sh
```

### Usar:
```bash
./dev.sh
# Agora você está dentro do container com acesso a tudo
# Banco de dados persiste em db/pokegame.db
```

---

## 8️⃣ Verificar Funcionamento

### Teste Completo:
```sql
-- 1. Criar um save
INSERT INTO game_save (nome) VALUES ('MeuSave');

-- 2. Ver se foi criado (com trigger automático)
SELECT * FROM game_save;
SELECT * FROM inventario WHERE id_save = 1;
SELECT * FROM estatisticas WHERE id_save = 1;

-- 3. Criar um Pokémon
INSERT INTO pokemon_jogador (
    id_save, pokedex_number, nome, nivel,
    xp_atual, hp_atual, hp_max, 
    ataque, defesa, velocidade
) VALUES (
    1, 4, 'Charmander', 5,
    0, 45, 45,
    24, 20, 28
);

-- 4. Ver resumo
SELECT * FROM v_saves_resumo WHERE id = 1;

-- 5. Atualizar HP (simular dano)
UPDATE pokemon_jogador SET hp_atual = 30 WHERE id = 1;

-- 6. Ver mudança
SELECT nome, hp_atual, hp_max FROM pokemon_jogador WHERE id = 1;

-- 7. Adicionar item
INSERT INTO inventario_itens (id_inventario, item_id, quantidade)
VALUES (1, 1, 5);

-- 8. Ver inventário
SELECT * FROM inventario_itens WHERE id_inventario = 1;
```

### Se todos os comandos funcionarem: ✅ Banco pronto!

---

## 🐛 Troubleshooting

### Problema: "database is locked"
**Solução:** Feche todas as conexões abertas ao banco
```bash
# Ver processos usando o banco
fuser db/pokegame.db

# Matar processos (cuidado!)
fuser -k db/pokegame.db
```

### Problema: "no such table"
**Solução:** Schema não foi aplicado
```bash
sqlite3 db/pokegame.db < sql/schema.sql
```

### Problema: "foreign key constraint failed"
**Solução:** Ativar foreign keys no SQLite
```sql
PRAGMA foreign_keys = ON;
```

### Problema: Banco corrompido
**Solução:** Restaurar do backup ou recriar
```bash
rm db/pokegame.db
sqlite3 db/pokegame.db < sql/schema.sql
```

---

## ✅ Checklist Final

- [x] Pasta `sql/` criada
- [x] Arquivo `sql/schema.sql` criado
- [x] (Opcional) `sql/seed.sql` criado
- [x] Pasta `db/` criada
- [x] Banco `db/pokegame.db` inicializado
- [x] Todas as tabelas criadas (`.tables`)
- [ ] Triggers funcionando (testar insert em game_save)
- [ ] Views funcionando (testar v_saves_resumo)
- [x] Docker montando volume `-v $(pwd)/db:/app/db`