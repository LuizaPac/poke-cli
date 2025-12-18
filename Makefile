# Compilador e flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -O2

# Configurações do Python e pybind11
PYTHON_VERSION = 3.10
PYTHON_INCLUDE = $(shell python3 -c "from sysconfig import get_paths; print(get_paths()['include'])")
PYTHON_LIB = $(shell python3 -c "from sysconfig import get_config_var; print(get_config_var('LIBDIR'))")
PYBIND11_INCLUDE = $(shell python3 -m pybind11 --includes)

# Flags de compilação e linkagem
INCLUDES = -I$(PYTHON_INCLUDE) $(PYBIND11_INCLUDE)
LDFLAGS = -L$(PYTHON_LIB) -lpython$(PYTHON_VERSION)

# Arquivos
TARGET = pokegame
SRC = src/main.cpp

# Regra padrão
all: $(TARGET)

# Compilação do executável
$(TARGET): $(SRC)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -o $(TARGET) $(SRC) $(LDFLAGS)

# Executa o programa
run: $(TARGET)
	./$(TARGET)

# Limpeza
clean:
	rm -f $(TARGET)

# Rebuild completo
rebuild: clean all

.PHONY: all run clean rebuild