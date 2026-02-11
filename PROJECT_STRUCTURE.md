# 📂 Estrutura do Projeto

Visualização completa da estrutura de arquivos do Kivy Login System.

## Árvore de Arquivos

```
kivy-login-system/
│
├── 📄 main.py                    # Entry point da aplicação
├── 📄 database.py                # Gerenciamento de dados
├── 📄 login_screen.py            # Tela de login
├── 📄 signup_screen.py           # Tela de cadastro
├── 📄 home_screen.py             # Tela home (área logada)
│
├── 📄 requirements.txt           # Dependências Python
├── 📄 .gitignore                 # Arquivos ignorados pelo Git
│
├── 🧪 test_database.py           # Testes unitários
│
├── 🚀 run.sh                     # Script de execução (Linux/Mac)
├── 🚀 run.bat                    # Script de execução (Windows)
│
├── 📋 README.md                  # Documentação principal
├── 📋 INSTALL.md                 # Guia de instalação detalhado
├── 📋 CONTRIBUTING.md            # Guia de contribuição
├── 📋 ARCHITECTURE.md            # Documentação da arquitetura
├── 📋 CHANGELOG.md               # Histórico de versões
├── 📋 PROJECT_STRUCTURE.md       # Este arquivo
├── 📋 LICENSE                    # Licença MIT
│
├── 📁 venv/                      # Ambiente virtual (criado após instalação)
│   ├── bin/                      # Executáveis (Linux/Mac)
│   ├── Scripts/                  # Executáveis (Windows)
│   ├── lib/                      # Bibliotecas Python
│   └── ...
│
├── 📁 __pycache__/               # Cache Python (gerado automaticamente)
│   ├── database.cpython-*.pyc
│   ├── login_screen.cpython-*.pyc
│   └── ...
│
└── 📄 users.txt                  # Banco de dados (criado automaticamente)
```

## Descrição dos Arquivos

### 🔧 Arquivos Principais

#### `main.py` (668 bytes)
- **Função**: Ponto de entrada da aplicação
- **Responsabilidade**: Inicialização e configuração
- **Dependências**: Todas as screens + database.py
- **Classe Principal**: `LoginApp`

#### `database.py` (2,763 bytes)
- **Função**: Camada de persistência de dados
- **Responsabilidade**: CRUD de usuários
- **Padrão**: Repository Pattern
- **Classe Principal**: `DataBase`

#### `login_screen.py` (5,183 bytes)
- **Função**: Interface de autenticação
- **Responsabilidade**: Login de usuários
- **Componentes**: 2 inputs, 2 botões, popups
- **Classe Principal**: `LoginScreen`

#### `signup_screen.py` (7,582 bytes)
- **Função**: Interface de cadastro
- **Responsabilidade**: Registro de novos usuários
- **Componentes**: 4 inputs, 2 botões, validações complexas
- **Classe Principal**: `SignUpScreen`

#### `home_screen.py` (3,676 bytes)
- **Função**: Área logada
- **Responsabilidade**: Dashboard do usuário
- **Componentes**: Labels, botão de logout
- **Classe Principal**: `HomeScreen`

### 📦 Configuração e Dependências

#### `requirements.txt` (12 bytes)
```
kivy==2.3.0
```
- **Função**: Lista de dependências
- **Uso**: `pip install -r requirements.txt`

#### `.gitignore` (336 bytes)
- **Função**: Ignora arquivos desnecessários no Git
- **Inclui**: 
  - users.txt (dados sensíveis)
  - __pycache__/
  - venv/
  - Arquivos IDE

### 🧪 Testes

#### `test_database.py` (4,675 bytes)
- **Framework**: unittest (built-in)
- **Cobertura**: ~85% do database.py
- **Testes**: 13 casos de teste
- **Execução**: `python test_database.py`

**Casos de teste incluídos**:
1. ✅ Criação de arquivo
2. ✅ Adição de usuário
3. ✅ Validação de duplicação
4. ✅ Busca de usuário
5. ✅ Validação de credenciais
6. ✅ Persistência de dados
7. ✅ Múltiplos usuários
8. ✅ Remoção de espaços
9. ✅ Caracteres especiais
10. ✅ Formato de data
11. ✅ Senha incorreta
12. ✅ Usuário inexistente
13. ✅ Save/Load

### 🚀 Scripts de Execução

#### `run.sh` (2,874 bytes) - Linux/Mac
```bash
./run.sh install  # Instala dependências
./run.sh start    # Inicia aplicação
./run.sh test     # Executa testes
./run.sh clean    # Limpa temporários
```

#### `run.bat` (2,348 bytes) - Windows
```batch
run.bat install   # Instala dependências
run.bat start     # Inicia aplicação
run.bat test      # Executa testes
run.bat clean     # Limpa temporários
```

### 📚 Documentação

#### `README.md` (6,974 bytes)
- Visão geral do projeto
- Funcionalidades
- Instalação rápida
- Como usar
- Informações de contribuição

#### `INSTALL.md` (6,692 bytes)
- Guia detalhado para Windows
- Guia detalhado para Linux
- Guia detalhado para macOS
- Solução de problemas
- Desinstalação

#### `CONTRIBUTING.md` (3,721 bytes)
- Como reportar bugs
- Como sugerir melhorias
- Processo de Pull Request
- Style guide
- Código de conduta

#### `ARCHITECTURE.md` (11,001 bytes)
- Visão geral da arquitetura
- Descrição dos componentes
- Padrões de design
- Fluxo de dados
- Diagramas

#### `CHANGELOG.md` (2,968 bytes)
- Histórico de versões
- Mudanças por versão
- Features planejadas

#### `PROJECT_STRUCTURE.md`
- Este arquivo
- Estrutura visual
- Descrição de cada arquivo

#### `LICENSE` (1,074 bytes)
- Licença MIT
- Termos de uso

### 🗄️ Dados

#### `users.txt` (gerado automaticamente)
**Formato**:
```
email;senha;nome;data_criacao
user@example.com;senha123;João Silva;2026-02-11
```

**Características**:
- Encoding: UTF-8
- Separador: ponto-e-vírgula (;)
- Uma linha por usuário
- Criado automaticamente na primeira execução

### 📁 Diretórios Gerados

#### `venv/` (criado após `./run.sh install`)
- Ambiente virtual Python
- Isolamento de dependências
- ~150 MB após instalação completa

**Estrutura**:
```
venv/
├── bin/ (ou Scripts/ no Windows)
│   ├── python
│   ├── pip
│   └── activate
├── lib/
│   └── python3.x/
│       └── site-packages/
│           └── kivy/
└── pyvenv.cfg
```

#### `__pycache__/` (gerado automaticamente)
- Cache de bytecode Python
- Melhora performance
- Pode ser deletado com segurança
- Recriado automaticamente

## Tamanho dos Arquivos

| Arquivo/Diretório | Tamanho |
|-------------------|---------|
| main.py | 668 B |
| database.py | 2.7 KB |
| login_screen.py | 5.2 KB |
| signup_screen.py | 7.6 KB |
| home_screen.py | 3.7 KB |
| test_database.py | 4.7 KB |
| README.md | 7.0 KB |
| INSTALL.md | 6.7 KB |
| ARCHITECTURE.md | 11.0 KB |
| run.sh | 2.9 KB |
| run.bat | 2.3 KB |
| requirements.txt | 12 B |
| .gitignore | 336 B |
| **Total (código)** | **~55 KB** |
| venv/ (com Kivy) | ~150 MB |
| **Total (completo)** | **~150 MB** |

## Linhas de Código

```
Language            Files    Lines     Code   Comments   Blanks
─────────────────────────────────────────────────────────────
Python                  6      438      357         32       49
Markdown                7      853      853          0        0
Shell Script            1      113       73         24       16
Batch                   1       99       71         18       10
Plain Text              1        1        1          0        0
─────────────────────────────────────────────────────────────
Total                  16     1504     1355         74       75
```

## Fluxo de Execução

```
┌─────────────────────────────────────────────────┐
│ 1. Usuário executa: python main.py             │
└────────────────────┬────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────┐
│ 2. main.py importa modules                     │
│    - database.py                                │
│    - login_screen.py                            │
│    - signup_screen.py                           │
│    - home_screen.py                             │
└────────────────────┬────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────┐
│ 3. LoginApp.build() é chamado                  │
│    - Cria DataBase("users.txt")                │
│    - Configura ScreenManager                    │
│    - Adiciona telas                             │
└────────────────────┬────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────┐
│ 4. database.load() carrega users.txt           │
│    - Cria arquivo se não existir               │
│    - Parse de usuários existentes               │
└────────────────────┬────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────┐
│ 5. Interface Kivy é renderizada                │
│    - LoginScreen é exibido                     │
│    - Event loop inicia                          │
└─────────────────────────────────────────────────┘
```

## Convenções de Nomenclatura

### Arquivos
- **Python modules**: `snake_case.py`
- **Documentação**: `UPPER_CASE.md`
- **Scripts**: `nome.sh` ou `nome.bat`

### Classes
- **PascalCase**: `LoginScreen`, `DataBase`

### Funções/Métodos
- **snake_case**: `load()`, `add_user()`, `show_popup()`

### Variáveis
- **snake_case**: `current_user`, `email_label`

### Constantes
- **UPPER_SNAKE_CASE**: (não usadas neste projeto)

## Dependências entre Arquivos

```
main.py
  ├─→ database.py
  ├─→ login_screen.py
  │     └─→ database.py (via App)
  ├─→ signup_screen.py
  │     └─→ database.py (via App)
  └─→ home_screen.py
        └─→ database.py (via App)

test_database.py
  └─→ database.py
```

## Checklist de Arquivos

Ao clonar o repositório, você deve ter:

- ✅ `main.py` - Entry point
- ✅ `database.py` - Data layer
- ✅ `login_screen.py` - Login UI
- ✅ `signup_screen.py` - Signup UI
- ✅ `home_screen.py` - Home UI
- ✅ `requirements.txt` - Dependencies
- ✅ `.gitignore` - Git ignore rules
- ✅ `test_database.py` - Unit tests
- ✅ `run.sh` - Linux/Mac launcher
- ✅ `run.bat` - Windows launcher
- ✅ `README.md` - Main docs
- ✅ `INSTALL.md` - Install guide
- ✅ `CONTRIBUTING.md` - Contribution guide
- ✅ `ARCHITECTURE.md` - Architecture docs
- ✅ `CHANGELOG.md` - Version history
- ✅ `LICENSE` - MIT license

Após instalação, terá também:
- ⚙️ `venv/` - Virtual environment
- 💾 `users.txt` - User database
- 🗂️ `__pycache__/` - Python cache

## Comandos Úteis

### Navegação
```bash
cd kivy-login-system/        # Entrar no projeto
ls -la                        # Listar todos os arquivos
tree                          # Ver estrutura (se instalado)
```

### Limpeza
```bash
# Remover arquivos gerados
rm -rf __pycache__/
rm -rf venv/
rm users.txt

# Ou use o script
./run.sh clean                # Linux/Mac
run.bat clean                 # Windows
```

### Estatísticas
```bash
# Contar linhas de código
find . -name "*.py" -exec wc -l {} +

# Tamanho total
du -sh .

# Arquivos Python apenas
du -sh *.py
```

---

**Última atualização**: 2026-02-11  
**Versão do projeto**: 1.0.0
