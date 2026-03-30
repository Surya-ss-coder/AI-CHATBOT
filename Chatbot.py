from groq import Groq
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
MEMORY_FILE = "memory.json"

client = Groq(api_key=API_KEY)
embed_model = SentenceTransformer("all-MiniLM-L6-v2")


if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        texts = json.load(f)
else:
    texts = []


def build_index(texts):
    if len(texts) == 0:
        return None
    vectors = embed_model.encode(texts).astype("float32")
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)
    return index

index = build_index(texts)


def get_relevant_context(query, k=3):
    if index is None or len(texts) == 0:
        return ""

    q_vec = embed_model.encode([query]).astype("float32")
    D, I = index.search(q_vec, k=min(k, len(texts)))

    return "\n".join([texts[i] for i in I[0]])


def should_store(user_msg, bot_reply):
    # store only useful info
    keywords = ["my name", "i like", "i love", "i am", "i built", "project"]
    combined = (user_msg + " " + bot_reply).lower()

    return any(k in combined for k in keywords)


print("Smart Chatbot Ready (type 'exit')")

def get_response(user_msg):
    global index, texts

    # 1. Retrieve relevant memory
    context = get_relevant_context(user_msg)

    # 2. LLM response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Use context if relevant. Be concise."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {user_msg}"}
        ]
    )

    bot_reply = response.choices[0].message.content

    # 3. Store IMPORTANT memory only
    if should_store(user_msg, bot_reply):
        new_memory = f"User: {user_msg} | Bot: {bot_reply}"
        texts.append(new_memory)

        with open(MEMORY_FILE, "w") as f:
            json.dump(texts, f, indent=2)

        # rebuild index
        index = build_index(texts)

    return bot_reply