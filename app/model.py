import sqlite3
from pathlib import Path
from pydantic import BaseModel


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "business.db"

class Usuario(BaseModel):
    id: int
    email: str
    senha: str



def getUserByEmail(email: str):
    conexao = sqlite3.connect(DATABASE_PATH)
    conexao.row_factory = sqlite3.Row

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id, name, email, password_hash
            FROM users
            WHERE email = ?
        """, (email,))

        usuario = cursor.fetchone()

        return dict(usuario) if usuario else None

    finally:
        conexao.close()


def getUsers():
    conexao = sqlite3.connect(DATABASE_PATH)
    conexao.row_factory = sqlite3.Row

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            SELECT * FROM USERS
            """
        )

        usuario = cursor.fetchall()
        print(usuario)
        return dict(usuario) if usuario else None

    finally:
        cursor.close()


def getUserById(id):
    conexao = sqlite3.connect(DATABASE_PATH)
    conexao.row_factory = sqlite3.Row

    try:
        cursor = conexao.cursor()

        cursor.execute(
            """
            SELECT * FROM USERS WHERE ID = ?
            """, (id)
        )

        usuario = cursor.fetchone()

        return dict(usuario) if usuario else None

    finally:
        cursor.close()


def setUser(usuario: Usuario):
    conexao = sqlite3.connect(DATABASE_PATH)
    conexao.row_factory = sqlite3.Row

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            INSERT INTO USERS (email, senha) VALUES (?, ?)
            """, (usuario.email, usuario.senha)
        )
        conexao.commit()

        return {
            "Aviso": "Usuário cadastrado com sucesso!"
        }

    finally:
        cursor.close()