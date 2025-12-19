FROM ubuntu:22.04

# Evita prompts interativos
ENV DEBIAN_FRONTEND=noninteractive

# Instala dependências
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    python3 \
    python3-dev \
    python3-pip \
    libpython3-dev \
    sqlite3 \
    libsqlite3-dev \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Instala pybind11
RUN pip3 install pybind11

# Cria diretórios de trabalho
WORKDIR /app

# Copia estrutura do projeto
COPY . .

# Cria diretório para banco de dados se não existir
RUN mkdir -p /app/db

# Inicializa o banco de dados
RUN sqlite3 /app/db/pokegame.db < /app/sql/schema.sql || true

# Compila o projeto
RUN make

# Comando padrão: executar o programa
CMD ["./pokegame"]
