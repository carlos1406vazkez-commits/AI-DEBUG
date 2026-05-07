from ai.embeddings import create_embedding
from ai.vector_store import VectorStore
from ai.keyword_matcher import (
    keyword_score
)

class TroubleshootingEngine:

    def __init__(self):

        self.db = VectorStore()

        # LOAD VECTOR DATABASE
        self.db.load(
            "data/vector_db"
        )

    # =================================================
    # SEARCH ENGINE
    # =================================================
    def search(self, query, top_k=3):

        # ==========================================
        # SEMANTIC SEARCH
        # ==========================================
        embedding = create_embedding(query)

        semantic_results = self.db.search(
            embedding,
            top_k=10
        )

        reranked = []

        # ==========================================
        # HYBRID RANKING
        # ==========================================
        for result in semantic_results:

            issue = result["data"]

            semantic_score = result["score"]

            keyword_bonus = keyword_score(
                query,
                issue
            )

            final_score = (
                semantic_score
                -
                keyword_bonus
            )

            reranked.append({

                "score": final_score,

                "semantic_score":
                semantic_score,

                "keyword_bonus":
                keyword_bonus,

                "data": issue
            })

        # ==========================================
        # SORT RESULTS
        # ==========================================
        reranked = sorted(
            reranked,
            key=lambda x: x["score"]
        )

        return reranked[:top_k]