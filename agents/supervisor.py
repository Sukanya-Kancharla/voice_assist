from agents.rag_agent import RAGAgent
from agents.response_agent import ResponseAgent


class SupervisorAgent:

    def __init__(self):
        self.rag_agent = RAGAgent()
        self.response_agent = ResponseAgent()

    def handle_request(self, question):

        print("\n" + "=" * 80)
        print("USER QUESTION:")
        print(question)

        context = self.rag_agent.retrieve(question)

        print("\n" + "=" * 80)
        print("RETRIEVED CONTEXT:")
        print(context)
        print("=" * 80)

        # If nothing was retrieved
        if not context or str(context).strip() == "":
            return "I couldn't find that information in the provided document."

        response = self.response_agent.process(
            question=question,
            context=context
        )

        print("\n" + "=" * 80)
        print("LLM RESPONSE:")
        print(response)
        print("=" * 80)

        return response