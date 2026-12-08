import json

from llm import generate_answer
from truthhypo import DATA_DIR

def generate_score(prompt, min_score, max_score):
    retry_prompt = prompt

    for attempt in range(3):
        response = generate_answer(retry_prompt).strip()

        try:
            score = int(response)

            if min_score <= score <= max_score:
                return score

        except ValueError:
            pass

        retry_prompt = prompt + f"""
Return only one integer between
{min_score} and {max_score}.
Do not include any explanation.
"""

    raise ValueError(f"Invalid score: {response}")


def score_text_rag(question, candidate):
    passages = []
    seen = set()

    for evidence in candidate["evidence"]:
        for item in evidence["text_evidence"]:
            key = (item["pmid"], item["text"])

            if key not in seen:
                seen.add(key)

                passages.append({
                    "pmid": item["pmid"],
                    "text": item["text"]
                })

    prompt = f"""
Research question:
{question}

Candidate relation:
{candidate["relation"]}

Rationale:
{candidate["rationale"]}

Article evidence:
{json.dumps(passages, indent=2)}

Evaluate how strongly the article evidence supports
the candidate hypothesis, including its relation
and rationale.

Scoring:
0 = explicitly contradicted
50 = insufficient or inconclusive evidence
100 = strongly supported

Use only the provided article evidence.
Missing evidence does not prove no relationship.
Correlation does not establish causation.

Return only an integer between 0 and 100.
"""

    return generate_score(prompt, 0, 100) / 100



def check_claim_support(evidence):
    text_evidence = [
        {
            "pmid": item["pmid"],
            "text": item["text"]
        }
        for item in evidence["text_evidence"]
    ]

    graph_evidence = [
        {
            "source": item["source"],
            "target": item["target"],
            "relation": item["type"]
        }
        for item in evidence["graph_evidence"]
    ]

    prompt = f"""
Claim:
{evidence["claim"]}

Article evidence:
{json.dumps(text_evidence, indent=2)}

Knowledge graph evidence:
{json.dumps(graph_evidence, indent=2)}

Determine whether the combined evidence fully
supports the claim.

Return:
1 if the claim is fully supported.
0 if the claim is contradicted, unsupported,
ambiguous, or only partially supported.

Use only the provided evidence.
Correlation does not establish causation.
Missing evidence does not prove no relationship.

Return only 0 or 1.
"""

    return generate_score(prompt, 0, 1)

def score_knowhd(candidate, claim_cache):
    claim_results = []

    for evidence in candidate["evidence"]:
        claim = evidence["claim"]

        if claim not in claim_cache:
            claim_cache[claim] = check_claim_support(
                evidence
            )

        claim_results.append({
            "claim": claim,
            "supported": claim_cache[claim]
        })

    score = sum(
        result["supported"]
        for result in claim_results
    ) / len(claim_results)

    return {
        "score": score,
        "claims": claim_results
    }

def compare_systems():
    with open(DATA_DIR / "quem_results.json", "r") as file:
        examples = json.load(file)

    output_file = DATA_DIR / "comparison.json"

    if output_file.exists():
        with open(output_file, "r") as file:
            results = json.load(file)
    else:
        results = []

    claim_cache = {}

    for example in results:
        for candidate in example["candidates"]:
            for claim in candidate["knowhd"]["claims"]:
                claim_cache[claim["claim"]] = claim["supported"]

    for i in range(len(results), len(examples)):
        example = examples[i]

        print(f"Comparing systems for example {i + 1}/{len(examples)}")

        for candidate in example["candidates"]:
            print(f"  Candidate: {candidate['relation']}")

            candidate["text_rag_score"] = score_text_rag(
                example["question"],
                candidate
            )

            candidate["knowhd"] = score_knowhd(
                candidate,
                claim_cache
            )

        best_text = max(
            example["candidates"],
            key=lambda c: c["text_rag_score"]
        )

        best_knowhd = max(
            example["candidates"],
            key=lambda c: c["knowhd"]["score"]
        )

        example["selections"] = {
            "text_rag": best_text["relation"],
            "knowhd": best_knowhd["relation"],
            "qbaf_quem": example["quem_selection"]["1.0"]["relation"]
        }

        results.append(example)

        temp_file = output_file.with_suffix(".tmp")

        with open(temp_file, "w") as file:
            json.dump(results, file, indent=4)

        temp_file.replace(output_file)

    return results

if __name__ == "__main__":
    results = compare_systems()

    agreements = 0

    for example in results:
        selections = example["selections"]

        if len(set(selections.values())) == 1:
            agreements += 1

        print(
            f"Example {example['example_id']}:",
            selections
        )

    print("\nTotal entity pairs:", len(results))
    print("All three systems agreed:", agreements)
    print("Agreement percentage:", agreements / len(results) * 100)