
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# STEP 1: Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

# STEP 2: Check configuration
if not api_key or not model_name:
    raise ValueError("Check your Groq configuration!")

# STEP 3: Create LLM
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=200,
    api_key=api_key
)

# STEP 4: Send API request
question = "Explain Machine Learning"

response = llm.invoke(question)

# STEP 5: Display generated answer
print("\n========== GENERATED ANSWER ==========")
print(response.content)

# STEP 6: Display token usage
print("\n========== TOKEN USAGE ==========")
print(response.usage_metadata)

# STEP 7: Display additional metadata
print("\n========== RESPONSE METADATA ==========")
print(response.response_metadata)

# STEP 8: Display message ID
print("\n========== MESSAGE ID ==========")
print(response.id)

print("\n========== FINISH REASON ==========")

finish_reason = response.response_metadata.get(
    "finish_reason"
)

print("Why model stopped:", finish_reason)

if finish_reason == "length":
    print("The model reached its output token limit.")

elif finish_reason == "stop":
    print("The model completed its response normally.")

else:
    print("Other or provider-specific finish reason.")