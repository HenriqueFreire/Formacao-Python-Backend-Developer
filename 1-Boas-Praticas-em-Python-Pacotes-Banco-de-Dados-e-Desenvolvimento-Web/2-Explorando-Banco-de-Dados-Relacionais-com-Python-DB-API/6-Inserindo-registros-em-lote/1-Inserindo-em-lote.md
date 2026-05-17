# Inserindo Registros em Lote (Batch Insert)

Em projetos reais, é comum precisarmos inserir centenas ou milhares de registros de uma vez. Fazer isso chamando `execute()` em um loop é extremamente ineficiente, pois cada chamada abre uma transação ou gera overhead de comunicação com o banco.

A solução para isso é o método **`executemany()`**.

## Por que usar `executemany()`?

1.  **Performance:** É muito mais rápido, pois o banco de dados pode otimizar a inserção de múltiplos registros em uma única operação interna.
2.  **Transacional:** Facilita garantir que, se um registro falhar, nenhum seja inserido (se usado corretamente dentro de uma transação).
3.  **Código Limpo:** Você separa a lógica de preparação dos dados da lógica de persistência.

---

## Como usar o `executemany()`

O método recebe dois argumentos:
1.  A string SQL com placeholders (`?`).
2.  Uma **lista de tuplas** (ou iterável), onde cada tupla contém os dados de um registro.

### Exemplo em Python:

```python
dados = [
    ("Alice", "alice@email.com"),
    ("Bob", "bob@email.com"),
    ("Charlie", "charlie@email.com")
]

cursor.executemany("INSERT INTO usuarios (nome, email) VALUES (?, ?)", dados)
conexao.commit()
```

---

## Exemplo de Função de Inserção em Lote

```python
def inserir_em_lote(conn, lista_usuarios):
    try:
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO usuarios (nome, email) VALUES (?, ?)", lista_usuarios)
        conn.commit()
        print(f"{cursor.rowcount} registros inseridos com sucesso!")
    except sqlite3.Error as e:
        print(f"Erro ao inserir em lote: {e}")
```

## Dicas de Performance

- **Tamanho do Lote:** Se você estiver inserindo milhões de registros, não envie todos de uma vez (pode estourar a memória). Divida em lotes menores, por exemplo, de 1000 em 1000.
- **Transações Manuais:** No SQLite, envolver o `executemany` explicitamente entre um `BEGIN` e um `COMMIT` pode aumentar ainda mais a velocidade.

## Resumo
- Use `executemany()` para inserir múltiplos dados.
- Prepare os dados como uma lista de tuplas.
- É a forma correta e profissional de lidar com grandes volumes de dados iniciais ou migrações.
