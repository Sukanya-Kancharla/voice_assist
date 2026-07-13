from agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent()

question = "What services does the company provide?"

response = supervisor.handle_request(question)

print("\nFinal Response\n")
print("=" * 80)
print(response)