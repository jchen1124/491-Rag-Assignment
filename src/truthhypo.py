import csv
import json
import random
from pathlib import Path

DATA_DIR = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "truthhypo"
)

RANDOM_SEED = 42
SAMPLE_SIZE = 30


def load_dataset():
    file_path = DATA_DIR / "edges_test.tsv"

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")
        return list(reader)


def sample_dataset(dataset):
    rng = random.Random(RANDOM_SEED)
    return rng.sample(dataset, SAMPLE_SIZE)


if __name__ == "__main__":
    dataset = load_dataset()
    samples = sample_dataset(dataset)

    print("Total dataset examples:", len(dataset))
    print("Selected examples:", len(samples))

    output_file = DATA_DIR / "samples.json"

    with open(output_file, "w") as file:
        json.dump(samples, file, indent=4)

    print(json.dumps(samples[:3], indent=4))