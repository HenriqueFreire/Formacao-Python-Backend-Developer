# Boas Práticas com Bancos de Dados em Python

Trabalhar com bancos de dados exige atenção a detalhes que garantem a segurança, a performance e a estabilidade da aplicação. Abaixo estão as principais boas práticas recomendadas.

## 1. Use Gerenciadores de Contexto (`with`)

Em vez de abrir e fechar conexões manualmente, utilize a instrução `with`. Isso garante que a conexão seja encerrada corretamente, mesmo se ocorrer um erro no meio do processo.

**Nota:** No `sqlite3`, o `with conexao:` realiza o `commit` automaticamente se não houver erros, ou `rollback` se houver, mas ele **não fecha** a conexão automaticamente. Você ainda precisa fechar a conexão ou usar um gerenciador de contexto customizado.

```python
with sqlite3.connect("banco.db") as conexao:
    cursor = conexao.cursor()
    cursor.execute("...")
# Commit automático aqui se não houve exceção
```

## 2. Tratamento de Exceções

Sempre envolva operações de banco de dados em blocos `try...except`. Utilize as exceções específicas do módulo (ex: `sqlite3.Error`, `sqlite3.IntegrityError`).

## 3. Segurança (SQL Injection)

**Nunca** utilize f-strings ou concatenação para montar suas queries. Use sempre **Placeholders**.

```python
# ERRADO
cursor.execute(f"SELECT * FROM users WHERE nome = '{nome}'")

# CORRETO
cursor.execute("SELECT * FROM users WHERE nome = ?", (nome,))
```

## 4. Performance

- **Selecione apenas o necessário:** Evite `SELECT *`.
- **Use Índices:** Crie índices em colunas que são frequentemente usadas em cláusulas `WHERE`.
- **Inserções em Lote:** Use `executemany()` para inserir múltiplos registros de uma vez.

## 5. Row Factory

Utilize `conexao.row_factory = sqlite3.Row` para facilitar a leitura do código, permitindo acessar colunas pelo nome.

## 6. Camada de Abstração (DAO / Repositórios)

Evite espalhar comandos SQL por todo o seu código. Crie funções ou classes dedicadas para lidar com o banco de dados. Isso facilita a manutenção e permite trocar de banco de dados no futuro com menos esforço.

---

## Resumo de Checklist
- [ ] Estou usando Placeholders?
- [ ] Minha conexão será fechada em caso de erro?
- [ ] Estou tratando erros de integridade (ex: chaves duplicadas)?
- [ ] Estou fazendo commit apenas quando necessário?
