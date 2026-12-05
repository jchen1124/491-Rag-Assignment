import requests
import json

BASE_URL = "https://www.ncbi.nlm.nih.gov/research/pubtator3-api"


def search_articles(query, page=1):
    url = f"{BASE_URL}/search/"

    params = {
        "text": query,
        "page": page
    }

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    return response.json()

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

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    return response.json()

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

if __name__ == "__main__":
    results = search_articles("JAK1")
    pmids = extract_pmids(results)

    data = fetch_abstracts(pmids[:10])
    articles = extract_articles(data)

    print("Number of PMIDs retrieved:", len(pmids[:10]))
    print("Number of valid articles:", len(articles))

    print(json.dumps(articles, indent=4))