import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_relevant_reviews(query, posts):
    # Flatten reviews into DataFrame
    flat_data = []
    for post in posts:
        for review in post["reviews"]:
            flat_data.append({
                "Post Title": post["post_title"],
                "Review Text": review["text"],
                "Score": review["score"]
            })
    df = pd.DataFrame(flat_data)

    if df.empty:
        return []

    df = df.sort_values(by="Score", ascending=False)
    texts = (df["Post Title"] + " -- " + df["Review Text"]).tolist()

    # Embeddings + FAISS
    embeddings = model.encode(texts)
    index = faiss.IndexFlatL2(len(embeddings[0]))
    index.add(np.array(embeddings))

    query_embed = model.encode([query])
    _, I = index.search(np.array(query_embed), k=5)
    return [texts[i] for i in I[0]]
