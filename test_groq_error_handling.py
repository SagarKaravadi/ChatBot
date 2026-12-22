
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from groq import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError
)

# STEP 1: Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

# STEP 2: Check configuration
if not api_key or not model_name:
    raise ValueError("Check your Groq API configuration!")

# STEP 3: Create LLM
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=200,
    timeout=30,
    api_key=api_key
)

# STEP 4: Send request with error handling
question = "Explain Python in simple words."

try:

    print("Sending request to Groq...")

    response = llm.invoke(question)

    print("\n========== ANSWER ==========")
    print(response.content)

except AuthenticationError:
    print("Error: Invalid or expired API key.")

except RateLimitError:
    print("Error: API rate limit reached.")

except APIConnectionError:
    print("Error: Unable to connect to Groq.")

except APIStatusError as e:
    print("Groq API error:", e)

except Exception as e:
    print("Unexpected error:", e)

else:
    print("\nRequest completed successfully!")

finally:
    print("\nGroq request process finished.")
