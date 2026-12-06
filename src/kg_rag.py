import json
from pubtator import (
    resolve_gene,
    get_relations,
    search_relation_articles,
    extract_pmids,
    fetch_abstracts,
    extract_articles
)
from pathlib import Path
from llm import generate_answer, LLM_MODEL, CONTEXT_SIZE
from text_rag import (
    create_chunks,
    build_index,
    retrieve_passages,
    EMBEDDING_MODEL
)
from sentence_transformers import SentenceTransformer

GENES = ["JAK1", "TP53", "BRCA1", "EGFR", "IL6", "TNF"]
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def get_top_chemicals(relations, top_k=3):
    sorted_relations = sorted(
        relations,
        key=lambda relation: relation["publications"],
        reverse=True
    )

    return sorted_relations[:top_k]

def retrieve_evidence(relation, max_articles=3):
    results = search_relation_articles(relation)
    pmids = extract_pmids(results)

    if not pmids:
        return []

    data = fetch_abstracts(pmids)
    articles = extract_articles(data)

    return articles[:max_articles]

def build_kg_prompt(gene, candidates):
    context = []

    for candidate in candidates:
        relation = candidate["relation"]
        chemical = candidate["chemical"]

        context.append(
            f"Chemical: {chemical}\n"
            f"Relation: {relation['type']}\n"
            f"Publication count: {relation['publications']}"
        )

        for passage in candidate["passages"]:
            context.append(
                f"PMID: {passage['pmid']}\n"
                f"Text: {passage['text']}"
            )

    context_text = "\n\n".join(context)

    prompt = f"""
    The following chemicals have been identified by PubTator
    as having a negative_correlate relationship with {gene}.

    For each chemical, provide:
    1. Chemical name
    2. Publication count
    3. Supporting PMID
    4. A short exact evidence excerpt
    5. An explanation of what the evidence supports

    Use only the provided evidence.
    Distinguish between reduced gene expression, reduced
    protein levels, and inhibition of protein activity.

    Do not assume that the PubTator relation proves causation.
    If the evidence is insufficient, state that clearly.
    Do not invent citations or evidence.

    Retrieved evidence:
    {context_text}
    """

    return prompt

def run_kg_rag(gene, model):
    print(f"\nRunning KG-RAG for {gene}")

    entity_id = resolve_gene(gene)
    relations = get_relations(entity_id)
    top_chemicals = get_top_chemicals(relations)

    candidates = []

    for relation in top_chemicals:
        chemical_id = relation["source"]

        if chemical_id == entity_id:
            chemical_id = relation["target"]

        chemical = chemical_id.replace(
            "@CHEMICAL_", "", 1
        )

        print("Chemical:", chemical)
        print("Publications:", relation["publications"])

        articles = retrieve_evidence(relation)
        passages = []

        if articles:
            chunks = create_chunks(articles)
            index = build_index(chunks, model)

            query = (
                f"What evidence describes the negative "
                f"relationship between {chemical} and {gene}?"
            )

            passages = retrieve_passages(
                query, model, index, chunks, top_k=3
            )

        candidates.append({
            "chemical": chemical,
            "relation": relation,
            "articles": articles,
            "passages": passages
        })

    prompt = build_kg_prompt(gene, candidates)
    answer = generate_answer(prompt)

    results = {
        "system": "KG-RAG",
        "gene": gene,
        "entity_id": entity_id,
        "relation_type": "negative_correlate",
        "embedding_model": EMBEDDING_MODEL,
        "llm_model": LLM_MODEL,
        "context_size": CONTEXT_SIZE,
        "top_chemicals": 3,
        "max_articles_per_chemical": 3,
        "passages_per_chemical": 3,
        "chunk_size": 80,
        "overlap": 20,
        "candidates": candidates,
        "prompt": prompt,
        "answer": answer
    }

    output_file = RESULTS_DIR / f"kg_rag_{gene}.json"

    with open(output_file, "w") as file:
        json.dump(results, file, indent=4)

    print("\nGenerated Answer:")
    print(answer)
    print("\nResults saved to:", output_file)

    return results

if __name__ == "__main__":
    model = SentenceTransformer(EMBEDDING_MODEL)

    for gene in GENES:
        run_kg_rag(gene, model)