# Projeto: Conectando com SQLite

Este é um pequeno exemplo de como conectar o Python ao SQLite utilizando a DB-API nativa.

## Tecnologias Utilizadas

- **Nix:** Gerenciamento do ambiente de sistema (Python, Pipenv, SQLite).
- **Pipenv:** Gerenciamento de dependências e ambiente virtual do projeto.
- **SQLite3:** Banco de dados relacional leve em arquivo.

## Como rodar o projeto

1.  **Entrar no ambiente Nix:**
    ```bash
    nix-shell
    ```

2.  **Instalar dependências (via Pipenv):**
    ```bash
    pipenv install
    ```

3.  **Executar o script:**
    ```bash
    pipenv run python main.py
    ```

## O que o script faz?
O arquivo `main.py` realiza as seguintes operações:
1. Cria um arquivo de banco de dados chamado `meu_banco.db`.
2. Cria uma tabela `usuarios`.
3. Insere dados de exemplo com tratamento de erros.
4. Consulta e lista os dados no terminal.
