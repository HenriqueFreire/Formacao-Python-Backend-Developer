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

def atualizar_usuario(conn, id, nome, email):
    """Atualiza os dados de um usuário pelo ID."""
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE usuarios SET nome = ?, email = ? WHERE id = ?", (nome, email, id))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Usuário ID {id} atualizado com sucesso!")
        else:
            print(f"Usuário ID {id} não encontrado.")
    except sqlite3.Error as e:
        print(f"Erro ao atualizar: {e}")

def listar_usuarios(conn):
    """Lista todos os usuários cadastrados."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    
    print("\n--- Lista de Usuários ---")
    for user in usuarios:
        print(f"ID: {user[0]} | Nome: {user[1]} | Email: {user[2]}")

if __name__ == "__main__":
    conexao = conectar()
    
    if conexao:
        criar_tabela(conexao)
        
        # Garante que temos dados para atualizar
        inserir_usuario(conexao, "Henrique", "henrique@exemplo.com")
        
        print("Antes da atualização:")
        listar_usuarios(conexao)
        
        # Atualizando o usuário de ID 1
        print("\nAtualizando usuário...")
        atualizar_usuario(conexao, 1, "Henrique Alterado", "novo_email@exemplo.com")
        
        print("\nDepois da atualização:")
        listar_usuarios(conexao)
        
        conexao.close()
