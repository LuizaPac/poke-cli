# Pokegame - Docker Setup

## Estrutura do Projeto

```
pokegame/
├── Dockerfile
├── Makefile
├── .dockerignore
├── py/
│   └── engine.py
└── src/
    └── main.cpp
```

## Como Usar

### 1. Construir a imagem Docker

```bash
docker build -t pokegame .
```

### 2. Executar o container

```bash
docker run --rm pokegame
```

### 3. (Opcional) Executar com modo interativo

Se você quiser entrar no container para debugar ou testar:

```bash
docker run -it --rm pokegame /bin/bash
```

Dentro do container, você pode:
- `make clean` - limpar o executável
- `make` - recompilar
- `./pokegame` - executar o programa

## Saída Esperada

```
soma(2,3) = 5
Você descansou. HP antes=10
HP depois = 15
```

## Notas

- O Makefile detecta automaticamente as configurações do Python e pybind11
- O container é baseado em Ubuntu 22.04 com Python 3.10
- Todos os arquivos são compilados durante a construção da imagem
- Use `--rm` para remover o container automaticamente após a execução