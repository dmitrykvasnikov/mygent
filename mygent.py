import sys
import os
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()
api_key=os.getenv("API_KEY")

client = OpenAI(
    base_url="https://polza.ai/api/v1", api_key=api_key
)
# MODEL = "qwen/qwen4-35b-a3b@provider=alibaba"
MODEL = "ai-sage/gigachat3.5-432b-a28b"


def chat(user_message: str) -> str:
    reponse = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful personal assistant"},
            {"role": "user", "content": user_message},
        ],
    )
    return reponse.choices[0].message.content or "ERR: no answer"


if __name__ == "__main__":
    print(f"assistant ({MODEL}) - ctrl-c to quit")
    try:
        while True:
            question = input("\nyou: ")
            print("\nassistant:", chat(question))
    except EOFError, KeyboardInterrupt:
        print("\nbye")
