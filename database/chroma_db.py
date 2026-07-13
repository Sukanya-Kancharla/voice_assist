import chromadb


class ChromaDB:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="company_documents"
        )

        print("=" * 80)
        print("Collection Name:", self.collection.name)
        print("Collection Count:", self.collection.count())
        print("=" * 80)

    def add_documents(
        self,
        ids,
        documents,
        embeddings
    ):

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings
        )

        print("Documents Added Successfully")

    def search(
        self,
        query_embedding,
        top_k=5
    ):

        print("=" * 80)
        print("Searching ChromaDB...")
        print("=" * 80)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        print(results)

        return results