# Inserindo Registros no Banco de Dados

A inserção de dados é uma operação de **DML (Data Manipulation Language)**. Em Python, utilizamos o método `execute()` ou `executemany()` do cursor para adicionar novos registros às tabelas.

## O Comando SQL INSERT

A sintaxe básica para inserir um registro é:

```sql
INSERT INTO nome_da_tabela (coluna1, coluna2) VALUES (valor1, valor2);
```

---

## Práticas Recomendadas com Python

### 1. Uso de Placeholders (Segurança)
Como mencionado anteriormente, **nunca** concatene strings para inserir dados. Use interrogações `?` (no SQLite) ou `%s` (em outros bancos como PostgreSQL) como espaços reservados.

```python
# Correto e Seguro
cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
```

### 2. Efetivando a Mudança (`commit`)
Para comandos que alteram o estado do banco (INSERT, UPDATE, DELETE), é obrigatório chamar o método `commit()` no objeto de **conexão** (não no cursor). Sem isso, as mudanças serão perdidas ao fechar a conexão.

```python
conexao.commit()
```

### 3. Inserção em Massa (`executemany`)
Se você precisar inserir muitos registros de uma vez, o método `executemany()` é muito mais performático do que rodar vários `execute()` dentro de um loop.

```python
dados = [
    ('Guilherme', 'guilherme@exemplo.com'),
    ('Chappie', 'chappie@exemplo.com'),
    ('Melina', 'melina@exemplo.com')
]

cursor.executemany("INSERT INTO usuarios (nome, email) VALUES (?, ?)", dados)
conexao.commit()
```

---

## Exemplo no Projeto

No arquivo `main.py` desta pasta, a função `inserir_usuario` demonstra como lidar com a inserção e possíveis erros de integridade (como tentar inserir um email duplicado em uma coluna `UNIQUE`):

```python
def inserir_usuario(conn, nome, email):
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
        conn.commit()
        print(f"Usuário {nome} inserido com sucesso!")
    except sqlite3.IntegrityError:
        print(f"Erro: O email {email} já está cadastrado.")
```

## Resumo dos Métodos
- `execute(sql, parametros)`: Executa um único comando SQL.
- `executemany(sql, lista_de_parametros)`: Executa o mesmo comando para múltiplos conjuntos de dados de uma só vez.
- `connection.commit()`: Salva permanentemente as alterações no banco de dados.
