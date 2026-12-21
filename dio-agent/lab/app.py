"""ATENÇÃO: código propositalmente vulnerável. Use só localmente."""
import sqlite3


def criar_banco():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    db.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-laboratorio')")
    return db


def login(db, nome, senha):
    sql = f"SELECT nome FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return db.execute(sql).fetchone() is not None


if __name__ == "__main__":
    ok = login(criar_banco(), input("Usuário: "), input("Senha: "))
    print("Acesso liberado" if ok else "Acesso negado")
