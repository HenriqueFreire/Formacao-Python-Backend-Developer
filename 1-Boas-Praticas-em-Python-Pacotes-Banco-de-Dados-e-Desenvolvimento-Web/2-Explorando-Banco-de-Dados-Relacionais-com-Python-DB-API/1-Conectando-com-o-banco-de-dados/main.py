import sqlite3
from pathlib import Path

# Definindo o caminho do banco de dados
DB_PATH = Path(__file__).parent / "meu_banco.db"

def conectar():
    """Estabelece conexão com o banco de dados SQLite."""
    try:
        # sqlite3.connect cria o arquivo se ele não existir
        conn = sqlite3.connect(DB_PATH)
        print(f"Conectado ao SQLite: {DB_PATH}")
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
        print("Tabela 'usuarios' verificada/criada com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao criar tabela: {e}")

def inserir_usuario(conn, nome, email):
    """Insere um novo usuário."""
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
        conn.commit()
        print(f"Usuário {nome} inserido com sucesso!")
    except sqlite3.IntegrityError:
        print(f"Erro: O email {email} já está cadastrado.")
    except sqlite3.Error as e:
        print(f"Erro ao inserir: {e}")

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
        
        # Inserindo alguns dados de exemplo
        inserir_usuario(conexao, "Henrique", "henrique@exemplo.com")
        inserir_usuario(conexao, "Maria", "maria@exemplo.com")
        
        # Listando
        listar_usuarios(conexao)
        
        # Fechando a conexão
        conexao.close()
        print("\nConexão fechada.")
