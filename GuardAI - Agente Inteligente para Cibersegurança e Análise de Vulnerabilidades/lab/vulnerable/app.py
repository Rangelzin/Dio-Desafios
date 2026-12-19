"""Laboratório GuardAI — versão vulnerável.

Objetivo: simular um login com SQL montado por concatenação de strings
usando SQLite local, apenas para fins educacionais e análise estática.

Aviso: código intencionalmente vulnerável a SQL Injection (uso em laboratório).
"""
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
