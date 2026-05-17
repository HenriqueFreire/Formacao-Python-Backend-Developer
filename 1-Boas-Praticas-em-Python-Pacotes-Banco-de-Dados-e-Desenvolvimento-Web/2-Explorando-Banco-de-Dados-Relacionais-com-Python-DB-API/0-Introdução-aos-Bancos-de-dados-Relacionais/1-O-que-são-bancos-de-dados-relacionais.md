# O que são Bancos de Dados Relacionais?

Um **Banco de Dados Relacional (BDR)** é um tipo de banco de dados que armazena e fornece acesso a pontos de dados que estão relacionados entre si. Eles são baseados no modelo relacional, uma forma intuitiva e direta de representar dados em tabelas.

## Conceitos Fundamentais

### 1. Tabelas (Entidades)
No modelo relacional, os dados são organizados em **tabelas** (também chamadas de relações). Cada tabela representa um tipo de objeto ou entidade, como "Clientes", "Produtos" ou "Pedidos".

### 2. Colunas (Atributos)
As colunas de uma tabela definem os atributos dos dados. Por exemplo, na tabela "Clientes", poderíamos ter colunas para `id`, `nome`, `email` e `telefone`.

### 3. Linhas (Registros/Tuplas)
Cada linha em uma tabela representa um registro individual. Se a tabela for "Clientes", cada linha será um cliente específico.

### 4. Chaves (Keys)
As chaves são usadas para identificar registros e estabelecer relações:
- **Chave Primária (Primary Key - PK):** Um identificador único para cada linha em uma tabela (ex: `id_cliente`). Não pode haver dois registros com a mesma PK.
- **Chave Estrangeira (Foreign Key - FK):** Uma coluna que estabelece um link entre os dados de duas tabelas. Ela referencia a Chave Primária de outra tabela.

---

## Exemplo Visual

### Tabela: `usuarios`
| id (PK) | nome | email |
| :--- | :--- | :--- |
| 1 | Alice Silva | alice@email.com |
| 2 | Bob Souza | bob@email.com |

### Tabela: `pedidos`
| id (PK) | data | usuario_id (FK) | valor |
| :--- | :--- | :--- | :--- |
| 101 | 2023-10-01 | 1 | 150.00 |
| 102 | 2023-10-05 | 1 | 45.00 |
| 103 | 2023-10-06 | 2 | 300.00 |

No exemplo acima, a coluna `usuario_id` na tabela `pedidos` é uma **Chave Estrangeira** que aponta para o `id` na tabela `usuarios`, permitindo saber qual usuário fez cada pedido.
