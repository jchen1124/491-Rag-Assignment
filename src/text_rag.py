from sentence_transformers import SentenceTransformer
import faiss

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

from pubtator import (
    search_articles,
    extract_pmids,
    fetch_abstracts,
    extract_articles
)


def collect_articles(gene, num_pages=5):
    all_pmids = []

    # Retrieve PMIDs from multiple pages
    for page in range(1, num_pages + 1):
        results = search_articles(gene, page)
        pmids = extract_pmids(results)

        if not pmids:
            break

        all_pmids.extend(pmids)

    # Remove duplicate PMIDs
    all_pmids = list(dict.fromkeys(all_pmids))

    articles = []

    # Retrieve articles in batches of 10
    for i in range(0, len(all_pmids), 10):
        batch = all_pmids[i:i + 10]

        data = fetch_abstracts(batch)
        articles.extend(extract_articles(data))

    return articles

def create_chunks(articles, chunk_size=80, overlap=20):
    chunks = []

    for article in articles:
        words = article["abstract"].split()

        for start in range(0, len(words), chunk_size - overlap):
            end = start + chunk_size
            text = " ".join(words[start:end])

            chunks.append({
                "pmid": article["pmid"],
                "title": article["title"],
                "text": text
            })

            if end >= len(words):
                break

    return chunks

def build_index(chunks, model):
    texts = [chunk["text"] for chunk in chunks]

    # Generate embeddings for each chunk
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    embeddings = embeddings.astype("float32")

    # Create the vector index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)

    # Store embeddings in the index
    index.add(embeddings)

    return index


if __name__ == "__main__":
    articles = collect_articles("JAK1")
    print("Total valid articles:", len(articles))

    chunks = create_chunks(articles)
    print("Total chunks:", len(chunks))

    model = SentenceTransformer(EMBEDDING_MODEL)

    index = build_index(chunks, model)

    print("Embedding dimension:", index.d)
    print("Total vectors in index:", index.ntotal)