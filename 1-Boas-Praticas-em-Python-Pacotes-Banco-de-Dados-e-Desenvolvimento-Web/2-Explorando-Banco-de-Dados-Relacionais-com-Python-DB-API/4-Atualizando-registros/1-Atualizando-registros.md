# Atualizando Registros no Banco de Dados

A atualização de dados é uma operação de **DML (Data Manipulation Language)**. Em Python, utilizamos o comando SQL `UPDATE` através do método `execute()` do cursor.

## O Comando SQL UPDATE

A sintaxe básica para atualizar um registro é:

```sql
UPDATE nome_da_tabela 
SET coluna1 = valor1, coluna2 = valor2 
WHERE condicao;
```

> [!CAUTION]
> **O PERIGO DO WHERE:** Se você esquecer a cláusula `WHERE`, o banco de dados atualizará **TODOS** os registros da tabela com os novos valores.

---

## Práticas Recomendadas com Python

### 1. Uso de Placeholders
Assim como na inserção, use sempre placeholders para evitar SQL Injection.

```python
# Exemplo Seguro
novo_nome = "Henrique Silva"
usuario_id = 1
cursor.execute("UPDATE usuarios SET nome = ? WHERE id = ?", (novo_nome, usuario_id))
```

### 2. Confirmando a Alteração (`commit`)
Alterações feitas com `UPDATE` só são persistidas no disco após o `conexao.commit()`.

### 3. Verificando se algo foi alterado
O cursor possui o atributo `rowcount`, que informa quantas linhas foram afetadas pelo último comando. Isso é útil para saber se o registro que você tentou atualizar realmente existia.

```python
if cursor.rowcount > 0:
    print("Registro atualizado com sucesso!")
else:
    print("Nenhum registro encontrado com o ID fornecido.")
```

---

## Exemplo de Função de Atualização

Abaixo, uma implementação comum para atualizar o nome e o email de um usuário pelo seu ID:

```python
def atualizar_usuario(conn, id, nome, email):
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE usuarios SET nome = ?, email = ? WHERE id = ?", (nome, email, id))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Usuário ID {id} atualizado com sucesso!")
        else:
            print(f"Usuário ID {id} não encontrado.")
    except sqlite3.Error as e:
        print(f"Erro ao atualizar: {e}")
```

## Resumo
- Use `UPDATE` para modificar dados existentes.
- **Sempre** use a cláusula `WHERE`.
- Use placeholders `?` para passar os valores.
- Chame `commit()` para salvar.
