import sqlite3

def create_db():
    conn = sqlite3.connect("knowledge_base.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            filename TEXT,
            chunk_text TEXT
        )
    """)
    conn.commit()
    return conn

def insert_chunks(conn, filename, chunks):
    for chunk in chunks:
        conn.execute(
            "INSERT INTO documents (filename, chunk_text) VALUES (?, ?)",
            (filename, chunk)
        )
    conn.commit()

def keyword_search(conn, keyword):
    cursor = conn.execute(
        "SELECT chunk_text FROM documents WHERE chunk_text LIKE ?",
        (f"%{keyword}%",)
    )
    return [row[0] for row in cursor.fetchall()]