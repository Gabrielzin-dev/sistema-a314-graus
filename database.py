"""
database.py
Conexão com SQLite e operações do sistema.
"""

import sqlite3
import csv
from models import criar_tabelas

DB_NAME = "eventos_a314_graus.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def inicializar_banco():
    conn = conectar()
    cursor = conn.cursor()
    criar_tabelas(cursor)
    conn.commit()
    conn.close()


# BANDAS
def cadastrar_banda(nome, genero, contato):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO bandas (nome, genero, contato) VALUES (?, ?, ?)", (nome, genero, contato))
    conn.commit()
    conn.close()


def listar_bandas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, genero, contato FROM bandas ORDER BY nome")
    dados = cursor.fetchall()
    conn.close()
    return dados


def atualizar_banda(banda_id, nome, genero, contato):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE bandas SET nome=?, genero=?, contato=? WHERE id=?", (nome, genero, contato, banda_id))
    conn.commit()
    alterados = cursor.rowcount
    conn.close()
    return alterados


def excluir_banda(banda_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM evento_bandas WHERE banda_id=?", (banda_id,))
    cursor.execute("DELETE FROM bandas WHERE id=?", (banda_id,))
    conn.commit()
    alterados = cursor.rowcount
    conn.close()
    return alterados


# LOCAIS
def cadastrar_local(nome, endereco, capacidade):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO locais (nome, endereco, capacidade) VALUES (?, ?, ?)", (nome, endereco, capacidade))
    conn.commit()
    conn.close()


def listar_locais():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, endereco, capacidade FROM locais ORDER BY nome")
    dados = cursor.fetchall()
    conn.close()
    return dados


def atualizar_local(local_id, nome, endereco, capacidade):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE locais SET nome=?, endereco=?, capacidade=? WHERE id=?", (nome, endereco, capacidade, local_id))
    conn.commit()
    alterados = cursor.rowcount
    conn.close()
    return alterados


def excluir_local(local_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM eventos WHERE local_id=?", (local_id,))
    eventos = cursor.fetchall()

    for evento in eventos:
        cursor.execute("DELETE FROM evento_bandas WHERE evento_id=?", (evento[0],))

    cursor.execute("DELETE FROM eventos WHERE local_id=?", (local_id,))
    cursor.execute("DELETE FROM locais WHERE id=?", (local_id,))
    conn.commit()
    alterados = cursor.rowcount
    conn.close()
    return alterados


# EVENTOS
def cadastrar_evento(data, local_id, valor_ingresso, bandas_ids):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO eventos (data, local_id, valor_ingresso) VALUES (?, ?, ?)",
        (data, local_id, valor_ingresso)
    )
    evento_id = cursor.lastrowid

    for banda_id in bandas_ids:
        cursor.execute(
            "INSERT INTO evento_bandas (evento_id, banda_id) VALUES (?, ?)",
            (evento_id, banda_id)
        )

    conn.commit()
    conn.close()


def listar_eventos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.id, e.data, l.nome, l.endereco, l.capacidade, e.valor_ingresso
        FROM eventos e
        INNER JOIN locais l ON l.id = e.local_id
        ORDER BY e.data
    """)
    dados = cursor.fetchall()
    conn.close()
    return dados


def atualizar_evento(evento_id, data, local_id, valor_ingresso, bandas_ids):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE eventos SET data=?, local_id=?, valor_ingresso=? WHERE id=?",
        (data, local_id, valor_ingresso, evento_id)
    )

    if cursor.rowcount == 0:
        conn.close()
        return 0

    cursor.execute("DELETE FROM evento_bandas WHERE evento_id=?", (evento_id,))

    for banda_id in bandas_ids:
        cursor.execute(
            "INSERT INTO evento_bandas (evento_id, banda_id) VALUES (?, ?)",
            (evento_id, banda_id)
        )

    conn.commit()
    conn.close()
    return 1


def excluir_evento(evento_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM evento_bandas WHERE evento_id=?", (evento_id,))
    cursor.execute("DELETE FROM eventos WHERE id=?", (evento_id,))
    conn.commit()
    alterados = cursor.rowcount
    conn.close()
    return alterados


def listar_bandas_por_evento(evento_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.id, b.nome, b.genero, b.contato
        FROM bandas b
        INNER JOIN evento_bandas eb ON eb.banda_id = b.id
        WHERE eb.evento_id=?
        ORDER BY b.nome
    """, (evento_id,))
    dados = cursor.fetchall()
    conn.close()
    return dados


def buscar_eventos_por_data(data):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.id, e.data, l.nome, l.endereco, l.capacidade, e.valor_ingresso
        FROM eventos e
        INNER JOIN locais l ON l.id = e.local_id
        WHERE e.data LIKE ?
        ORDER BY e.data
    """, (f"%{data}%",))
    dados = cursor.fetchall()
    conn.close()
    return dados


def buscar_eventos_por_local(local):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.id, e.data, l.nome, l.endereco, l.capacidade, e.valor_ingresso
        FROM eventos e
        INNER JOIN locais l ON l.id = e.local_id
        WHERE l.nome LIKE ?
        ORDER BY e.data
    """, (f"%{local}%",))
    dados = cursor.fetchall()
    conn.close()
    return dados


def exportar_eventos_csv(nome_arquivo="shows_exportados.csv"):
    eventos = listar_eventos()

    with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo, delimiter=";")
        writer.writerow(["ID", "Data", "Local", "Endereço", "Capacidade", "Valor do Ingresso"])

        for evento in eventos:
            writer.writerow(evento)

    return nome_arquivo
