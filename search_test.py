from fastembed import TextEmbedding
from db import get_conn

model = TextEmbedding("BAAI/bge-small-en-v1.5")

texts = [
    "You can reset your card PIN in the mobile app under Settings.",
    "International transfers usually arrive within 3 business days.",
    "To report a lost card, call the number on the back of your card.",
]
vectors = list(model.embed(texts))

with get_conn() as conn:
    conn.execute("DELETE FROM chunks WHERE source = 'test'")
    for text, vec in zip(texts, vectors):
        conn.execute(
            "INSERT INTO chunks (source, content, embedding) VALUES (%s, %s, %s)",
            ("test", text, vec),
        )
    question = "I lost my card, what should I do?"
    q_vec = list(model.embed([question]))[0]
    rows = conn.execute(
        "SELECT content, embedding <=> %s AS distance FROM chunks ORDER BY distance LIMIT 2",
        (q_vec,),
    ).fetchall()

for content, distance in rows:
    print(round(distance, 3), content)