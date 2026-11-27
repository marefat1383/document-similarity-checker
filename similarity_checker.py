import argparse

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def similarity(first: str, second: str) -> float:
    if not first.strip() or not second.strip():
        raise ValueError("Both documents must contain text")
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([first, second])
    return round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0, 0]), 4)


def main() -> None:
    parser = argparse.ArgumentParser(description="Measure similarity between two documents.")
    parser.add_argument("first", help="First document")
    parser.add_argument("second", help="Second document")
    args = parser.parse_args()
    print(f"Similarity: {similarity(args.first, args.second):.4f}")


if __name__ == "__main__":
    main()
