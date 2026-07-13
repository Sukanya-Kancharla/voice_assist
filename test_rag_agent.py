from agents.rag_agent import RAGAgent


rag = RAGAgent()

question = "What services does the company provide?"

context = rag.retrieve(question)

print("\nRetrieved Context\n")
print("=" * 80)
print(context)