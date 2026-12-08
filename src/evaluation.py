import json
from truthhypo import DATA_DIR

SYSTEMS = [
    "text_rag",
    "knowhd",
    "qbaf_quem"
]

def calculate_link_metrics(actual, predicted):
    tp = fp = fn = tn = 0

    for true_label, pred_label in zip(actual, predicted):
        true_link = true_label != "no_relation"
        pred_link = pred_label != "no_relation"

        if true_link and pred_link:
            tp += 1
        elif not true_link and pred_link:
            fp += 1
        elif true_link and not pred_link:
            fn += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "precision": precision,
        "recall": recall,
        "f1": f1
    }

def calculate_label_accuracy(actual, predicted):
    correct = sum(
        true_label == pred_label
        for true_label, pred_label in zip(actual, predicted)
    )

    return correct / len(actual)

def evaluate_systems():
    with open(DATA_DIR / "samples.json", "r") as file:
        samples = json.load(file)

    with open(DATA_DIR / "comparison.json", "r") as file:
        examples = json.load(file)

    assert len(samples) == len(examples) == 30

    # Ensure predictions match the original samples
    for i, example in enumerate(examples):
        assert example["example_id"] == i + 1
        assert example["question"] == samples[i]["question"]

    actual = [
        sample["relation"]
        for sample in samples
    ]

    results = {}

    for system in SYSTEMS:
        predicted = [
            example["selections"][system]
            for example in examples
        ]

        results[system] = {
            "link_metrics": calculate_link_metrics(
                actual,
                predicted
            ),
            "label_accuracy": calculate_label_accuracy(
                actual,
                predicted
            )
        }

    with open(DATA_DIR / "evaluation.json", "w") as file:
        json.dump(results, file, indent=4)

    return results

if __name__ == "__main__":
    results = evaluate_systems()

    for system, metrics in results.items():
        link = metrics["link_metrics"]

        print(f"\nSystem: {system}")
        print(f"Precision: {link['precision']:.4f}")
        print(f"Recall: {link['recall']:.4f}")
        print(f"Link F1: {link['f1']:.4f}")
        print(
            f"Label accuracy: "
            f"{metrics['label_accuracy']:.4f}"
        )