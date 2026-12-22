
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

if not api_key or not model_name:
    raise ValueError("Check Groq configuration!")

# Configure LLM
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=200,
    timeout=1,
    api_key=api_key
)

question = "Explain Python in simple words."

try:

    print("Sending request to Groq...")

    response = llm.invoke(question)

    print("\n========== ANSWER ==========")
    print(response.content)

except Exception as e:

    print("\n========== ERROR ==========")

    print("Error type:", type(e).__name__)
    print("Error message:", e)

    print("\nThe request could not be completed.")

