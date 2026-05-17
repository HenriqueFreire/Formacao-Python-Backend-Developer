# Boas Práticas no Desenvolvimento Python

Desenvolver em Python não se trata apenas de escrever código que funciona, mas de escrever código que seja legível, sustentável e siga a filosofia da linguagem.

## 1. O Zen do Python (PEP 20)
A filosofia do Python está resumida no "Zen do Python". Você pode visualizá-lo rodando `import this` no terminal Python. Alguns pontos chave:
- **Bonito é melhor que feio.**
- **Explícito é melhor que implícito.**
- **Simples é melhor que complexo.**
- **Legibilidade conta.**

## 2. Padrões de Nomenclatura e PEP 8
A PEP 8 define padrões claros de como nomear diferentes elementos do seu código para manter a consistência.

### Principais Padrões (Naming Conventions):

*   **snake_case:** Palavras em minúsculo separadas por underscore (`_`).
    *   **Uso no Python:** Variáveis, funções, métodos e nomes de arquivos/módulos.
    *   *Exemplo:* `minha_variavel`, `calcular_total()`, `usuario_service.py`.
*   **PascalCase (ou UpperCamelCase):** Cada palavra começa com letra maiúscula, sem separadores.
    *   **Uso no Python:** Classes e Exception classes.
    *   *Exemplo:* `MinhaClasse`, `UsuarioModel`, `DatabaseConnection`.
*   **camelCase (ou lowerCamelCase):** A primeira palavra começa com minúsculo e as seguintes com maiúsculo.
    *   **Uso no Python:** **Raramente utilizado.** É o padrão em linguagens como JavaScript ou Java. No Python, seu uso é geralmente evitado para manter a consistência com a biblioteca padrão, exceto em casos muito específicos de integração com outras linguagens ou APIs legadas.
*   **CAPITAL_SNAKE_CASE:** Tudo em maiúsculo separado por underscore.
    *   **Uso no Python:** Constantes.
    *   *Exemplo:* `PI`, `DATABASE_URL`, `TIMEOUT_DEFAULT`.

### Outras Regras de Estilo:
- **Indentação:** Use 4 espaços por nível (nunca tabs).
- **Linhas em branco:** Duas linhas antes de classes e funções de nível superior; uma linha dentro de classes.

## 3. Ambientes Virtuais e Dependências
**Nunca instale pacotes globalmente.**
- Use sempre um ambiente virtual (`venv`, `pipenv` ou `poetry`) para cada projeto.
- Mantenha suas dependências atualizadas e travadas (`requirements.txt`, `Pipfile.lock` ou `poetry.lock`).

## 4. Tipagem Estática (Type Hinting)
Embora o Python seja dinâmico, o uso de *type hints* (introduzidos na PEP 484) melhora muito a legibilidade e ajuda as IDEs a detectarem erros.
```python
def saudacao(nome: str) -> str:
    return f"Olá, {nome}"
```

## 5. Documentação
- **Docstrings:** Use docstrings (triplas aspas `"""`) para explicar o propósito de módulos, classes e funções.
- **README.md:** Todo projeto deve ter um README explicando como instalar e rodar o código.

## 6. Testes Automatizados
Código sem testes é código quebrado por definição.
- Use frameworks como `pytest` ou o `unittest` padrão da linguagem.
- Siga a prática de escrever testes unitários para suas funções principais.

## 7. Ferramentas de Linter e Formatação
Automatize a verificação das boas práticas:
- **Flake8 / Ruff:** Para encontrar erros e violações de estilo.
- **Black / Blue:** Formatadores de código que aplicam a PEP 8 automaticamente.
- **isort:** Organiza seus imports em ordem alfabética e por seções.

---

## Conclusão
Seguir boas práticas reduz a dívida técnica e facilita a colaboração. Lembre-se: **"Código é lido com muito mais frequência do que é escrito."** (Guido van Rossum).
