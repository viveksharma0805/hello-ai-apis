from dotenv import load_dotenv
import anthropic
from openai import OpenAI

load_dotenv()  # reads your keys from .env

QUESTION = "In one sentence, what is intelligent document processing?"

def ask_claude(question):
    client = anthropic.Anthropic()  # finds ANTHROPIC_API_KEY
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=16000,
        messages=[{"role": "user", "content": question}],
    )
    return "".join(b.text for b in response.content if b.type == "text")

def ask_openai(question):
    client = OpenAI()  # finds OPENAI_API_KEY
    response = client.responses.create(model="gpt-6-luna", input=question)
    return response.output_text

if __name__ == "__main__":
    print("Question:", QUESTION)
    print("\nClaude:", ask_claude(QUESTION))
    print("\nOpenAI:", ask_openai(QUESTION))