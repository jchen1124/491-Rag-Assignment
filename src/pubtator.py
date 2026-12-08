import requests
import json
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import time

BASE_URL = "https://www.ncbi.nlm.nih.gov/research/pubtator3-api"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def get_cached_response(url, params):
    # Generate a unique filename based on the request
    request_key = json.dumps([url, params], sort_keys=True)
    cache_key = hashlib.sha256(request_key.encode()).hexdigest()
    cache_file = DATA_DIR / f"{cache_key}.json"

    # Return saved data if it already exists
    if cache_file.exists():
        with open(cache_file, "r") as file:
            cached = json.load(file)
            return cached["response"]

    # Otherwise, make an API request
    # response = requests.get(url, params=params, timeout=60)
    # response.raise_for_status()
    max_retries = 5

    for attempt in range(max_retries):
        time.sleep(1)

        response = requests.get(url, params=params, timeout=60)

        if response.status_code == 429:
            if attempt == max_retries - 1:
                response.raise_for_status()

            wait_time = 30 * (2 ** attempt)

            print(f"Rate limit reached. Retrying in {wait_time} seconds...")

            time.sleep(wait_time)
            continue

        response.raise_for_status()
        break

    response.raise_for_status()
    data = response.json()

    # Save the response and retrieval information
    cached = {
        "url": response.url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "response": data
    }

    with open(cache_file, "w") as file:
        json.dump(cached, file, indent=4)

    return data

def search_articles(query, page=1):
    url = f"{BASE_URL}/search/"

    params = {
        "text": query,
        "page": page
    }

    return get_cached_response(url, params)

def extract_pmids(search_results):
    pmids = []

    for article in search_results["results"]:
        pmids.append(str(article["pmid"]))

    return pmids

def fetch_abstracts(pmids):
    url = f"{BASE_URL}/publications/export/biocjson"

    params = {
        "pmids": ",".join(pmids)
    }

    return get_cached_response(url, params)

def extract_articles(data):
    articles = []

    for document in data["PubTator3"]:
        pmid = str(document["id"])
        title = ""
        abstract = []

        for passage in document["passages"]:
            passage_type = passage["infons"]["type"]
            text = passage.get("text", "")

            if passage_type.lower() == "title":
                title = text

            elif passage_type.lower() == "abstract":
                abstract.append(text)

        abstract_text = " ".join(abstract).strip()

        if abstract_text:
            articles.append({
                "pmid": pmid,
                "title": title,
                "abstract": abstract_text
            })

    return articles

# function for kg-rag
def search_entities(query):
    url = f"{BASE_URL}/entity/autocomplete/"

    params = {
        "query": query
    }

    return get_cached_response(url, params)

def resolve_gene(gene):
    entities = search_entities(gene)

    for entity in entities:
        if (
            entity["biotype"] == "gene"
            and entity["name"].lower() == gene.lower()
        ):
            return entity["_id"]

    raise ValueError(f"Could not resolve gene: {gene}")

def get_relations(entity_id):
    url = f"{BASE_URL}/relations"

    params = {
        "e1": entity_id,
        "type": "negative_correlate",
        "e2": "Chemical"
    }

    return get_cached_response(url, params)

def search_relation_articles(relation, page=1):
    relation_type = relation["type"]
    source = relation["source"]
    target = relation["target"]

    query = f"relations:{relation_type}|{source}|{target}"

    return search_articles(query, page)

# resolve_entity("JAK1", "Gene") returns the entity ID for the gene JAK1
def resolve_entity(name, entity_type):
    results = search_entities(name)

    for entity in results:
        if (
            entity["biotype"].lower() == entity_type.lower()
            and entity["name"].lower() == name.lower()
        ):
            return entity["_id"]

    return None

def get_pair_relations(entity1, entity2, relation_type):
    url = f"{BASE_URL}/relations"

    params = {
        "e1": entity1,
        "e2": entity2,
        "type": relation_type
    }

    return get_cached_response(url, params)

if __name__ == "__main__":
    results = search_articles("JAK1")
    pmids = extract_pmids(results)

    data = fetch_abstracts(pmids[:10])
    articles = extract_articles(data)

    print("Number of PMIDs retrieved:", len(pmids[:10]))
    print("Number of valid articles:", len(articles))

    print(json.dumps(articles, indent=4))