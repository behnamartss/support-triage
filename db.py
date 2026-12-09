import psycopg
from pgvector.psycopg import register_vector

def get_conn():
    conn = psycopg.connect(
        "postgresql://postgres:postgres@localhost:5432/postgres",
        autocommit=True,
    )
    register_vector(conn)
    return conn