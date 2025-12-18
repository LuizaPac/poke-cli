FROM ubuntu:22.04

# Evita prompts interativos durante instalação
ENV DEBIAN_FRONTEND=noninteractive

# Instala dependências
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    python3 \
    python3-dev \
    python3-pip \
    libpython3-dev \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Instala pybind11
RUN pip3 install pybind11

# Cria diretório de trabalho
WORKDIR /app

# Copia os arquivos do projeto
COPY . .

# Compila o projeto usando o Makefile
RUN make

# Comando padrão: executar o programa
CMD ["./pokegame"]