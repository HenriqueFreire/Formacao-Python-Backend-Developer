# Modelagem e Relacionamentos

A modelagem de dados é o processo de definir como os dados serão estruturados e como eles se relacionam.

## Tipos de Relacionamentos

Existem três tipos principais de relacionamentos entre tabelas:

### 1. Um para Um (1:1)
Cada registro na Tabela A está relacionado a exatamente um registro na Tabela B.
- *Exemplo:* Um `Usuario` e seu `PerfilDetalhado`.

### 2. Um para Muitos (1:N)
Um registro na Tabela A pode estar relacionado a vários registros na Tabela B, mas um registro na Tabela B está relacionado a apenas um na Tabela A. **Este é o tipo mais comum.**
- *Exemplo:* Um `Cliente` pode fazer vários `Pedidos`, mas cada `Pedido` pertence a apenas um `Cliente`.

### 3. Muitos para Muitos (N:N)
Vários registros na Tabela A estão relacionados a vários registros na Tabela B. Para implementar isso, utilizamos uma **Tabela Intermediária** (ou Tabela de Ligação).
- *Exemplo:* `Produtos` e `Pedidos`. Um pedido pode ter vários produtos, e um produto pode estar em vários pedidos.

---

## SQL: A Linguagem dos Bancos Relacionais

Para interagir com esses bancos, usamos a **SQL (Structured Query Language)**.

### Exemplo de Criação de Tabelas:
```sql
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE
);

CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    valor DECIMAL(10,2),
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);
```

### Exemplo de Consulta (Join):
Para buscar os dados de um pedido junto com o nome do cliente:
```sql
SELECT pedidos.id, clientes.nome, pedidos.valor
FROM pedidos
JOIN clientes ON pedidos.cliente_id = clientes.id;
```
