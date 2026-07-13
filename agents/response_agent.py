from services.llm_service import generate_response


class ResponseAgent:

    def process(self, question, context):

        prompt = f"""
You are an AI Assistant.

Answer ONLY from the provided context.

If the context contains the answer,
answer naturally and completely.

Do NOT say you don't know unless the context is empty.

-----------------------------
CONTEXT
-----------------------------

{context}

-----------------------------
QUESTION
-----------------------------

{question}

Answer:
"""

        messages = [
            {
                "role": "system",
                "content": "You answer questions only from the supplied context."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]

        response = generate_response(messages)

        print("\n" + "=" * 80)
        print("GENERATED RESPONSE:")
        print(response)
        print("=" * 80)

        return response