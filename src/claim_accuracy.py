import json

from truthhypo import DATA_DIR
from comparison import check_claim_support

SYSTEMS = [
    "text_rag",
    "knowhd",
    "qbaf_quem"
]

SUPPORT_THRESHOLD = 0.5

def evaluate_claim_support():
    manual_file = DATA_DIR / "manual_claims_reviewed.json"

    if not manual_file.exists():
        manual_file = DATA_DIR / "manual_claims.json"

    with open(manual_file, "r") as file:
        manual_claims = json.load(file)

    with open(DATA_DIR / "comparison.json", "r") as file:
        examples = json.load(file)

    assert len(manual_claims) == 30

    correct = {system: 0 for system in SYSTEMS}
    details = []

    for i, item in enumerate(manual_claims):
        print(f"Evaluating claim {i + 1}/{len(manual_claims)}")

        actual = item["manual_supported"]

        if actual not in [0, 1]:
            raise ValueError("Missing manual support label")

        example = examples[item["example_id"] - 1]

        assert example["example_id"] == item["example_id"]

        candidate = next(
            candidate
            for candidate in example["candidates"]
            if candidate["relation"] == item["relation"]
        )

        claim_id = item["claim_id"]
        claim_index = int(claim_id[1:]) - 1

        evidence = candidate["evidence"][claim_index]

        assert evidence["claim"] == item["claim"]

        # Text RAG: claim checking using text evidence only
        text_prediction = check_claim_support({
            "claim": evidence["claim"],
            "text_evidence": evidence["text_evidence"],
            "graph_evidence": []
        })

        # KnowHD: previously saved claim prediction
        knowhd_prediction = candidate["knowhd"]["claims"][
            claim_index
        ]["supported"]

        # QBAF-QuEM: final claim strength
        final_strength = candidate["quem"]["1.0"][
            "final_strengths"
        ][claim_id]

        quem_prediction = int(
            final_strength > SUPPORT_THRESHOLD
        )

        predictions = {
            "text_rag": text_prediction,
            "knowhd": knowhd_prediction,
            "qbaf_quem": quem_prediction
        }

        for system in SYSTEMS:
            if predictions[system] == actual:
                correct[system] += 1

        details.append({
            "example_id": item["example_id"],
            "relation": item["relation"],
            "claim_id": claim_id,
            "claim": item["claim"],
            "manual_supported": actual,
            "predictions": predictions,
            "quem_strength": final_strength
        })

    results = {
        system: {
            "correct": correct[system],
            "total": len(manual_claims),
            "accuracy": correct[system] / len(manual_claims)
        }
        for system in SYSTEMS
    }

    with open(DATA_DIR / "claim_accuracy.json", "w") as file:
        json.dump({
            "metrics": results,
            "details": details
        }, file, indent=4)

    return results

if __name__ == "__main__":
    results = evaluate_claim_support()

    for system, metrics in results.items():
        print(f"\nSystem: {system}")
        print(f"Correct: {metrics['correct']}/{metrics['total']}")
        print(f"Claim-support accuracy: {metrics['accuracy']:.4f}")