import json
import re

from rank_bm25 import BM25Okapi
from truthhypo import DATA_DIR
from text_rag import create_chunks

TOP_K = 3
CHUNK_SIZE = 80
CHUNK_OVERLAP = 20

# For example: tokenize("Cyclopamine inhibits Shh signaling.") will return ['cyclopamine', 'inhibits', 'shh', 'signaling']
def tokenize(text):
    return re.findall(r"\w+", text.lower())

def build_bm25_index():
    with open(DATA_DIR / "corpus.json", "r") as file:
        corpus = json.load(file)

    articles = corpus["articles"]

    chunks = create_chunks(
        articles,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    tokenized_chunks = [
        tokenize(chunk["text"])
        for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)

    return bm25, chunks

def retrieve_text_evidence(claim, bm25, chunks, top_k=TOP_K):
    tokenized_query = tokenize(claim)

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    evidence = []

    max_score = float(max(scores))

    if max_score <= 0:
        return evidence

    for i in ranked_indices[:top_k]:
        score = float(scores[i])

        if score <= 0:
            continue

        evidence.append({
            "pmid": chunks[i]["pmid"],
            "title": chunks[i]["title"],
            "text": chunks[i]["text"],
            "bm25_score": score,
            "initial_strength": score / max_score
        })

    return evidence


if __name__ == "__main__":
    bm25, chunks = build_bm25_index()

    print("Total chunks:", len(chunks))

    claim = "Cyclopamine binds to Smoothened."

    evidence = retrieve_text_evidence(
        claim,
        bm25,
        chunks
    )

    print("Claim:", claim)
    print(json.dumps(evidence, indent=4))