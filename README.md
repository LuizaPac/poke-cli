# Pokegame - Pokémon RPG

## Estrutura do Projeto

```
pokegame/
├── Dockerfile
├── Makefile
├── dev.sh
├── py/
│   ├── db_manager.py
│   ├── engine.py
│   └── pytests/
│       └── test_db_manager.py
├── src/
│   └── main.cpp
├── sql/
│   ├── schema.sql
│   └── seed.sql
└── db/
    └── pokegame.db
```

## Como Usar

### 1. Construir a imagem Docker

```bash
docker build -t pokegame .
```

### 2. Inicializar o Banco de Dados

#### Criar banco de dados com schema

```bash
sqlite3 db/pokegame.db < sql/schema.sql
```

#### Popular com dados de teste (seed)

```bash
sqlite3 db/pokegame.db < sql/seed.sql
```

#### Ou executar ambos de uma vez

```bash
cat sql/schema.sql sql/seed.sql | sqlite3 db/pokegame.db
```

### 3. Rodar os Testes

```bash
python3 py/test_db_manager.py
```

### 4. Modo Desenvolvimento Iterativo

Para desenvolver com hot-reload dos arquivos (sincronização automática):

```bash
./dev.sh
```

Dentro do container você terá acesso a:
- `make clean` - limpar o executável
- `make` - recompilar C++
- `python3 py/test_db_manager.py` - rodar testes do banco de dados
- `python3 py/engine.py` - executar engine do jogo

Todos os arquivos em `py/`, `src/`, `sql/` e `db/` serão sincronizados em tempo real com seu container.

### 5. (Opcional) Executar container com modo interativo único

Se você quiser entrar no container sem volume mounts:

```bash
docker run -it --rm pokegame /bin/bash
```

## Notas

- O Makefile detecta automaticamente as configurações do Python e pybind11
- O container é baseado em Ubuntu 22.04 com Python 3.10
- Todos os arquivos são compilados durante a construção da imagem
- Use `--rm` para remover o container automaticamente após a execução
- O arquivo `dev.sh` é a forma recomendada para desenvolvimento iterativo