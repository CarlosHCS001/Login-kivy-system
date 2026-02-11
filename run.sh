#!/bin/bash

# Script para executar o Kivy Login System
# Uso: ./run.sh [opção]

set -e

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔══════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Kivy Login System - Launcher      ║${NC}"
echo -e "${BLUE}╔══════════════════════════════════════╗${NC}"
echo ""

# Função para verificar se Python está instalado
check_python() {
    if ! command -v python3 &> /dev/null; then
        echo -e "${RED}❌ Python 3 não encontrado!${NC}"
        echo "Por favor, instale Python 3.8 ou superior."
        exit 1
    fi
    echo -e "${GREEN}✓ Python encontrado: $(python3 --version)${NC}"
}

# Função para verificar ambiente virtual
check_venv() {
    if [ ! -d "venv" ]; then
        echo -e "${RED}⚠ Ambiente virtual não encontrado${NC}"
        echo "Criando ambiente virtual..."
        python3 -m venv venv
        echo -e "${GREEN}✓ Ambiente virtual criado${NC}"
    else
        echo -e "${GREEN}✓ Ambiente virtual encontrado${NC}"
    fi
}

# Função para instalar dependências
install_deps() {
    echo ""
    echo "📦 Instalando dependências..."
    source venv/bin/activate
    pip install --upgrade pip -q
    pip install -r requirements.txt -q
    echo -e "${GREEN}✓ Dependências instaladas${NC}"
}

# Função para executar testes
run_tests() {
    echo ""
    echo "🧪 Executando testes..."
    source venv/bin/activate
    python test_database.py
}

# Função para executar aplicação
run_app() {
    echo ""
    echo "🚀 Iniciando aplicação..."
    source venv/bin/activate
    python main.py
}

# Função para limpar arquivos temporários
clean() {
    echo ""
    echo "🧹 Limpando arquivos temporários..."
    rm -rf __pycache__
    rm -f test_users.txt
    rm -f *.pyc
    echo -e "${GREEN}✓ Limpeza concluída${NC}"
}

# Menu principal
case "${1}" in
    "install")
        check_python
        check_venv
        install_deps
        echo ""
        echo -e "${GREEN}✓ Instalação concluída!${NC}"
        echo "Execute './run.sh start' para iniciar a aplicação"
        ;;
    "test")
        check_python
        check_venv
        run_tests
        ;;
    "start")
        check_python
        check_venv
        run_app
        ;;
    "clean")
        clean
        ;;
    *)
        echo "Uso: ./run.sh [opção]"
        echo ""
        echo "Opções:"
        echo "  install  - Instala dependências"
        echo "  start    - Inicia a aplicação"
        echo "  test     - Executa testes"
        echo "  clean    - Limpa arquivos temporários"
        echo ""
        echo "Exemplo: ./run.sh install"
        exit 1
        ;;
esac
