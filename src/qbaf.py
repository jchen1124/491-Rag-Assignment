import json
from truthhypo import DATA_DIR

CLAIM_INITIAL_STRENGTH = 0.5

def build_qbaf(candidate):
    arguments = {}
    supports = []
    attacks = []

    for i, evidence in enumerate(candidate["evidence"]):
        claim_id = f"C{i + 1}"

        # Create the claim argument
        arguments[claim_id] = {
            "type": "claim",
            "text": evidence["claim"],
            "initial_strength": CLAIM_INITIAL_STRENGTH
        }

        # Add text evidence arguments
        for j, item in enumerate(evidence["text_evidence"]):
            local_id = f"T{j + 1}"
            evidence_id = f"{claim_id}_{local_id}"

            arguments[evidence_id] = {
                "type": "text",
                "initial_strength": item["initial_strength"],
                "evidence": item
            }

            label = evidence["classifications"][local_id]

            if label == "support":
                supports.append({
                    "source": evidence_id,
                    "target": claim_id
                })
            elif label == "attack":
                attacks.append({
                    "source": evidence_id,
                    "target": claim_id
                })

        # Add graph evidence arguments
        for j, item in enumerate(evidence["graph_evidence"]):
            local_id = f"G{j + 1}"
            evidence_id = f"{claim_id}_{local_id}"

            arguments[evidence_id] = {
                "type": "graph",
                "initial_strength": item["initial_strength"],
                "evidence": item
            }

            label = evidence["classifications"][local_id]

            if label == "support":
                supports.append({
                    "source": evidence_id,
                    "target": claim_id
                })
            elif label == "attack":
                attacks.append({
                    "source": evidence_id,
                    "target": claim_id
                })

    return {
        "arguments": arguments,
        "supports": supports,
        "attacks": attacks
    }


def build_all_qbafs():
    with open(DATA_DIR / "verified_evidence.json", "r") as file:
        examples = json.load(file)

    for example in examples:
        for candidate in example["candidates"]:
            candidate["qbaf"] = build_qbaf(candidate)

    with open(DATA_DIR / "qbafs.json", "w") as file:
        json.dump(examples, file, indent=4)

    return examples

if __name__ == "__main__":
    results = build_all_qbafs()

    total_graphs = 0
    total_arguments = 0
    total_supports = 0
    total_attacks = 0

    for example in results:
        for candidate in example["candidates"]:
            qbaf = candidate["qbaf"]

            total_graphs += 1
            total_arguments += len(qbaf["arguments"])
            total_supports += len(qbaf["supports"])
            total_attacks += len(qbaf["attacks"])

    print("Total QBAF graphs:", total_graphs)
    print("Total arguments:", total_arguments)
    print("Total support links:", total_supports)
    print("Total attack links:", total_attacks)