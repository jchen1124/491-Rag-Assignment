import json
from llm import generate_answer
# from truthhypo import load_dataset, sample_dataset
from truthhypo import DATA_DIR

RELATION_LABELS = {
    "Chemical & Gene": [
        "positive_correlate",
        "negative_correlate",
        "no_relation"
    ],
    "Disease & Gene": [
        "stimulate",
        "inhibit",
        "no_relation"
    ],
    "Gene & Gene": [
        "positive_correlate",
        "negative_correlate",
        "no_relation"
    ]
}

def build_hypothesis_prompt(question, relation):
    return f"""
    Biomedical research question:
    {question}

    Candidate relation: {relation}

    Generate a possible scientific rationale for this
    candidate relation.

    Provide 2-3 short sentences explaining why this
    relationship might exist or why no relationship
    might be established.

    Do not invent citations or experimental results.
    Clearly indicate uncertainty when necessary.
    Treat this as a hypothesis, not an established fact.

    Return only the rationale.
    """

def generate_candidates(example):
    question = example["question"]
    labels = RELATION_LABELS[example["rel_type"]]

    candidates = []

    for label in labels:
        prompt = build_hypothesis_prompt(question, label)
        rationale = generate_answer(prompt)

        candidates.append({
            "relation": label,
            "rationale": rationale.strip()
        })

    return candidates

def generate_all_candidates():
    with open(DATA_DIR / "samples.json", "r") as file: #where the 30 samples are stored
        samples = json.load(file)

    output_file = DATA_DIR / "candidates.json"

    # Load previously generated candidates if they exist
    if output_file.exists():
        with open(output_file, "r") as file:
            results = json.load(file)
    else:
        results = []

    # Continue from where we left off
    for i in range(len(results), len(samples)):
        example = samples[i]

        print(f"Generating candidates for example {i + 1}/{len(samples)}")

        candidates = generate_candidates(example)

        results.append({
            "example_id": i + 1,
            "x_id": example["x_id"],
            "y_id": example["y_id"],
            "rel_type": example["rel_type"],
            "question": example["question"],
            "candidates": candidates
        })

        # Save after every completed example
        with open(output_file, "w") as file:
            json.dump(results, file, indent=4)

    return results

if __name__ == "__main__":
    results = generate_all_candidates()

    total_candidates = sum(
        len(result["candidates"]) for result in results
    )

    print("\nTotal entity pairs:", len(results))
    print("Total candidate hypotheses:", total_candidates)