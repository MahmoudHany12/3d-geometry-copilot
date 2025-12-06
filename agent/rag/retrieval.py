from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer


class Retriever:
    def __init__(self, docs: dict):
        # docs: {doc_id: content}
        self.ids = list(docs.keys())
        self.contents = [docs[i] for i in self.ids]
        if len(self.contents) == 0:
            # avoid errors with empty corpus
            self.vec = TfidfVectorizer()
            self.tfidf = None
        else:
            self.vec = TfidfVectorizer().fit(self.contents)
            self.tfidf = self.vec.transform(self.contents)

    def retrieve(self, query: str, k: int = 3) -> List[Tuple[str, float]]:
        """Return up to `k` (doc_id, score) tuples ranked by similarity to query."""
        if self.tfidf is None:
            return []
        qv = self.vec.transform([query])
        scores = (self.tfidf @ qv.T).toarray().ravel()
        ranked = sorted([(self.ids[i], float(scores[i])) for i in range(len(scores))], key=lambda x: -x[1])
        return ranked[:k]


def load_docs_from_strings(strings: dict) -> Retriever:
    return Retriever(strings)
