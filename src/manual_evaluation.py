import json
import random

from truthhypo import DATA_DIR

RANDOM_SEED = 42
SAMPLE_SIZE = 30

def sample_claims():
    with open(DATA_DIR / "comparison.json", "r") as file:
        examples = json.load(file)

    claims = []
    seen = set()

    for example in examples:
        for candidate in example["candidates"]:
            for i, evidence in enumerate(candidate["evidence"]):

                claim = evidence["claim"]

                if claim in seen:
                    continue

                seen.add(claim)

                claims.append({
                    "example_id": example["example_id"],
                    "relation": candidate["relation"],
                    "claim_id": f"C{i + 1}",
                    "claim": claim,
                    "text_evidence": evidence["text_evidence"],
                    "graph_evidence": evidence["graph_evidence"],
                    "manual_supported": None,
                    "manual_reason": ""
                })

    rng = random.Random(RANDOM_SEED)

    return rng.sample(claims, SAMPLE_SIZE)

if __name__ == "__main__":
    output_file = DATA_DIR / "manual_claims.json"

    if output_file.exists():
        print("Manual claim sample already exists.")
    else:
        claims = sample_claims()

        with open(output_file, "w") as file:
            json.dump(claims, file, indent=4)

        print("Selected claims:", len(claims))

        