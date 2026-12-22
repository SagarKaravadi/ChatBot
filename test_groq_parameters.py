# import os

# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# api_key = os.getenv("GROQ_API_KEY")
# model_name = os.getenv("GROQ_MODEL")

# llm = ChatGroq(
#     model=model_name,
#     temperature=0.2,
#     max_tokens=300,
#     timeout=30,
#     api_key=api_key
# )

# question = "Explain Python in simple words."

# try:
#     response = llm.invoke(question)

#     print("\n========== ANSWER ==========")
#     print(response.content)

#     print("\n========== USAGE ==========")
#     print(response.usage_metadata)

# except Exception as e:
#     print("LLM Error:", e)



import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# STEP 1: Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

if not api_key or not model_name:
    raise ValueError("Check your Groq configuration!")

# STEP 2: Create LLM with parameters
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=500,
    timeout=30,
    api_key=api_key
)

# STEP 3: Ask a question
question = "Explain Python in simple words."

# STEP 4: Generate response
response = llm.invoke(question)

# STEP 5: Display answer
print("\n========== ANSWER ==========")
print(response.content)

# STEP 6: Display parameter information
print("\n========== TOKEN USAGE ==========")
print(response.usage_metadata)

print("\n========== FINISH REASON ==========")
print(response.response_metadata.get("finish_reason"))
