import json
import math
from itertools import combinations
from llm import generate_answer

from pubtator import resolve_entity, get_pair_relations

RELATION_TYPES = [
    "positive_correlate",
    "negative_correlate",
    "stimulate",
    "inhibit",
    "associate",
    "interact"
]

def extract_entities(claim):
    prompt = f"""
    Extract the biomedical entities explicitly mentioned
    in the following claim.

    Claim:
    {claim}

    Requirements:
    - Only extract chemicals, diseases, and genes/proteins.
    - Use the entity names as written in the claim.
    - Do not introduce additional entities.
    - Avoid duplicate entities.
    - Use Chemical, Disease, or Gene as the entity type.

    Return only a JSON array in this format:
    [
        {{"name": "entity name", "type": "Gene"}}
    ]

    Return [] if no entities are found.
    Do not include markdown or additional explanation.
    """

    response = generate_answer(prompt).strip()

    if response.startswith("```"):
        response = response.split("\n", 1)[1]
        response = response.rsplit("```", 1)[0].strip()

    entities = json.loads(response)

    if not isinstance(entities, list):
        raise ValueError("Invalid entity extraction format")

    return [
        entity for entity in entities
        if isinstance(entity, dict)
        and isinstance(entity.get("name"), str)
        and entity["name"].strip()
        and entity["name"].lower() in claim.lower()
        and entity.get("type") in ["Chemical", "Disease", "Gene"]
    ]

def resolve_claim_entities(claim):
    entities = extract_entities(claim)

    resolved = []

    for entity in entities:
        entity_id = resolve_entity(
            entity["name"],
            entity["type"]
        )

        if entity_id and entity_id not in resolved:
            resolved.append(entity_id)

    return resolved

def retrieve_graph_evidence(claim):
    entities = resolve_claim_entities(claim)

    if len(entities) < 2:
        return []

    relations = {}

    for entity1, entity2 in combinations(entities, 2):
        for relation_type in RELATION_TYPES:
            records = get_pair_relations(
                entity1,
                entity2,
                relation_type
            )

            for record in records:
                if {record["source"], record["target"]} != {
                    entity1, entity2
                }:
                    continue

                key = (
                    record["source"],
                    record["target"],
                    record["type"]
                )

                relations[key] = record

    return calculate_graph_strengths(
        list(relations.values())
    )

def calculate_graph_strengths(relations):
    if not relations:
        return []

    max_count = max(
        relation["publications"]
        for relation in relations
    )

    if max_count <= 0:
        return []

    for relation in relations:
        count = relation["publications"]

        relation["initial_strength"] = (
            math.log1p(count) /
            math.log1p(max_count)
        )

    return relations

if __name__ == "__main__":
    claim = "Ruxolitinib inhibits JAK1."

    evidence = retrieve_graph_evidence(claim)

    print("Claim:", claim)
    print(json.dumps(evidence, indent=4))