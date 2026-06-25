import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "host":     "ep-holy-resonance-acpxg7oc.sa-east-1.aws.neon.tech",
    "dbname":   "neondb",
    "user":     "neondb_owner",
    "password": "npg_8aPrNQ1mxvsz",
    "port":     "5432",
    "sslmode":  "require"
}

def conectar():
    return psycopg2.connect(**DB_CONFIG)

def criar_tabelas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS generos (
            id   SERIAL PRIMARY KEY,
            nome VARCHAR(60) NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS filmes (
            id         SERIAL PRIMARY KEY,
            titulo     VARCHAR(120) NOT NULL,
            ano        INTEGER      NOT NULL,
            duracao    INTEGER      NOT NULL,
            nota       NUMERIC(3,1) NOT NULL,
            id_genero  INTEGER REFERENCES generos(id)
        )
    """)
    conn.commit()
    cur.close()
    conn.close()
