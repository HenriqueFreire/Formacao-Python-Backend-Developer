# Consultando Registros no Banco de Dados

A consulta de dados é uma operação de **DQL (Data Query Language)**. Em Python, utilizamos o comando SQL `SELECT` e métodos específicos do cursor para recuperar os resultados.

## O Comando SQL SELECT

A sintaxe básica para consultar registros é:

```sql
SELECT coluna1, coluna2 FROM nome_da_tabela WHERE condicao;
```

---

## Como recuperar dados em Python

Após executar um `SELECT` com `cursor.execute()`, os dados ficam disponíveis no objeto cursor. Para trazê-los para o seu código Python, você usa um destes métodos:

### 1. `fetchone()`
Retorna a **próxima linha** do conjunto de resultados como uma tupla. Se não houver mais linhas, retorna `None`. Útil quando você espera apenas um resultado (ex: busca por ID).

```python
cursor.execute("SELECT * FROM usuarios WHERE id = ?", (1,))
usuario = cursor.fetchone()
if usuario:
    print(usuario)
```

### 2. `fetchall()`
Retorna **todas as linhas** restantes do conjunto de resultados como uma lista de tuplas.

```python
cursor.execute("SELECT * FROM usuarios")
usuarios = cursor.fetchall()
for user in usuarios:
    print(user)
```

### 3. `fetchmany(size)`
Retorna um número específico de linhas.

---

## Usando `row_factory` (Resultados como Dicionários)

Por padrão, o SQLite retorna tuplas, o que pode ser confuso (ex: `usuario[1]` em vez de `usuario['nome']`). Podemos mudar isso configurando a `row_factory`.

```python
def conectar():
    conn = sqlite3.connect("meu_banco.db")
    # Configura para retornar objetos que se comportam como dicionários
    conn.row_factory = sqlite3.Row
    return conn

# Agora você pode acessar por nome:
usuario = cursor.fetchone()
print(usuario["nome"])
```

---

## Boas Práticas

1.  **Selecione apenas o necessário:** Evite `SELECT *`. Peça apenas as colunas que você realmente vai usar. Isso economiza memória e processamento.
2.  **Use LIMIT:** Se você só precisa de 10 registros, adicione `LIMIT 10` ao SQL.
3.  **Feche o Cursor:** Embora opcional em scripts simples, fechar o cursor após a consulta libera recursos.

## Resumo
- `execute("SELECT ...")` envia a consulta.
- `fetchone()` pega um registro.
- `fetchall()` pega todos os registros.
- `row_factory = sqlite3.Row` facilita o acesso aos dados por nome de coluna.
