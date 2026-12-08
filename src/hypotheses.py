import json
from llm import generate_answer
from truthhypo import load_dataset, sample_dataset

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

if __name__ == "__main__":
    dataset = load_dataset()
    samples = sample_dataset(dataset)

    # Test using an example outside the evaluation set
    example = next(
        row for row in dataset if row not in samples
    )

    candidates = generate_candidates(example)

    print("Question:", example["question"])
    print(json.dumps(candidates, indent=4))