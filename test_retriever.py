from rag.retriever import Retriever

retriever = Retriever()

results = retriever.retrieve(
    "What services does the company provide?"
)

print("\nRetrieved Chunks:\n")

for i, chunk in enumerate(results, 1):

    print(f"Chunk {i}")
    print(chunk)
    print("-" * 60)