import psycopg2

def create_connection():
    conn = psycopg2.connect(
        dbname='gwponto',
        user='postgres',
        password='q1w2e3',
        host='localhost',
        port='5432'
    )
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id SERIAL PRIMARY KEY,
            usuario VARCHAR(50) UNIQUE,
            senha VARCHAR(50)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ponto (
            id SERIAL PRIMARY KEY,
            usuario VARCHAR(50),
            horario TIMESTAMP,
            tipo VARCHAR(10)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def get_usuarios():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT usuario FROM usuarios ORDER BY usuario")
    usuarios = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return usuarios

def validar_usuario(usuario, senha):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT senha FROM usuarios WHERE usuario = %s", (usuario,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    if result and result[0] == senha:
        return True
    return False

def save_attendance(username, horario=None, tipo=None):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
            INSERT INTO ponto (usuario, horario, tipo)
            VALUES (%s, %s, %s)
        """, (username, horario, tipo))
    conn.commit()
    cursor.close()
    conn.close()

create_table()