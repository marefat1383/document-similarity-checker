# Document Similarity Checker

A small educational AI project that measures how similar two text documents are using TF-IDF vectors and cosine similarity.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Run

```bash
python similarity_checker.py "machine learning uses data" "data helps machine learning"
```

## Test

```bash
python -m unittest test_similarity_checker.py
```

The score is a simple text-similarity signal and should not be treated as a complete semantic understanding of documents.
