import sqlite3
from pathlib import Path

# Definindo o caminho do banco de dados
DB_PATH = Path(__file__).parent / "meu_banco.db"

def conectar():
    """Estabelece conexão com o banco de dados SQLite."""
    try:
        conn = sqlite3.connect(DB_PATH)
        # Habilita o acesso aos resultados por nome de coluna (como dicionário)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar: {e}")
        return None

def preparar_banco(conn):
    """Cria tabela e insere dados iniciais para consulta."""
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS usuarios")
    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)
    
    dados = [
        ("Guilherme", "guilherme@exemplo.com"),
        ("Chappie", "chappie@exemplo.com"),
        ("Melina", "melina@exemplo.com")
    ]
    cursor.executemany("INSERT INTO usuarios (nome, email) VALUES (?, ?)", dados)
    conn.commit()

def recuperar_um_usuario(conn, id):
    """Demonstra o uso de fetchone()."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id,))
    usuario = cursor.fetchone()
    
    print(f"\n--- Recuperando usuário ID {id} (fetchone) ---")
    if usuario:
        # Graças ao row_factory, podemos usar o nome da coluna
        print(f"Nome: {usuario['nome']} | Email: {usuario['email']}")
    else:
        print("Usuário não encontrado.")

def recuperar_todos_usuarios(conn):
    """Demonstra o uso de fetchall()."""
    cursor = conn.cursor()
    cursor.execute("SELECT nome, email FROM usuarios") # Boa prática: apenas colunas necessárias
    usuarios = cursor.fetchall()
    
    print("\n--- Recuperando todos os usuários (fetchall) ---")
    for row in usuarios:
        print(f"Usuário: {row['nome']} | E-mail: {row['email']}")

if __name__ == "__main__":
    conexao = conectar()
    
    if conexao:
        preparar_banco(conexao)
        
        # Testando fetchall
        recuperar_todos_usuarios(conexao)
        
        # Testando fetchone
        recuperar_um_usuario(conexao, 2)
        recuperar_um_usuario(conexao, 99) # Não existe
        
        conexao.close()
