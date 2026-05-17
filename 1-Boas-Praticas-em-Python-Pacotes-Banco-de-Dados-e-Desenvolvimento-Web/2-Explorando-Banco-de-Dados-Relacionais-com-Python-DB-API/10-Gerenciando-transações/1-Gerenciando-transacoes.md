# Gerenciando Transações no Banco de Dados

Uma **transação** é uma unidade de trabalho que deve ser executada de forma atômica. No contexto de bancos de dados, isso significa que ou todas as operações de uma transação são salvas com sucesso, ou nenhuma delas é.

## O conceito ACID
As transações garantem quatro propriedades fundamentais:
- **Atomicidade:** Tudo ou nada. Se uma parte falha, tudo volta ao estado inicial.
- **Consistência:** O banco passa de um estado válido para outro estado válido.
- **Isolamento:** Uma transação em execução não deve interferir em outra.
- **Durabilidade:** Uma vez confirmada, a mudança é permanente (mesmo em caso de queda de energia).

---

## Comandos de Controle de Transação

### 1. `commit()`
Confirma todas as alterações feitas desde o início da transação, tornando-as permanentes no disco.

### 2. `rollback()`
Descarta todas as alterações feitas na transação atual, voltando o banco ao estado em que estava após o último `commit`.

---

## Transações no SQLite com Python

No Python, uma transação começa automaticamente quando você executa comandos DML (INSERT, UPDATE, DELETE).

### Exemplo de Transferência Bancária (O caso clássico)
Imagine que você precisa tirar dinheiro de uma conta e colocar em outra. Se o sistema cair entre as duas operações, o dinheiro "desaparece". A transação resolve isso:

```python
try:
    with sqlite3.connect("banco.db") as conn:
        cursor = conn.cursor()
        
        # 1. Tira 100 da conta A
        cursor.execute("UPDATE contas SET saldo = saldo - 100 WHERE id = 'A'")
        
        # 2. Coloca 100 na conta B
        cursor.execute("UPDATE contas SET saldo = saldo + 100 WHERE id = 'B'")
        
        # Se chegamos aqui sem erro, o bloco 'with' faz o commit automático
except Exception as e:
    # Se algo falhou, o SQLite faz o rollback automático no bloco 'with'
    print(f"Erro na transação: {e}")
```

## Por que gerenciar transações manualmente?

Às vezes você quer ter controle total sobre quando o commit acontece, ou realizar múltiplas operações complexas em diferentes tabelas que dependem umas das outras.

1.  **Integridade:** Garante que dados parciais ou inconsistentes não entrem no sistema.
2.  **Segurança:** Permite "desfazer" erros detectados por lógica de negócio em tempo de execução.

## Resumo
- Transações protegem a integridade dos seus dados.
- Use `commit` para salvar.
- Use `rollback` para cancelar.
- O bloco `with` do Python facilita muito a gestão, automatizando o commit/rollback.
