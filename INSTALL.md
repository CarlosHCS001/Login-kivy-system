# 📦 Guia de Instalação Detalhado

Este guia fornece instruções completas para instalar e executar o Kivy Login System em diferentes sistemas operacionais.

## Índice

- [Requisitos](#requisitos)
- [Instalação no Windows](#instalação-no-windows)
- [Instalação no Linux](#instalação-no-linux)
- [Instalação no macOS](#instalação-no-macos)
- [Verificação da Instalação](#verificação-da-instalação)
- [Solução de Problemas](#solução-de-problemas)

## Requisitos

### Requisitos Mínimos

- **Python**: 3.8 ou superior
- **pip**: 20.0 ou superior
- **RAM**: 512 MB (mínimo), 1 GB (recomendado)
- **Espaço em Disco**: 200 MB

### Verificar Versões

```bash
# Verificar versão do Python
python --version
# ou
python3 --version

# Verificar versão do pip
pip --version
# ou
pip3 --version
```

## Instalação no Windows

### Passo 1: Instalar Python

1. Baixe Python do site oficial: https://www.python.org/downloads/
2. Execute o instalador
3. ⚠️ **IMPORTANTE**: Marque a opção "Add Python to PATH"
4. Clique em "Install Now"

### Passo 2: Verificar Instalação

Abra o PowerShell ou CMD e execute:

```powershell
python --version
pip --version
```

### Passo 3: Clonar o Repositório

```powershell
# Usando Git
git clone https://github.com/seu-usuario/kivy-login-system.git
cd kivy-login-system

# Ou baixe o ZIP e extraia
```

### Passo 4: Criar Ambiente Virtual

```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
venv\Scripts\activate

# Você verá (venv) no prompt
```

### Passo 5: Instalar Dependências

```powershell
# Atualizar pip
python -m pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

### Passo 6: Executar

```powershell
python main.py
```

## Instalação no Linux

### Passo 1: Atualizar Sistema

```bash
# Ubuntu/Debian
sudo apt update
sudo apt upgrade

# Fedora
sudo dnf update

# Arch
sudo pacman -Syu
```

### Passo 2: Instalar Python e Dependências

```bash
# Ubuntu/Debian
sudo apt install python3 python3-pip python3-venv git

# Fedora
sudo dnf install python3 python3-pip git

# Arch
sudo pacman -S python python-pip git
```

### Passo 3: Instalar Dependências do Kivy

```bash
# Ubuntu/Debian
sudo apt install -y \
    python3-dev \
    build-essential \
    libgl1-mesa-dev \
    libgles2-mesa-dev \
    zlib1g-dev \
    xclip \
    xsel

# Fedora
sudo dnf install -y \
    python3-devel \
    gcc \
    mesa-libGL-devel \
    mesa-libGLES-devel \
    zlib-devel

# Arch
sudo pacman -S \
    python-dev \
    base-devel \
    mesa \
    glu
```

### Passo 4: Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/kivy-login-system.git
cd kivy-login-system
```

### Passo 5: Criar Ambiente Virtual

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate
```

### Passo 6: Instalar Dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

### Passo 7: Executar

```bash
python main.py
```

## Instalação no macOS

### Passo 1: Instalar Homebrew (se não tiver)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Passo 2: Instalar Python

```bash
brew install python@3.11
```

### Passo 3: Instalar Dependências do Sistema

```bash
brew install pkg-config sdl2 sdl2_image sdl2_ttf sdl2_mixer
```

### Passo 4: Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/kivy-login-system.git
cd kivy-login-system
```

### Passo 5: Criar Ambiente Virtual

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate
```

### Passo 6: Instalar Dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

### Passo 7: Executar

```bash
python main.py
```

## Verificação da Instalação

### Teste Rápido

Após a instalação, execute:

```bash
# Verificar se o Kivy foi instalado corretamente
python -c "import kivy; print(f'Kivy {kivy.__version__} instalado com sucesso!')"

# Executar testes
python test_database.py

# Executar aplicação
python main.py
```

### Primeira Execução

1. A aplicação deve abrir uma janela com a tela de login
2. Clique em "Criar Conta"
3. Preencha os campos e cadastre um usuário de teste
4. Faça login com as credenciais criadas

## Solução de Problemas

### Erro: "Python não é reconhecido..."

**Windows:**
```powershell
# Adicione Python ao PATH manualmente
# Configurações > Sistema > Configurações Avançadas > Variáveis de Ambiente
# Adicione: C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python3X
```

### Erro: "pip: command not found"

```bash
# Linux/Mac
python3 -m ensurepip --upgrade

# Windows
python -m ensurepip --upgrade
```

### Erro: "No module named 'kivy'"

```bash
# Certifique-se que o ambiente virtual está ativado
# Você deve ver (venv) no prompt

# Reinstale o Kivy
pip install --force-reinstall kivy
```

### Erro: SDL2 no macOS

```bash
# Reinstale SDL2
brew reinstall sdl2 sdl2_image sdl2_ttf sdl2_mixer

# Configure variáveis de ambiente
export LDFLAGS="-L/usr/local/opt/sdl2/lib"
export CPPFLAGS="-I/usr/local/opt/sdl2/include"
```

### Erro: Permission Denied no Linux

```bash
# Não use sudo com pip no ambiente virtual
# Se estiver fora do venv, use --user
pip install --user -r requirements.txt
```

### Janela não abre no Linux

```bash
# Instale drivers gráficos
sudo apt install mesa-utils

# Teste OpenGL
glxinfo | grep "OpenGL version"

# Se usar Wayland, tente com X11
export XDG_SESSION_TYPE=x11
```

### Performance Lenta

```bash
# Use PyInstaller para criar executável otimizado
pip install pyinstaller
pyinstaller --onefile main.py
```

## Desinstalação

### Remover Ambiente Virtual

```bash
# Desative o ambiente virtual
deactivate

# Remova a pasta
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows
```

### Desinstalar Dependências

```bash
pip uninstall -r requirements.txt -y
```

## Suporte Adicional

Se você ainda tiver problemas:

1. **Verifique a documentação do Kivy**: https://kivy.org/doc/stable/
2. **Procure em Issues**: Verifique se o problema já foi reportado
3. **Abra uma Issue**: Descreva o problema detalhadamente

## Atualizações

Para atualizar o projeto:

```bash
# Ative o ambiente virtual
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Atualize do repositório
git pull origin main

# Atualize dependências
pip install --upgrade -r requirements.txt
```

---

**Dica**: Sempre use ambientes virtuais para isolar dependências do projeto! 🐍
