import json
import re
import claims
from llm import generate_answer
from truthhypo import DATA_DIR

def build_claim_prompt(question, candidate):
    return f"""
Research question:
{question}

Rationale:
{candidate["rationale"]}

Extract all distinct scientific claims from the rationale.

Requirements:
- Each claim must contain one independently verifiable statement.
- Separate mechanisms, interactions, and effects into individual claims.
- Preserve the original meaning and uncertainty.
- Do not introduce new information.
- Do not correct incorrect claims.
- Avoid duplicate claims.
- Exclude generic statements about needing further research.

Return only a valid JSON array of strings.
Do not include markdown or additional explanation.
"""

def extract_claims(question, candidate):
    prompt = build_claim_prompt(question, candidate)
    response = generate_answer(prompt).strip()

    # Remove markdown code fences if present
    if response.startswith("```"):
        response = response.split("\n", 1)[1]
        response = response.rsplit("```", 1)[0].strip()

    claims = json.loads(response)

    if (
        not isinstance(claims, list)
        or not claims
        or not all(
            isinstance(claim, str) and claim.strip()
            for claim in claims
        )
    ):
        raise ValueError("Invalid claims format")

    relation_claim = create_relation_claim(
    question,
    candidate["relation"]
)

    return [relation_claim] + claims

def create_relation_claim(question, relation):
    pattern = (
        r"between (?:Chemical|Disease|Gene) (.+?) \([^()]+\)"
        r" and (?:Chemical|Disease|Gene) (.+?) \([^()]+\)\?"
    )

    match = re.search(pattern, question)

    if not match:
        raise ValueError("Unable to extract entity names")

    entity1, entity2 = match.groups()

    templates = {
        "positive_correlate": f"{entity1} positively correlates with {entity2}.",
        "negative_correlate": f"{entity1} negatively correlates with {entity2}.",
        "stimulate": f"{entity1} stimulates {entity2}.",
        "inhibit": f"{entity1} inhibits {entity2}.",
        "no_relation": f"No relationship exists between {entity1} and {entity2}."
    }

    return templates[relation]

def extract_all_claims():
    with open(DATA_DIR / "candidates.json", "r") as file:
        examples = json.load(file)

    output_file = DATA_DIR / "claims.json"

    # Load previously processed examples
    if output_file.exists():
        with open(output_file, "r") as file:
            results = json.load(file)
    else:
        results = []

    for i in range(len(results), len(examples)):
        example = examples[i]

        print(f"Extracting claims for example {i + 1}/{len(examples)}")

        for candidate in example["candidates"]:
            candidate["claims"] = extract_claims(
                example["question"],
                candidate
            )

        results.append(example)

        # Save after every completed example
        with open(output_file, "w") as file:
            json.dump(results, file, indent=4)

    return results

if __name__ == "__main__":
    results = extract_all_claims()

    total_candidates = sum(
        len(example["candidates"])
        for example in results
    )

    total_claims = sum(
        len(candidate["claims"])
        for example in results
        for candidate in example["candidates"]
    )

    print("\nTotal entity pairs:", len(results))
    print("Total candidates:", total_candidates)
    print("Total atomic claims:", total_claims)