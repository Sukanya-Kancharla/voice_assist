from rag.retriever import Retriever


class RAGAgent:

    def __init__(self):

        self.retriever = Retriever()

    def get_context(
        self,
        question,
        top_k=3
    ):

        documents = self.retriever.retrieve(
            query=question,
            top_k=top_k
        )

        if not documents:
            return ""

        context = ""

        for index, document in enumerate(documents, start=1):

            context += f"\nContext {index}:\n"
            context += document
            context += "\n"

        return context

    def retrieve(
        self,
        question
    ):

        return self.get_context(question)