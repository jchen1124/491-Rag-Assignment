from sentence_transformers import SentenceTransformer
import faiss
from llm import generate_answer, LLM_MODEL, CONTEXT_SIZE
import json
from pathlib import Path



EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GENES = ["JAK1", "TP53", "BRCA1", "EGFR", "IL6", "TNF"]

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

from pubtator import (
    search_articles,
    extract_pmids,
    fetch_abstracts,
    extract_articles
)

def build_prompt(gene, passages):
    context = []

    for passage in passages:
        context.append(
            f"PMID: {passage['pmid']}\n"
            f"Title: {passage['title']}\n"
            f"Text: {passage['text']}"
        )

    context_text = "\n\n".join(context)

    prompt = f"""
    Using only the provided article passages, identify up to
    three chemicals that have evidence of a negative
    relationship with {gene}.

    For each chemical, provide:
    1. Chemical name
    2. Supporting PMID
    3. A short exact excerpt from the passage
    4. An explanation of what the evidence supports

    Distinguish between reduced gene expression, reduced
    protein levels, and inhibition of protein activity.

    Do not invent chemicals, citations, publication counts,
    or evidence. Return fewer than three candidates if
    there is insufficient evidence.

    Article passages:
    {context_text}
    """

    return prompt

def run_text_rag(gene, model):
    print(f"\nRunning Text RAG for {gene}")

    articles = collect_articles(gene)
    print("Total valid articles:", len(articles))

    chunks = create_chunks(articles)
    print("Total chunks:", len(chunks))

    index = build_index(chunks, model)

    query = (
        f"Which chemicals negatively correlate with {gene}, "
        f"inhibit its protein activity, or reduce its expression?"
    )

    passages = retrieve_passages(
        query, model, index, chunks, top_k=10
    )

    prompt = build_prompt(gene, passages)
    answer = generate_answer(prompt)

    results = {
        "system": "Text RAG",
        "gene": gene,
        "query": query,
        "embedding_model": EMBEDDING_MODEL,
        "llm_model": LLM_MODEL,
        "context_size": CONTEXT_SIZE,
        "num_pages": 5,
        "chunk_size": 80,
        "overlap": 20,
        "top_k": 10,
        "total_articles": len(articles),
        "total_chunks": len(chunks),
        "retrieved_passages": passages,
        "prompt": prompt,
        "answer": answer
    }

    output_file = RESULTS_DIR / f"text_rag_{gene}.json"

    with open(output_file, "w") as file:
        json.dump(results, file, indent=4)

    print("\nGenerated Answer:")
    print(answer)
    print("\nResults saved to:", output_file)

    return results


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

def retrieve_passages(query, model, index, chunks, top_k=10):
    # Generate an embedding for the query
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    ).astype("float32")

    # Search the vector index
    scores, indices = index.search(
        query_embedding,
        min(top_k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        passage = chunks[idx].copy()
        passage["score"] = float(score)
        results.append(passage)

    return results


if __name__ == "__main__":
    model = SentenceTransformer(EMBEDDING_MODEL)

    for gene in GENES:
        run_text_rag(gene, model)