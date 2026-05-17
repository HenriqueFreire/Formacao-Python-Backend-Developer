# Criando Tabelas em Bancos de Dados Relacionais

A criação de tabelas é uma operação de **DDL (Data Definition Language)**. Em Python, usamos o método `execute()` do cursor para enviar o comando `CREATE TABLE` ao banco de dados.

## Estrutura do Comando SQL

A sintaxe básica para criar uma tabela é:

```sql
CREATE TABLE nome_da_tabela (
    coluna1 tipo_de_dado restricoes,
    coluna2 tipo_de_dado restricoes,
    ...
);
```

### Principais Tipos de Dados (SQLite)
- **INTEGER:** Números inteiros.
- **TEXT:** Strings de texto.
- **REAL:** Números de ponto flutuante.
- **BLOB:** Dados binários (imagens, arquivos).
- **NULL:** Valor nulo.

### Restrições (Constraints) comuns
- **PRIMARY KEY:** Identifica unicamente cada registro.
- **AUTOINCREMENT:** Faz com que o ID aumente automaticamente a cada novo registro.
- **NOT NULL:** Garante que a coluna não aceite valores nulos.
- **UNIQUE:** Garante que todos os valores na coluna sejam diferentes.
- **DEFAULT:** Define um valor padrão caso nenhum seja fornecido.

---

## Exemplo em Python

No projeto, a criação de uma tabela geralmente é feita verificando se ela já existe para evitar erros:

```python
import sqlite3

conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

# Usamos IF NOT EXISTS para evitar erros caso a tabela já tenha sido criada
cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
""")

conexao.commit()
conexao.close()
```

## Boas Práticas ao Criar Tabelas

1.  **Nomenclatura:** Use nomes no plural para tabelas (ex: `usuarios`, `produtos`) e nomes claros para as colunas.
2.  **Identificadores:** Sempre defina uma `PRIMARY KEY`.
3.  **Consistência:** Use `NOT NULL` em colunas que são essenciais para o negócio (como o nome de um cliente).
4.  **Relacionamentos:** Planeje suas chaves estrangeiras (`FOREIGN KEY`) desde a criação para garantir a integridade referencial.
5.  **Scripts de Migração:** Em projetos reais, é comum usar ferramentas de migração (como **Alembic** ou **Django Migrations**) em vez de criar tabelas manualmente via script.
