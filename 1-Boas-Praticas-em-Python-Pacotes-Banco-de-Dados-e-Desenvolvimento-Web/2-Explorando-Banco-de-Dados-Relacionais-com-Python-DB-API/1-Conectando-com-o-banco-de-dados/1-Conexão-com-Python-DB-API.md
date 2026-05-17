# Conectando com o Banco de Dados em Python (DB-API)

Para que o Python se comunique com bancos de dados relacionais, ele utiliza um padrão chamado **DB-API (Python Database API Specification)**, atualmente na versão 2.0 (definida pela **PEP 249**).

## O que é a DB-API?
A DB-API é uma especificação que define como os módulos de conexão com bancos de dados devem se comportar. Isso garante que, se você aprender a usar o módulo do SQLite, terá muita facilidade para usar o do PostgreSQL, MySQL ou Oracle, pois os métodos e a estrutura são praticamente os mesmos.

## Fluxo Básico de Conexão

O processo de interação com o banco segue sempre estes passos:

1.  **Importar o Driver:** Importar o módulo específico do banco (ex: `import sqlite3`).
2.  **Estabelecer Conexão (`connect`):** Criar um objeto de conexão que abre o canal de comunicação com o banco.
3.  **Criar um Cursor (`cursor`):** O cursor é o objeto que executa os comandos SQL e percorre os resultados.
4.  **Executar Comandos (`execute`):** Enviar o SQL para o banco.
5.  **Persistir Mudanças (`commit`):** Necessário para comandos que alteram dados (INSERT, UPDATE, DELETE).
6.  **Fechar Conexão (`close`):** Sempre fechar para liberar recursos do sistema.

---

## Exemplo Prático com SQLite

```python
import sqlite3

# 1. Conectando (SQLite cria o arquivo se não existir)
conexao = sqlite3.connect("meu_banco.db")

# 2. Criando o cursor
cursor = conexao.cursor()

# 3. Executando um comando
cursor.execute("CREATE TABLE IF NOT EXISTS teste (id INTEGER, nome TEXT)")

# 4. Inserindo dados (usando placeholders '?' para segurança)
cursor.execute("INSERT INTO teste VALUES (?, ?)", (1, "Exemplo"))

# 5. Comitando as alterações
conexao.commit()

# 6. Consultando dados
cursor.execute("SELECT * FROM teste")
print(cursor.fetchall())

# 7. Fechando tudo
cursor.close()
conexao.close()
```

## Por que usar Placeholders (`?`)?
**Nunca** use f-strings ou concatenação de strings para inserir variáveis em comandos SQL, como:
`cursor.execute(f"INSERT INTO usuarios VALUES ('{nome}')")` ❌ **PERIGOSO**

Isso expõe seu código a **SQL Injection**. Use sempre placeholders:
`cursor.execute("INSERT INTO usuarios VALUES (?)", (nome,))` ✅ **SEGURO**

## Tratamento de Erros
É uma boa prática envolver a conexão em um bloco `try/except` para lidar com falhas de conexão ou erros de sintaxe SQL.
