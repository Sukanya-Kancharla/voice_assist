from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    """
    Handles text embeddings.
    """

    def __init__(self):

        print("Loading Embedding Model...")

        self.model = SentenceTransformer(
            "BAAI/bge-small-en-v1.5"
        )

        print("Embedding Model Loaded Successfully!")

    def embed_documents(self, texts: list):

        return self.model.encode(
            texts,
            normalize_embeddings=True
        ).tolist()

    def embed_query(self, query: str):

        return self.model.encode(
            query,
            normalize_embeddings=True
        ).tolist()
    