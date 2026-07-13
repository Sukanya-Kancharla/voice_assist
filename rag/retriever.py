from rag.embedding import EmbeddingModel
from database.chroma_db import ChromaDB


class Retriever:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.database = ChromaDB()

    def retrieve(
        self,
        query,
        top_k=3
    ):

        print("=" * 80)
        print("QUERY:", query)

        query_embedding = self.embedding_model.embed_query(query)

        results = self.database.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        print("=" * 80)
        print("RAW CHROMA RESULT:")
        print(results)

        documents = results.get("documents", [[]])

        if len(documents) == 0 or len(documents[0]) == 0:
            print("NO DOCUMENTS FOUND")
            return []

        print("=" * 80)
        print("RETRIEVED DOCUMENTS:")
        for doc in documents[0]:
            print(doc[:300])
            print("-" * 50)

        return documents[0]