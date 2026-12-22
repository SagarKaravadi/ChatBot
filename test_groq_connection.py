
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# STEP 1: Load environment variables
load_dotenv()

# STEP 2: Get API key and model
api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

# STEP 3: Check configuration
if not api_key:
    raise ValueError("Groq API key not found!")

if not model_name:
    raise ValueError("Groq model name not found!")

# # STEP 4: Create Groq LLM
# llm = ChatGroq(
#     model=model_name,
#     temperature=0.2,
#     api_key=api_key
# )

# # STEP 5: Send a test question
# question = "What is Python?"

# response = llm.invoke(question)

# # STEP 6: Display answer
# print("\n========== GROQ RESPONSE ==========")

# print(response.content)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    api_key=api_key
)

question = "Explain machine learning"

response = llm.invoke(question)

answer = response.content

print(answer)
# response = llm.invoke("What is Python?")

# print(type(response))
# print(response.content)
# print(response.response_metadata)