import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "meu_banco.db"

def dict_factory(cursor, row):
    """Factory customizada para retornar um dicionário puro."""
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

def preparar_banco():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS usuarios")
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, email TEXT)")
    cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", ("Henrique", "henrique@exemplo.com"))
    conn.commit()
    conn.close()

def exemplo_com_tupla():
    print("\n--- Exemplo Padrão (Tupla) ---")
    conn = sqlite3.connect(DB_PATH)
    # Por padrão, row_factory é None (retorna tuplas)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    row = cursor.fetchone()
    print(f"Tipo do retorno: {type(row)}")
    print(f"Acesso por índice [1]: {row[1]}")
    conn.close()

def exemplo_com_sqlite_row():
    print("\n--- Exemplo com sqlite3.Row ---")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    row = cursor.fetchone()
    print(f"Tipo do retorno: {type(row)}")
    print(f"Acesso por nome ['nome']: {row['nome']}")
    print(f"Acesso por índice [2]: {row[2]}")
    conn.close()

def exemplo_com_dict_customizado():
    print("\n--- Exemplo com Dict Factory Customizada ---")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = dict_factory
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    row = cursor.fetchone()
    print(f"Tipo do retorno: {type(row)}")
    print(f"Conteúdo: {row}")
    print(f"Acesso por chave ['email']: {row['email']}")
    conn.close()

if __name__ == "__main__":
    preparar_banco()
    
    exemplo_com_tupla()
    exemplo_com_sqlite_row()
    exemplo_com_dict_customizado()
