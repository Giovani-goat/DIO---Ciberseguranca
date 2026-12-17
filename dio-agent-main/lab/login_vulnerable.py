"""Login deliberadamente vulnerável para demonstração local de SQL Injection.

NÃO exponha este módulo em rede nem reutilize em produção.
"""
import sqlite3


def create_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
    conn.execute("INSERT INTO users VALUES (?, ?)", ("admin", "SenhaForte-Lab-123"))
    return conn


def authenticate(conn, username: str, password: str) -> bool:
    # VULNERÁVEL: entrada do usuário altera a estrutura da instrução SQL.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    db = create_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("ACESSO CONCEDIDO" if authenticate(db, user, pwd) else "ACESSO NEGADO")
