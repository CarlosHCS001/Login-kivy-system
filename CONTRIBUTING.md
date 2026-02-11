# Contribuindo para o Kivy Login System

Obrigado por considerar contribuir para este projeto! 🎉

## Como Contribuir

### Reportando Bugs

Se você encontrou um bug, por favor crie uma issue incluindo:

1. **Descrição clara do problema**
2. **Passos para reproduzir**
3. **Comportamento esperado**
4. **Comportamento atual**
5. **Screenshots (se aplicável)**
6. **Ambiente** (OS, versão do Python, versão do Kivy)

### Sugerindo Melhorias

Para sugerir novas funcionalidades:

1. **Verifique se já não existe** uma issue ou PR similar
2. **Descreva detalhadamente** a funcionalidade desejada
3. **Explique o caso de uso** - por que seria útil?
4. **Forneça exemplos** de como funcionaria

### Pull Requests

#### Antes de Submeter

1. **Fork o repositório**
2. **Crie uma branch** com nome descritivo:
   ```bash
   git checkout -b feature/nome-da-feature
   # ou
   git checkout -b fix/nome-do-bug
   ```

3. **Faça suas alterações** seguindo o style guide

4. **Teste suas mudanças**:
   ```bash
   python test_database.py  # Execute os testes
   python main.py           # Teste a aplicação
   ```

5. **Commit suas alterações** com mensagens claras:
   ```bash
   git commit -m "Add: nova funcionalidade X"
   git commit -m "Fix: corrige bug Y"
   git commit -m "Update: melhora documentação Z"
   ```

#### Submissão do PR

1. **Push para sua fork**:
   ```bash
   git push origin feature/nome-da-feature
   ```

2. **Abra um Pull Request** com:
   - Título claro e descritivo
   - Descrição detalhada das mudanças
   - Referência a issues relacionadas
   - Screenshots (se aplicável)

3. **Aguarde o review** - responda aos comentários prontamente

## Style Guide

### Python

Seguimos o [PEP 8](https://pep8.org/):

```python
# Bom ✅
def calculate_total(items):
    """Calcula o total dos items."""
    return sum(item.price for item in items)

# Ruim ❌
def calcTotal(items):
    return sum(item.price for item in items)
```

### Convenções de Código

1. **Nomes de variáveis**: snake_case
2. **Nomes de classes**: PascalCase
3. **Constantes**: UPPER_SNAKE_CASE
4. **Docstrings**: Use para funções e classes
5. **Comentários**: Explique o "porquê", não o "o quê"

### Estrutura de Commits

Use commits semânticos:

- `Add:` nova funcionalidade
- `Fix:` correção de bug
- `Update:` atualização de código existente
- `Refactor:` refatoração de código
- `Docs:` mudanças na documentação
- `Test:` adição/modificação de testes
- `Style:` formatação, ponto-e-vírgula, etc

### Testes

- Adicione testes para novas funcionalidades
- Certifique-se que todos os testes passam
- Mantenha cobertura de testes acima de 80%

## Processo de Review

1. **Automático**: Verificações de CI/CD (quando configurado)
2. **Manual**: Review de código por mantenedores
3. **Aprovação**: Necessária de pelo menos 1 mantenedor
4. **Merge**: Squash and merge para manter histórico limpo

## Código de Conduta

### Nossos Padrões

- ✅ Seja respeitoso e inclusivo
- ✅ Aceite críticas construtivas
- ✅ Foque no que é melhor para a comunidade
- ✅ Mostre empatia com outros membros

### Comportamentos Inaceitáveis

- ❌ Linguagem ou imagens sexualizadas
- ❌ Trolling, comentários insultuosos
- ❌ Assédio público ou privado
- ❌ Publicar informações privadas de outros

## Perguntas?

Se tiver dúvidas sobre como contribuir:

1. Verifique a documentação existente
2. Procure em issues fechadas
3. Abra uma nova issue com a tag `question`

## Agradecimentos

Obrigado por ajudar a melhorar este projeto! Toda contribuição, por menor que seja, é valiosa.

---

**Lembre-se**: Código bom é código que outros conseguem entender e manter! 💪
