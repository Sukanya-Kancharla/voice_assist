from pathlib import Path


class MemoryAgent:
    """
    Handles conversation memory.
    """

    def __init__(self):

        prompt_path = Path("prompts/system_prompt.txt")

        with open(prompt_path, "r", encoding="utf-8") as file:
            system_prompt = file.read()

        self.system_message = {
            "role": "system",
            "content": system_prompt
        }

    def initialize_memory(self, session_state):

        if "messages" not in session_state:
            session_state.messages = [self.system_message]

    def get_messages(self, session_state):

        return session_state.messages

    def add_user_message(self, session_state, message):

        session_state.messages.append(
            {
                "role": "user",
                "content": message
            }
        )

    def add_assistant_message(self, session_state, message):

        session_state.messages.append(
            {
                "role": "assistant",
                "content": message
            }
        )

    def clear_memory(self, session_state):

        session_state.messages = [self.system_message]