# Removendo Registros no Banco de Dados

A remoção de dados é uma operação de **DML (Data Manipulation Language)**. Em Python, utilizamos o comando SQL `DELETE` através do método `execute()` do cursor.

## O Comando SQL DELETE

A sintaxe básica para remover um registro é:

```sql
DELETE FROM nome_da_tabela WHERE condicao;
```

> [!CAUTION]
> **O PERIGO DO WHERE (DE NOVO):** Assim como no `UPDATE`, se você esquecer a cláusula `WHERE`, o banco de dados removerá **TODOS** os registros da tabela. Esta ação é geralmente irreversível se você não tiver um backup.

---

## Práticas Recomendadas com Python

### 1. Uso de Placeholders
Nunca passe valores diretamente na string SQL para evitar SQL Injection.

```python
# Exemplo Seguro
usuario_id = 1
cursor.execute("DELETE FROM usuarios WHERE id = ?", (usuario_id,))
```

### 2. Confirmando a Remoção (`commit`)
A remoção só é definitiva após o `conexao.commit()`. Se você perceber que cometeu um erro antes de comitar, em alguns bancos de dados é possível realizar um `rollback()`, mas o SQLite em modo padrão costuma aplicar mudanças simples rapidamente.

### 3. Verificando a Exclusão
Use o `cursor.rowcount` para confirmar se algum registro foi realmente deletado.

```python
if cursor.rowcount > 0:
    print("Registro removido com sucesso!")
else:
    print("Nenhum registro encontrado para remover.")
```

---

## Exemplo de Função de Remoção

Abaixo, uma implementação para remover um usuário pelo seu ID:

```python
def remover_usuario(conn, id):
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Usuário ID {id} removido com sucesso!")
        else:
            print(f"Usuário ID {id} não encontrado.")
    except sqlite3.Error as e:
        print(f"Erro ao remover: {e}")
```

## Resumo
- Use `DELETE FROM` para excluir dados.
- **Verifique o WHERE duas vezes.**
- Use placeholders `?`.
- Chame `commit()` para confirmar.
