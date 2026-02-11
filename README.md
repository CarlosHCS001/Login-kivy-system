# 🔐 Sistema de Login Kivy

Um sistema de autenticação completo desenvolvido em Python com Kivy, incluindo telas de login, cadastro e área logada. Projeto ideal para portfólio demonstrando boas práticas de desenvolvimento.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Kivy](https://img.shields.io/badge/Kivy-2.3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação](#instalação)
- [Como Usar](#como-usar)
- [Arquitetura](#arquitetura)
- [Melhorias Implementadas](#melhorias-implementadas)
- [Possíveis Expansões](#possíveis-expansões)
- [Contribuindo](#contribuindo)
- [Licença](#licença)

## 🎯 Sobre o Projeto

Este projeto é um sistema completo de autenticação de usuários desenvolvido com a framework Kivy. Ele demonstra conceitos importantes como:

- **Arquitetura MVC**: Separação clara entre lógica de negócio, interface e dados
- **Persistência de Dados**: Sistema de banco de dados em arquivo de texto
- **Validação de Formulários**: Validações robustas de entrada de dados
- **Navegação entre Telas**: Sistema de gerenciamento de telas com Kivy
- **UX/UI**: Interface limpa e responsiva

## ✨ Funcionalidades

### Autenticação
- ✅ Login de usuários existentes
- ✅ Cadastro de novos usuários
- ✅ Validação de credenciais
- ✅ Verificação de email duplicado

### Validações
- ✅ Validação de formato de email
- ✅ Senha mínima de 6 caracteres
- ✅ Confirmação de senha no cadastro
- ✅ Verificação de campos vazios
- ✅ Nome com mínimo de 3 caracteres

### Interface
- ✅ Tela de Login
- ✅ Tela de Cadastro
- ✅ Tela Home (após login)
- ✅ Sistema de navegação fluido
- ✅ Feedback visual com popups
- ✅ Design limpo e moderno

## 📁 Estrutura do Projeto

```
kivy-login-system/
│
├── main.py                 # Arquivo principal da aplicação
├── database.py             # Gerenciamento do banco de dados
├── login_screen.py         # Tela de login
├── signup_screen.py        # Tela de cadastro
├── home_screen.py          # Tela principal (pós-login)
├── requirements.txt        # Dependências do projeto
├── .gitignore             # Arquivos ignorados pelo Git
├── README.md              # Documentação do projeto
└── users.txt              # Banco de dados (gerado automaticamente)
```

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/kivy-login-system.git
cd kivy-login-system
```

2. **Crie um ambiente virtual (recomendado)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Execute a aplicação**
```bash
python main.py
```

## 💻 Como Usar

### Primeiro Acesso

1. Execute a aplicação com `python main.py`
2. Clique em "Criar Conta" na tela de login
3. Preencha todos os campos:
   - Nome completo (mínimo 3 caracteres)
   - Email válido
   - Senha (mínimo 6 caracteres)
   - Confirmação de senha
4. Clique em "Cadastrar"
5. Após o sucesso, você será redirecionado para a tela de login

### Login

1. Digite seu email e senha cadastrados
2. Clique em "Entrar"
3. Você será redirecionado para a tela Home

### Logout

1. Na tela Home, clique no botão "Sair"
2. Você retornará à tela de login

## 🏗️ Arquitetura

### Componentes Principais

#### `database.py`
Gerencia toda a persistência de dados:
- **load()**: Carrega usuários do arquivo
- **get_user()**: Busca dados de um usuário específico
- **add_user()**: Adiciona novo usuário
- **validate()**: Valida credenciais de login
- **save()**: Salva dados no arquivo

#### `main.py`
Ponto de entrada da aplicação:
- Inicializa o banco de dados
- Configura o gerenciador de telas
- Gerencia o ciclo de vida da aplicação

#### Telas (Screens)
Cada tela é uma classe independente que herda de `Screen`:
- **LoginScreen**: Interface de autenticação
- **SignUpScreen**: Interface de cadastro
- **HomeScreen**: Área logada do usuário

### Fluxo de Dados

```
Usuário → Interface (Screen) → App → Database → Arquivo (users.txt)
```

## 🔧 Melhorias Implementadas

O código original foi melhorado com as seguintes correções e adições:

### Correções de Bugs
1. **Encoding UTF-8**: Adicionado suporte a caracteres especiais
2. **Criação automática do arquivo**: O arquivo `users.txt` é criado se não existir
3. **Tratamento de linhas vazias**: Ignora linhas mal formatadas
4. **Tratamento de exceções**: Try-catch em operações de arquivo

### Validações Adicionadas
1. Validação de formato de email com regex
2. Verificação de senha mínima
3. Confirmação de senha
4. Validação de nome mínimo
5. Verificação de campos vazios

### Melhorias de UX
1. Mensagens de erro específicas
2. Feedback visual com popups
3. Limpeza automática de campos após sucesso
4. Exibição de informações do usuário na Home
5. Design moderno e responsivo

### Segurança
1. Campo de senha com caracteres ocultos
2. Verificação de email duplicado
3. Validação no cliente antes de salvar

## 🚀 Possíveis Expansões

Este projeto pode ser expandido com:

### Funcionalidades
- [ ] Recuperação de senha via email
- [ ] Edição de perfil
- [ ] Upload de foto de perfil
- [ ] Sistema de permissões/roles
- [ ] Autenticação de dois fatores (2FA)
- [ ] Login social (Google, Facebook)

### Segurança
- [ ] Criptografia de senhas (hash bcrypt)
- [ ] Tokens de sessão
- [ ] Proteção contra força bruta
- [ ] CAPTCHA no cadastro

### Persistência
- [ ] Migração para SQLite
- [ ] Migração para PostgreSQL/MySQL
- [ ] Cache de sessões

### Interface
- [ ] Temas claro/escuro
- [ ] Personalização de cores
- [ ] Animações de transição
- [ ] Responsividade para diferentes resoluções

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👤 Autor

Desenvolvido como projeto de portfólio demonstrando habilidades em:
- Python
- Kivy Framework
- Arquitetura de Software
- Validação de Dados
- UX/UI Design

---

⭐ Se este projeto foi útil para você, considere dar uma estrela!

## 📞 Contato

Para dúvidas ou sugestões, abra uma issue no repositório.

---

**Desenvolvido com ❤️ usando Python e Kivy**
