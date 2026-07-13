from groq import Groq

from config import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE,
    MAX_TOKENS,
)

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not set in environment variables")

client = Groq(api_key=GROQ_API_KEY)


def generate_response(messages: list) -> str:
    """
    Sends the entire conversation history to Groq
    and returns the assistant's response.
    Raises exceptions for error handling in the caller.
    """
    try:
        if not messages:
            raise ValueError("Messages list is empty")

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=TEMPERATURE,
            max_completion_tokens=MAX_TOKENS,
        )

        if not response.choices or not response.choices[0].message.content:
            raise ValueError("No content in response")

        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Error in generate_response(): {str(e)}")
        raise