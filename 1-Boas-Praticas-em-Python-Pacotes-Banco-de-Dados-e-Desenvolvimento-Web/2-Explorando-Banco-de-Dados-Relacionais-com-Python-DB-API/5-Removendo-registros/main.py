import sqlite3
from pathlib import Path

# Definindo o caminho do banco de dados
DB_PATH = Path(__file__).parent / "meu_banco.db"

def conectar():
    """Estabelece conexão com o banco de dados SQLite."""
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar: {e}")
        return None

def criar_tabela(conn):
    """Cria uma tabela simples para teste."""
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao criar tabela: {e}")

def inserir_usuario(conn, nome, email):
    """Insere um novo usuário."""
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
        conn.commit()
    except sqlite3.Error:
        pass

def remover_usuario(conn, id):
    """Remove um usuário pelo ID."""
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Usuário ID {id} removido com sucesso!")
        else:
            print(f"Usuário ID {id} não encontrado.")
    except sqlite3.Error as e:
        print(f"Erro ao remover: {e}")

def listar_usuarios(conn):
    """Lista todos os usuários cadastrados."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    
    print("\n--- Lista de Usuários ---")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    for user in usuarios:
        print(f"ID: {user[0]} | Nome: {user[1]} | Email: {user[2]}")

if __name__ == "__main__":
    conexao = conectar()
    
    if conexao:
        criar_tabela(conexao)
        
        # Garante que temos um dado para remover
        inserir_usuario(conexao, "Henrique para Remover", "remover@exemplo.com")
        
        print("Antes da remoção:")
        listar_usuarios(conexao)
        
        # Removendo o usuário
        # Nota: O ID pode variar se você rodou o script várias vezes, 
        # mas aqui pegamos o último inserido para garantir.
        cursor = conexao.cursor()
        cursor.execute("SELECT id FROM usuarios WHERE email = ?", ("remover@exemplo.com",))
        result = cursor.fetchone()
        
        if result:
            user_id = result[0]
            print(f"\nRemovendo usuário de ID {user_id}...")
            remover_usuario(conexao, user_id)
        
        print("\nDepois da remoção:")
        listar_usuarios(conexao)
        
        conexao.close()
