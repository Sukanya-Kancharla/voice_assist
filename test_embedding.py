from rag.embedding import EmbeddingModel

embedding_model = EmbeddingModel()

text = [
    "LangGraph is an orchestration framework.",
    "RAG improves LLM responses."
]

embeddings = embedding_model.embed_documents(text)

print(type(embeddings))
print(len(embeddings))
print(len(embeddings[0]))