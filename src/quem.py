import json
from collections import deque
from truthhypo import DATA_DIR

GRAPH_WEIGHTS = [1.0, 0.75]

def h(x):
    x = max(x, 0)
    return x ** 2 / (1 + x ** 2)


def calculate_final_strength(initial_strength, energy):
    if energy > 0:
        return (
            initial_strength
            + (1 - initial_strength) * h(energy)
        )

    return initial_strength - initial_strength * h(-energy)

def score_qbaf(qbaf, graph_weight=1.0):
    arguments = qbaf["arguments"]

    incoming = {
        arg_id: [] for arg_id in arguments
    }

    outgoing = {
        arg_id: [] for arg_id in arguments
    }

    indegree = {
        arg_id: 0 for arg_id in arguments
    }

    for edge_type in ["supports", "attacks"]:
        sign = 1 if edge_type == "supports" else -1

        for edge in qbaf[edge_type]:
            source = edge["source"]
            target = edge["target"]

            incoming[target].append((source, sign))
            outgoing[source].append(target)

            indegree[target] += 1

    queue = deque(
        arg_id for arg_id in arguments
        if indegree[arg_id] == 0
    )

    final_strengths = {}

    while queue:
        arg_id = queue.popleft()
        argument = arguments[arg_id]

        initial_strength = argument["initial_strength"]

        # Scale only PubTator graph evidence
        if argument["type"] == "graph":
            initial_strength *= graph_weight

        energy = sum(
            sign * final_strengths[source]
            for source, sign in incoming[arg_id]
        )

        final_strengths[arg_id] = calculate_final_strength(
            initial_strength,
            energy
        )

        for target in outgoing[arg_id]:
            indegree[target] -= 1

            if indegree[target] == 0:
                queue.append(target)

    if len(final_strengths) != len(arguments):
        raise ValueError("QBAF contains a cycle")

    return final_strengths

def score_candidate(candidate, graph_weight=1.0):
    qbaf = candidate["qbaf"]

    final_strengths = score_qbaf(
        qbaf,
        graph_weight
    )

    claim_strengths = [
        final_strengths[arg_id]
        for arg_id, argument in qbaf["arguments"].items()
        if argument["type"] == "claim"
    ]

    score = sum(claim_strengths) / len(claim_strengths)

    return {
        "score": score,
        "final_strengths": final_strengths
    }

def score_all_candidates():
    with open(DATA_DIR / "qbafs.json", "r") as file:
        examples = json.load(file)

    changes = 0

    for example in examples:
        selections = {}

        for candidate in example["candidates"]:
            candidate["quem"] = {}

            for weight in GRAPH_WEIGHTS:
                candidate["quem"][str(weight)] = (
                    score_candidate(candidate, weight)
                )

        for weight in GRAPH_WEIGHTS:
            key = str(weight)

            best = max(
                example["candidates"],
                key=lambda candidate: candidate["quem"][key]["score"]
            )

            selections[key] = {
                "relation": best["relation"],
                "score": best["quem"][key]["score"]
            }

        example["quem_selection"] = selections

        if selections["1.0"]["relation"] != selections["0.75"]["relation"]:
            changes += 1

    with open(DATA_DIR / "quem_results.json", "w") as file:
        json.dump(examples, file, indent=4)

    return examples, changes

if __name__ == "__main__":
    # Verify basic scoring behavior
    assert calculate_final_strength(0.5, 0) == 0.5
    assert calculate_final_strength(0.5, 1) == 0.75
    assert calculate_final_strength(0.5, -1) == 0.25

    results, changes = score_all_candidates()

    print("Total entity pairs:", len(results))

    print(
        "Total candidates:",
        sum(len(example["candidates"]) for example in results)
    )

    print("Selections changed:", changes)
    print("Change percentage:", changes / len(results) * 100)

    print("\nExample selection:")
    print(json.dumps(results[0]["quem_selection"], indent=4))