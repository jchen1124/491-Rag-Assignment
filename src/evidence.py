import json

from truthhypo import DATA_DIR
from bm25_retrieval import (
    build_bm25_index,
    retrieve_text_evidence
)
from graph_retrieval import retrieve_graph_evidence

def retrieve_evidence(claim, bm25, chunks):
    text_evidence = retrieve_text_evidence(
        claim,
        bm25,
        chunks
    )

    graph_evidence = retrieve_graph_evidence(claim)

    return {
        "claim": claim,
        "text_evidence": text_evidence,
        "graph_evidence": graph_evidence
    }


def retrieve_all_evidence():
    with open(DATA_DIR / "claims.json", "r") as file:
        examples = json.load(file)

    output_file = DATA_DIR / "evidence.json"

    if output_file.exists():
        with open(output_file, "r") as file:
            results = json.load(file)
    else:
        results = []

    bm25, chunks = build_bm25_index()

    # Reuse evidence for identical claims
    evidence_cache = {}

    for example in results:
        for candidate in example["candidates"]:
            for evidence in candidate["evidence"]:
                evidence_cache[evidence["claim"]] = evidence

    for i in range(len(results), len(examples)):
        example = examples[i]

        print(
            f"Retrieving evidence for example "
            f"{i + 1}/{len(examples)}"
        )

        for candidate in example["candidates"]:
            candidate["evidence"] = []

            for claim in candidate["claims"]:
                print(f"  Claim: {claim}")

                if claim not in evidence_cache:
                    evidence_cache[claim] = retrieve_evidence(
                        claim,
                        bm25,
                        chunks
                    )

                candidate["evidence"].append(
                    evidence_cache[claim]
                )

        results.append(example)

        # Save after every completed example
        temp_file = output_file.with_suffix(".tmp")

        with open(temp_file, "w") as file:
            json.dump(results, file, indent=4)

        temp_file.replace(output_file)

    return results


if __name__ == "__main__":
    results = retrieve_all_evidence()

    total_claims = 0
    total_text_evidence = 0
    total_graph_evidence = 0

    for example in results:
        for candidate in example["candidates"]:
            for evidence in candidate["evidence"]:
                total_claims += 1

                total_text_evidence += len(
                    evidence["text_evidence"]
                )

                total_graph_evidence += len(
                    evidence["graph_evidence"]
                )

    print("\nTotal entity pairs:", len(results))
    print("Total claims:", total_claims)
    print("Total text evidence:", total_text_evidence)
    print("Total graph evidence:", total_graph_evidence)