"""
models.py
Criação das tabelas do sistema.
"""

def criar_tabelas(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bandas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            genero TEXT NOT NULL,
            contato TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locais (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            endereco TEXT NOT NULL,
            capacidade INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            local_id INTEGER NOT NULL,
            valor_ingresso REAL NOT NULL,
            FOREIGN KEY (local_id) REFERENCES locais(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evento_bandas (
            evento_id INTEGER NOT NULL,
            banda_id INTEGER NOT NULL,
            PRIMARY KEY (evento_id, banda_id),
            FOREIGN KEY (evento_id) REFERENCES eventos(id),
            FOREIGN KEY (banda_id) REFERENCES bandas(id)
        )
    """)
