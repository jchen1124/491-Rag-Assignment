# Retrieval-Augmented Generation Assignment

**Course:** CMSC 491 – Knowledge-Infused Learning  
**Author:** Jason Chen

## Overview

This project compares text-based and knowledge graph-based retrieval-augmented generation (RAG) using PubTator 3.0. It also implements an extension of the TruthHypo biomedical hypothesis generation task using a Quantitative Bipolar Argumentation Framework (QBAF) and the Quadratic Energy Model (QuEM).

- **Question 1:** Explanation of RAG components and the retrieval pipeline (in the report).
- **Question 2:** Text RAG and KG-RAG for retrieving chemical–gene relationships and verifying article evidence.
- **Question 3:** Atomic claim extraction, evidence retrieval, QBAF construction, QuEM scoring, and comparison against Text RAG and a KnowHD-style claim-checking approach.

## Setup

The project was developed using Python 3.11 and Ollama on macOS. Run the following commands from the project root (`491-rag-assignment/`).

### 1. Create a virtual environment and install dependencies

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The main Python dependencies are `requests`, `sentence-transformers`, `faiss-cpu`, and `rank-bm25` (0.2.2). Make sure all four are included in `requirements.txt`. The first use of the embedding model may require an internet connection to download its weights.

### 2. Set up Ollama

Install Ollama from [ollama.com](https://ollama.com/) and download the language model:

```bash
ollama pull qwen2.5:7b
```

Make sure Ollama is running. If it is not already running, start it in a separate terminal:

```bash
ollama serve
```

The Python scripts use the local Ollama API at `http://localhost:11434/api/generate`. No external LLM API key is required.

## Project structure

The following lists the main scripts and output files used in the assignment. Cache files and intermediate outputs are abbreviated.

```text
491-rag-assignment/
├── README.md
├── requirements.txt
├── src/
│   ├── pubtator.py           # PubTator API requests and caching
│   ├── llm.py                # Local Ollama requests
│   ├── text_rag.py           # Question 2: Text RAG
│   ├── kg_rag.py             # Question 2: KG-RAG
│   ├── truthhypo.py          # Sample 30 entity pairs
│   ├── hypotheses.py         # Generate candidate hypotheses
│   ├── claims.py             # Extract atomic claims
│   ├── corpus.py             # Build frozen article collection
│   ├── bm25_retrieval.py      # Retrieve article passages
│   ├── graph_retrieval.py     # Retrieve PubTator relations
│   ├── evidence.py           # Save evidence for each claim
│   ├── verification.py       # Classify support, attack, or neutral
│   ├── qbaf.py               # Construct argumentation graphs
│   ├── quem.py               # Score arguments and hypotheses
│   ├── comparison.py         # Compare the three systems
│   ├── evaluation.py         # Relation-link and label metrics
│   ├── manual_evaluation.py  # Select claims for manual review
│   └── claim_accuracy.py     # Claim-support accuracy
├── data/
│   ├── <cached PubTator API responses>.json
│   └── truthhypo/
│       ├── edges_test.tsv
│       ├── samples.json
│       ├── candidates.json
│       ├── claims.json
│       ├── corpus.json
│       ├── evidence.json
│       ├── verified_evidence.json
│       ├── qbafs.json
│       ├── quem_results.json
│       ├── comparison.json
│       ├── evaluation.json
│       ├── manual_claims.json
│       ├── manual_claims_reviewed.json
│       └── claim_accuracy.json
└── results/
    ├── text_rag_<GENE>.json
    └── kg_rag_<GENE>.json
```

## Question 2: Text RAG and KG-RAG

Both systems use the same six query seeds: JAK1, TP53, BRCA1, EGFR, IL6, and TNF.

### Run the systems

```bash
python src/text_rag.py
python src/kg_rag.py
```

Text RAG retrieves abstracts using PubTator text search, creates an embedding index with FAISS, and passes relevant article passages to the language model. It does not use the relation endpoint to select chemical candidates.

KG-RAG resolves each gene to its PubTator entity ID, retrieves `negative_correlate` chemical relations, ranks chemicals by publication count, and retrieves article evidence using relation-specific searches.

### Model and retrieval settings

| Setting | Text RAG | KG-RAG |
| --- | --- | --- |
| Language model | `qwen2.5:7b` | `qwen2.5:7b` |
| Maximum context size | 4,096 tokens | 4,096 tokens |
| Temperature | 0 | 0 |
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` | Same |
| Chunk size | 80 words | 80 words |
| Chunk overlap | 20 words | 20 words |
| Retrieval | FAISS, cosine similarity | FAISS, cosine similarity after graph retrieval |
| Top-k passages | 10 per query | 3 per chemical |
| Article search | 5 pages per gene | Relation-specific search; up to 3 valid abstracts per chemical |
| Chemical candidates | Up to 3 per gene | Top 3 by publication count per gene |

The generated outputs are stored in `results/text_rag_<GENE>.json` and `results/kg_rag_<GENE>.json`. These files contain the generated answers and retrieved evidence. The evidence classifications and comparison metrics are documented in Question 2c–2d of the report. The classifications distinguish evidence supporting a negative relationship from contradicted or unestablished claims; PubTator relation labels alone do not prove causation.

### Results

| Metric | Text RAG | KG-RAG |
| --- | ---: | ---: |
| Candidates returned | 1 | 18 |
| Supported candidates | 1 | 15 |
| Average precision@3 | 5.56% | 83.33% |
| Citation accuracy (PMID) | 100% | 96.15% |
| Evidence excerpt accuracy | 57.14% | 85.19% |

Precision@3 uses three available candidate slots for each of the six genes, so unfilled slots do not count as correct. Citation accuracy checks whether a generated PMID occurs in the retrieved context; it is separate from whether the article supports the claim. These figures reflect the submitted report's evidence judgments.

## Question 3: Evidence-grounded hypothesis generation

### 1. Obtain the TruthHypo dataset

The project uses the public `edges_test.tsv` file from the TruthHypo repository. If the file is already included in `data/truthhypo/`, skip this download step.

```bash
mkdir -p data/truthhypo
curl -L https://raw.githubusercontent.com/gzxiong/TruthHypo/main/data/edges_test.tsv \
  -o data/truthhypo/edges_test.tsv
```

### 2. Generate the candidates and retrieve evidence

Run these scripts in order from the project root:

```bash
python src/truthhypo.py
python src/hypotheses.py
python src/claims.py
python src/corpus.py
python src/evidence.py
```

The dataset sampling uses a random seed of 42 to select 30 entity pairs. Three candidate hypotheses are generated for each pair, one per possible relation label. The ground-truth relation is not passed to the language model during candidate generation.

Each candidate is divided into atomic claims, including a claim representing its predicted relation. The frozen article collection is built from PubTator searches for the entity pairs and individual entities. Up to five PMIDs are selected from each search before deduplication and abstract retrieval. BM25 retrieves the top three relevant passages per claim, and PubTator provides additional entity–relation evidence.

### 3. Construct QBAFs and calculate QuEM scores

```bash
python src/verification.py
python src/qbaf.py
python src/quem.py
```

Evidence is classified as support, attack, or neutral. Missing evidence is not treated as an attack. Each claim begins with a strength of 0.5. Text evidence is normalized using its BM25 score divided by the maximum BM25 score for that claim; graph evidence uses `log(1+n) / log(1+n_max)`, where `n` is the publication count for the edge and `n_max` is the maximum for the claim.

QuEM calculates the final strengths in topological order, and the mean final claim strength determines each candidate's score. The system compares graph evidence multipliers of 1.0 and 0.75. Neither multiplier changed the selected hypotheses in the 30-pair experiment.

### 4. Compare systems and calculate relation metrics

```bash
python src/comparison.py
python src/evaluation.py
```

The comparison uses the same candidate pool and saved retrieval results:

- **Text RAG:** The LLM scores each candidate using only article passages.
- **KnowHD-style approach:** The LLM checks each claim using article and graph evidence; the hypothesis score is the proportion of supported claims.
- **QBAF–QuEM:** The hypothesis score is the mean of the final weighted claim strengths.

For equal candidate scores, the first candidate is selected. This introduces a possible bias toward earlier relation labels. The KnowHD implementation is an adaptation of the paper rather than an exact reproduction of its experimental setup.

`comparison.json` contains the candidate scores, selected hypotheses for each system, and associated text and graph evidence for all 30 entity pairs. `evaluation.json` contains the relation-link and relation-label evaluation metrics.

### 5. Evaluate claim-support accuracy

If the original claim sample is not already provided, generate it using:

```bash
python src/manual_evaluation.py
```

This selects 30 distinct claims using a random seed of 42 and saves them to `manual_claims.json`. Keep this original file unchanged. The corresponding annotated file, `manual_claims_reviewed.json`, contains a binary support label and a reason for each claim.

The reference annotations were prepared with ChatGPT assistance and require human review against the saved evidence. If creating the annotations again, review each claim independently and set `manual_supported` to `1` only when the evidence fully supports it, or `0` otherwise. Save the reviewed annotations separately before running:

```bash
python src/claim_accuracy.py
```

The script uses text-only claim checking for Text RAG, the saved binary predictions for KnowHD, and a final QuEM claim strength greater than 0.5 as the support threshold. Results are saved to `claim_accuracy.json`.

### Model and retrieval settings

| Setting | Value |
| --- | --- |
| Language model | `qwen2.5:7b` |
| Temperature | 0 |
| Maximum context size | 4,096 tokens |
| Entity-pair sample | 30 |
| Random seed | 42 |
| Candidates per entity pair | 3 |
| Text retrieval | BM25Okapi (`rank-bm25`) |
| Chunk size / overlap | 80 / 20 words |
| Top-k text passages | 3 per claim |
| Graph relation types | `positive_correlate`, `negative_correlate`, `stimulate`, `inhibit`, `associate`, `interact` |
| Initial claim strength | 0.5 |
| Graph evidence multipliers | 1.0 and 0.75 |
| Manual claim sample | 30 distinct claims |

### Results

The experiment used 90 candidate hypotheses, 261 atomic claims, 366 articles, 1,372 indexed article passages, 783 retrieved text evidence records, and 25 graph evidence records.

| Metric | Text RAG | KnowHD | QBAF–QuEM |
| --- | ---: | ---: | ---: |
| Relation-link precision | 83.33% | 83.33% | 83.33% |
| Relation-link recall | 100% | 100% | 100% |
| Relation-link F1 | 90.91% | 90.91% | 90.91% |
| Relation-label accuracy | 23.33% | 46.67% | 53.33% |
| Claim-support accuracy | 76.67% | 76.67% | 80.00% |

All three systems selected the same hypothesis for 20 out of 30 entity pairs. All three predicted that a relationship existed for every pair. The small sample size, limited graph evidence, automatic evidence classifications, AI-assisted claim annotations, and tie-breaking method should be considered when interpreting the results.

## Data caching and reproducibility

PubTator API responses are cached in `data/` as JSON files. Cache filenames are generated from the request information, and the files contain the request URL, retrieval timestamp, and original response.

- Question 2 data was retrieved between December 3 and December 5, 2026, as documented in the report.
- The Question 3 frozen corpus was completed on December 8, 2026 (UTC). Individual PubTator retrieval timestamps, including graph requests, are recorded in the cached responses.

Keep the original cache, TruthHypo dataset, generated candidates, frozen article corpus, reviewed claims, and intermediate outputs when reproducing the reported results. PubTator publication counts and article search results may change over time. Several pipeline stages save intermediate results or resume from existing outputs; a fresh run may differ from the original experiment.

To reproduce only the saved relation evaluation, run `python src/evaluation.py` with the original `samples.json` and `comparison.json` present. This does not require additional API calls or LLM inference. Claim-support evaluation reuses the saved KnowHD and QuEM scores but performs additional local LLM checks for the text-only baseline. Do not overwrite the original outputs when testing a new run.

## References

- Xiong et al. (2025). *Toward Reliable Scientific Hypothesis Generation: Evaluating Truthfulness and Hallucination in Large Language Models*. IJCAI 2025. [Paper](https://ijcai.org/proceedings/2025/0873.pdf)
- [TruthHypo public dataset and code](https://github.com/gzxiong/TruthHypo)
- [PubTator 3.0](https://www.ncbi.nlm.nih.gov/research/pubtator3/)
- [Ollama](https://ollama.com/)

## AI assistance

ChatGPT was used to help understand the assignment, implement and debug the retrieval and evaluation pipelines, prepare proposed claim annotations, interpret results, and organize the written report and README. Qwen 2.5 7B was the language model used by the implemented systems.
