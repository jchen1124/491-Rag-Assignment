import json
import re
from datetime import datetime, timezone

from truthhypo import DATA_DIR
from pubtator import (
    search_articles,
    extract_pmids,
    fetch_abstracts,
    extract_articles
)

ARTICLES_PER_QUERY = 5

def extract_entity_names(question):
    pattern = (
        r"between (?:Chemical|Disease|Gene) (.+?) \([^()]+\)"
        r" and (?:Chemical|Disease|Gene) (.+?) \([^()]+\)\?"
    )

    match = re.search(pattern, question)

    if not match:
        raise ValueError("Unable to extract entity names")

    return match.groups()

def collect_pmids(examples):
    all_pmids = set()
    search_log = []

    for example in examples:
        entity1, entity2 = extract_entity_names(
            example["question"]
        )

        queries = [
            f"{entity1} AND {entity2}",
            entity1,
            entity2
        ]

        print(
            f"Searching articles for example "
            f"{example['example_id']}"
        )

        for query in queries:
            response = search_articles(query)
            pmids = extract_pmids(response)

            selected = pmids[:ARTICLES_PER_QUERY]
            all_pmids.update(selected)

            search_log.append({
                "query": query,
                "pmids": selected
            })

    return sorted(all_pmids), search_log

def build_corpus():
    output_file = DATA_DIR / "corpus.json"

    if output_file.exists():
        print("Frozen corpus already exists.")

        with open(output_file, "r") as file:
            return json.load(file)

    with open(DATA_DIR / "candidates.json", "r") as file:
        examples = json.load(file)

    pmids, search_log = collect_pmids(examples)

    print("Unique PMIDs:", len(pmids))

    articles = []

    for i in range(0, len(pmids), 10):
        batch = pmids[i:i + 10]

        response = fetch_abstracts(batch)
        articles.extend(extract_articles(response))

        print(
            f"Processed {min(i + 10, len(pmids))}"
            f"/{len(pmids)} PMIDs"
        )

    corpus = {
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "articles_per_query": ARTICLES_PER_QUERY,
        "search_log": search_log,
        "articles": articles
    }

    with open(output_file, "w") as file:
        json.dump(corpus, file, indent=4)

    return corpus

if __name__ == "__main__":
    corpus = build_corpus()

    print("\nTotal articles:", len(corpus["articles"]))
    print("Retrieval date:", corpus["retrieved_at"])