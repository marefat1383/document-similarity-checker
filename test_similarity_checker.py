import unittest

from similarity_checker import similarity


class SimilarityCheckerTests(unittest.TestCase):
    def test_similar_documents_score_higher_than_unrelated_text(self):
        similar = similarity("machine learning uses data", "data helps machine learning")
        unrelated = similarity("machine learning uses data", "fresh bread and tomato soup")
        self.assertGreater(similar, unrelated)
        self.assertGreaterEqual(similar, 0.0)
        self.assertLessEqual(similar, 1.0)

    def test_empty_document_is_rejected(self):
        with self.assertRaises(ValueError):
            similarity("", "some text")


if __name__ == "__main__":
    unittest.main()
