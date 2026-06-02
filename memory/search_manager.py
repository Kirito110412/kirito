from rank_bm25 import BM25Okapi
import numpy as np
from typing import List, Dict

class SearchManager:
    """Zero-RAM keyword indexer using BM25."""
    def __init__(self):
        self.corpus: List[str] = []
        self.documents: List[Dict[str, str]] = []
        self.bm25 = None

    def add_document(self, doc_id: str, content: str):
        self.documents.append({"id": doc_id, "content": content})
        self.corpus.append(content)
        tokenized_corpus = [doc.split(" ") for doc in self.corpus]
        self.bm25 = BM25Okapi(tokenized_corpus)

    def search(self, query: str, top_n: int = 3) -> List[Dict[str, str]]:
        if not self.bm25:
            return []

        tokenized_query = query.split(" ")
        doc_scores = self.bm25.get_scores(tokenized_query)
        top_indices = np.argsort(doc_scores)[::-1][:top_n]

        results = []
        for idx in top_indices:
            if doc_scores[idx] > 0: # Only return relevant docs
                results.append(self.documents[idx])
        return results
