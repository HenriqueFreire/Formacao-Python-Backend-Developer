# Alterando o Row Factory no SQLite

Por padrão, o driver `sqlite3` retorna cada linha de uma consulta como uma **tupla**. Embora eficiente, isso torna o código difícil de ler e manter, pois você precisa lembrar que o índice `0` é o ID, o `1` é o Nome, e assim por diante.

O atributo **`row_factory`** da conexão permite alterar esse comportamento.

## 1. Usando `sqlite3.Row` (Recomendado)

O `sqlite3.Row` é uma classe interna que permite acessar as colunas tanto pelo **índice** quanto pelo **nome** (case-insensitive). Ele se comporta de forma muito similar a um dicionário.

### Como configurar:

```python
import sqlite3

conexao = sqlite3.connect("banco.db")
conexao.row_factory = sqlite3.Row  # Configuração mágica

cursor = conexao.cursor()
cursor.execute("SELECT id, nome FROM usuarios")
row = cursor.fetchone()

print(row["nome"]) # ✅ Muito mais legível
print(row[1])      # ✅ Ainda funciona por índice
```

---

## 2. Criando um Row Factory customizado (Dicionário Real)

Se você preferir que o retorno seja um dicionário Python puro (`dict`), pode criar uma pequena função para isso:

```python
def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

conexao.row_factory = dict_factory
```

Isso é útil quando você precisa serializar o resultado para JSON em uma API web, por exemplo.

---

## 3. Vantagens do `row_factory`

1.  **Legibilidade:** O código `usuario['email']` explica sua intenção muito melhor que `usuario[2]`.
2.  **Manutenibilidade:** Se você adicionar uma nova coluna no meio do seu `SELECT`, o acesso pelo nome da coluna continuará funcionando. Se usasse índices, seu código quebraria.
3.  **Flexibilidade:** Você pode transformar as linhas em objetos de classes, dicionários ou qualquer outra estrutura que facilite seu trabalho.

## Resumo
- O `row_factory` define o formato de saída de cada linha da consulta.
- Use `sqlite3.Row` para a maioria dos casos.
- Atribua a configuração logo após abrir a conexão.
