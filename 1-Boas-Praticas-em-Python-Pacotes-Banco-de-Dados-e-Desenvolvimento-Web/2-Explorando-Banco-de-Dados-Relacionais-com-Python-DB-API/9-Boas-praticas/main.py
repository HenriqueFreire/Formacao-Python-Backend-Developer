import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "meu_banco.db"

def criar_banco():
    """Cria a tabela inicial de forma segura."""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                )
            """)
            print("Banco de dados inicializado.")
    except sqlite3.Error as e:
        print(f"Erro ao inicializar banco: {e}")

def inserir_cliente(nome, email):
    """Insere um cliente usando gerenciador de contexto para commit/rollback."""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", (nome, email))
            # O commit é automático ao sair do bloco 'with' se não houver erro
            print(f"Cliente {nome} inserido com sucesso.")
    except sqlite3.IntegrityError:
        print(f"Erro: O e-mail '{email}' já existe na base de dados.")
    except sqlite3.Error as e:
        print(f"Erro inesperado no banco: {e}")

def listar_clientes():
    """Lista clientes usando Row Factory para melhor legibilidade."""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT id, nome, email FROM clientes")
            
            print("\n--- Lista de Clientes ---")
            for cliente in cursor.fetchall():
                print(f"[{cliente['id']}] {cliente['nome']} - {cliente['email']}")
    except sqlite3.Error as e:
        print(f"Erro ao listar clientes: {e}")

if __name__ == "__main__":
    criar_banco()
    
    # Tentando inserções
    inserir_cliente("Henrique", "henrique@exemplo.com")
    inserir_cliente("Alice", "alice@exemplo.com")
    
    # Tentando inserção duplicada para ver o tratamento de erro
    print("\nTestando erro de integridade...")
    inserir_cliente("Cópia do Henrique", "henrique@exemplo.com")
    
    listar_clientes()
