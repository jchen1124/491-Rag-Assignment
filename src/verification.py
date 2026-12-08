import json

from llm import generate_answer
from truthhypo import DATA_DIR


def build_verification_prompt(claim, items):
    return f"""
    Evaluate the scientific evidence for the following claim.

    Claim:
    {claim}

    Evidence:
    {json.dumps(items, indent=2)}

    Classify each evidence item independently as:

    - support: Evidence directly supports the claim.
    - attack: Evidence explicitly contradicts the claim.
    - neutral: Evidence is irrelevant, insufficient,
    ambiguous, or does not establish the claim.

    Requirements:
    - Use only the provided evidence.
    - Missing evidence is not an attack.
    - Correlation does not establish causation.
    - An indirect relationship does not necessarily
    establish a direct relationship.
    - A publication count alone does not establish truth.
    - Do not assume that no retrieved relationship means
    no relationship exists.

    Return a valid JSON object mapping every evidence ID
    to its classification.

    Example:
    {{
        "T1": "support",
        "T2": "neutral",
        "G1": "attack"
    }}

    Do not include markdown or additional explanation.
"""

def classify_single_evidence(claim, item):
    prompt = f"""
Claim:
{claim}

Evidence:
{json.dumps(item, indent=2)}

Determine how the evidence relates to the claim.

Choose one:
1 - The evidence directly supports the claim.
2 - The evidence explicitly contradicts the claim.
3 - The evidence is irrelevant, ambiguous, or insufficient.

Use only the provided evidence.
Correlation does not establish causation.
Missing evidence is not a contradiction.
The evidence must support the entire claim, not just
mention the same entities.

Return only the number 1, 2, or 3.
"""

    labels = {
        "1": "support",
        "2": "attack",
        "3": "neutral"
    }

    response = generate_answer(prompt).strip()

    if response not in labels:
        raise ValueError(
            f"Invalid single classification: {response}"
        )

    return labels[response]

def classify_evidence(evidence):
    claim = evidence["claim"]

    items = {}

    for i, item in enumerate(evidence["text_evidence"]):
        items[f"T{i + 1}"] = {
            "type": "text",
            "pmid": item["pmid"],
            "text": item["text"]
        }

    for i, item in enumerate(evidence["graph_evidence"]):
        items[f"G{i + 1}"] = {
            "type": "graph",
            "source": item["source"],
            "target": item["target"],
            "relation": item["type"]
        }

    if not items:
        return {}

    prompt = build_verification_prompt(claim, items)

    max_retries = 3
    retry_prompt = prompt

    for attempt in range(max_retries):
        response = generate_answer(retry_prompt).strip()

        if response.startswith("```"):
            response = response.split("\n", 1)[-1]
            response = response.rsplit("```", 1)[0].strip()

        try:
            classifications = json.loads(response)

            if (
                isinstance(classifications, dict)
                and set(classifications) == set(items)
                and all(
                    label in ["support", "attack", "neutral"]
                    for label in classifications.values()
                )
            ):
                return classifications

        except json.JSONDecodeError:
            pass

        print(f"Invalid response (attempt {attempt + 1}/{max_retries})")
        print("Expected IDs:", list(items.keys()))
        print("Received:", response)

        retry_prompt = prompt + f"""

    Your previous response had an invalid format.

    Return exactly these evidence IDs:
    {json.dumps(list(items.keys()))}

    Each value must be exactly one of:
    support, attack, neutral.

    Return only a valid JSON object.
    """

    print("Falling back to individual evidence classification")

    try:
        classifications = json.loads(response)
    except json.JSONDecodeError:
        classifications = {}

    if not isinstance(classifications, dict):
        classifications = {}

    results = {}

    for evidence_id, item in items.items():
        label = classifications.get(evidence_id)

        if label in ["support", "attack", "neutral"]:
            results[evidence_id] = label
        else:
            results[evidence_id] = classify_single_evidence(
                claim,
                item
            )

    return results

def classify_all_evidence():
    with open(DATA_DIR / "evidence.json", "r") as file:
        examples = json.load(file)

    output_file = DATA_DIR / "verified_evidence.json"

    if output_file.exists():
        with open(output_file, "r") as file:
            results = json.load(file)
    else:
        results = []

    # Reuse classifications for identical evidence
    verification_cache = {}

    for example in results:
        for candidate in example["candidates"]:
            for evidence in candidate["evidence"]:
                verification_cache[evidence["claim"]] = (
                    evidence["classifications"]
                )

    for i in range(len(results), len(examples)):
        example = examples[i]

        print(f"Verifying example {i + 1}/{len(examples)}")

        for candidate in example["candidates"]:
            for evidence in candidate["evidence"]:
                claim = evidence["claim"]

                print(f"  Claim: {claim}")

                if claim not in verification_cache:
                    verification_cache[claim] = classify_evidence(
                        evidence
                    )

                evidence["classifications"] = (
                    verification_cache[claim]
                )

        results.append(example)

        # Save after every completed example
        temp_file = output_file.with_suffix(".tmp")

        with open(temp_file, "w") as file:
            json.dump(results, file, indent=4)

        temp_file.replace(output_file)

    return results

if __name__ == "__main__":
    results = classify_all_evidence()

    counts = {
        "support": 0,
        "attack": 0,
        "neutral": 0
    }

    for example in results:
        for candidate in example["candidates"]:
            for evidence in candidate["evidence"]:
                for label in evidence["classifications"].values():
                    counts[label] += 1

    print("\nTotal entity pairs:", len(results))
    print("Total classified evidence:", sum(counts.values()))
    print(json.dumps(counts, indent=4))