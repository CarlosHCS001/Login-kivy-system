# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-02-11

### Adicionado
- Sistema completo de autenticação de usuários
- Tela de login com validação de credenciais
- Tela de cadastro com validações robustas
- Tela home para usuários autenticados
- Classe DataBase para gerenciamento de persistência
- Validação de formato de email com regex
- Validação de senha mínima (6 caracteres)
- Confirmação de senha no cadastro
- Feedback visual com popups
- Sistema de navegação entre telas
- Suporte a caracteres UTF-8
- Criação automática do arquivo de banco de dados
- Tratamento de erros e exceções
- Testes unitários completos
- Documentação completa (README, INSTALL, CONTRIBUTING)
- Arquivo .gitignore configurado
- Requirements.txt com dependências
- Licença MIT

### Melhorias sobre versão original
- Adicionado encoding UTF-8 para suporte a caracteres especiais
- Implementado tratamento de exceções em operações de arquivo
- Adicionado suporte para criação automática do arquivo de dados
- Implementado tratamento de linhas vazias e mal formatadas
- Adicionado validação de formato de email
- Implementado confirmação de senha
- Adicionado validação de tamanho mínimo de nome
- Implementado limpeza automática de campos após sucesso
- Adicionado display de informações do usuário na tela home
- Implementado design moderno e responsivo

### Corrigido
- Bug na separação de data (uso de espaço correto)
- Tratamento de arquivo inexistente
- Encoding de caracteres especiais
- Validação de entrada de dados

### Segurança
- Campo de senha com caracteres ocultos
- Verificação de email duplicado antes de cadastrar
- Validação de inputs no lado do cliente

## [Futuro] - Planejado

### A Adicionar
- Criptografia de senhas com bcrypt
- Recuperação de senha
- Edição de perfil de usuário
- Upload de foto de perfil
- Autenticação de dois fatores (2FA)
- Migração para SQLite
- Temas claro/escuro
- Internacionalização (i18n)
- Sistema de logs
- Dashboard com estatísticas

### A Melhorar
- Performance de carregamento
- Animações de transição entre telas
- Responsividade para diferentes resoluções
- Acessibilidade (a11y)
- Documentação da API

---

## Formato das Versões

- **MAJOR**: Mudanças incompatíveis na API
- **MINOR**: Funcionalidades adicionadas de forma compatível
- **PATCH**: Correções de bugs compatíveis

## Categorias de Mudanças

- **Adicionado**: Para novas funcionalidades
- **Modificado**: Para mudanças em funcionalidades existentes
- **Depreciado**: Para funcionalidades que serão removidas
- **Removido**: Para funcionalidades removidas
- **Corrigido**: Para correções de bugs
- **Segurança**: Para vulnerabilidades corrigidas
