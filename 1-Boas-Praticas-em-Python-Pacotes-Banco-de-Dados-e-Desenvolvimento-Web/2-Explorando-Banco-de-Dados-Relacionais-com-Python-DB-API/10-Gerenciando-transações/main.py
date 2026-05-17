import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "meu_banco.db"

def preparar_banco():
    """Configura o banco para o teste de transação."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS contas")
        cursor.execute("CREATE TABLE contas (id TEXT PRIMARY KEY, saldo REAL)")
        cursor.execute("INSERT INTO contas (id, saldo) VALUES ('A', 500.0), ('B', 500.0)")
        print("Banco preparado com as contas A e B (Saldo inicial: 500.0 cada).")

def exibir_saldos(msg):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM contas")
        saldos = cursor.fetchall()
        print(f"\n--- {msg} ---")
        for conta in saldos:
            print(f"Conta {conta[0]}: Saldo {conta[1]}")

def transferencia_com_erro():
    """Simula uma transferência que falha no meio e deve sofrer rollback."""
    print("\nIniciando transferência de 100 de A para B com simulação de erro...")
    
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        
        # 1. Tira de A
        cursor.execute("UPDATE contas SET saldo = saldo - 100 WHERE id = 'A'")
        print("Passo 1 concluído: Tirou 100 da conta A.")
        
        # SIMULAÇÃO DE ERRO
        # Imagine que o sistema caiu ou houve um erro de lógica/integridade
        print("Ops! Ocorreu um erro inesperado no sistema...")
        raise Exception("Erro crítico de conexão com a API de destino.")
        
        # 2. Colocaria em B (Não será alcançado)
        cursor.execute("UPDATE contas SET saldo = saldo + 100 WHERE id = 'B'")
        conn.commit()
        
    except Exception as e:
        print(f"Capturado: {e}")
        print("Executando ROLLBACK para garantir a integridade dos saldos!")
        conn.rollback()
    finally:
        conn.close()

def transferencia_sucesso():
    """Simula uma transferência concluída com sucesso."""
    print("\nIniciando transferência de 200 de B para A com sucesso...")
    
    try:
        # Usando o bloco 'with' que gerencia o commit/rollback automaticamente
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE contas SET saldo = saldo - 200 WHERE id = 'B'")
            cursor.execute("UPDATE contas SET saldo = saldo + 200 WHERE id = 'A'")
            print("Passo 1 e 2 concluídos. Commit automático executado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")

if __name__ == "__main__":
    preparar_banco()
    exibir_saldos("Saldos Iniciais")
    
    # Teste 1: Falha
    transferencia_com_erro()
    exibir_saldos("Saldos após tentativa de transferência com ERRO")
    
    # Teste 2: Sucesso
    transferencia_sucesso()
    exibir_saldos("Saldos Finais após transferência com SUCESSO")
