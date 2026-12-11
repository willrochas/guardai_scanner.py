import hashlib
import sqlite3

# Exemplo intencional de vulnerabilidades para teste do GuardAI
API_KEY = "sk_live_9876543210secrettoken"

def buscar_usuario(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Vulnerável a SQL Injection
    query = f"SELECT * FROM usuarios WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()

def gerar_hash_senha(senha):
    # Uso de algoritmo fraco (MD5)
    return hashlib.md5(senha.encode()).hexdigest()

def executar_comando(payload):
    # Desserialização / Execução insegura
    return eval(payload)
