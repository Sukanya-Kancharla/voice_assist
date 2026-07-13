from langchain_community.document_loaders import PyPDFLoader

from rag.chunker import DocumentChunker
from rag.embedding import EmbeddingModel
from database.chroma_db import ChromaDB


class DocumentIngestor:

    def __init__(self):

        self.chunker = DocumentChunker()
        self.embedding_model = EmbeddingModel()
        self.database = ChromaDB()

    def ingest(self, pdf_path):

        print("Loading PDF...")

        loader = PyPDFLoader(pdf_path)

        documents = loader.load()

        print(f"Loaded {len(documents)} pages")

        print("Chunking Documents...")

        chunks = self.chunker.split_documents(documents)

        print(f"Created {len(chunks)} chunks")

        texts = [chunk.page_content for chunk in chunks]

        print("Generating Embeddings...")

        embeddings = self.embedding_model.embed_documents(texts)

        ids = [str(i) for i in range(len(texts))]

        print("Saving into ChromaDB...")

        self.database.add_documents(
            ids=ids,
            documents=texts,
            embeddings=embeddings
        )

        print("Ingestion Completed Successfully!")