"""Login corrigido com consulta parametrizada. Laboratório local e didático."""
import sqlite3


def create_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
    conn.execute("INSERT INTO users VALUES (?, ?)", ("admin", "SenhaForte-Lab-123"))
    return conn


def authenticate(conn, username: str, password: str) -> bool:
    # CORRETO: SQL e valores são enviados separadamente ao driver.
    query = "SELECT 1 FROM users WHERE username = ? AND password = ?"
    return conn.execute(query, (username, password)).fetchone() is not None


if __name__ == "__main__":
    db = create_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("ACESSO CONCEDIDO" if authenticate(db, user, pwd) else "ACESSO NEGADO")
