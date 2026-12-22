
# import os

# from openai import OpenAI
# from dotenv import load_dotenv

# # Load environment variables
# load_dotenv(override=True)


# # Create Groq API client
# def get_ai_client():

#     api_key = os.getenv("GROQ_API_KEY")

#     model = os.getenv(
#         "GROQ_MODEL",
#         "openai/gpt-oss-20b"
#     )

#     if not api_key:
#         raise RuntimeError(
#             "Groq API key is missing. "
#             "Check your .env file."
#         )

#     client = OpenAI(
#         api_key=api_key,
#         base_url="https://api.groq.com/openai/v1"
#     )

#     return client, model


# # Generate AI response
# def get_ai_response(messages):

#     client, model = get_ai_client()

#     response = client.chat.completions.create(
#         model=model,
#         messages=messages,
#         temperature=0.2,
#         max_tokens=1000
#     )

#     answer = response.choices[0].message.content

#     return answer




import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.rag_pipeline import generate_rag_answer

# Load environment variables
load_dotenv(override=True)


# Create Groq LLM
def get_ai_client():

    api_key = os.getenv("GROQ_API_KEY")

    model = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )

    if not api_key:
        raise RuntimeError(
            "Groq API key is missing. Check your .env file."
        )

    llm = ChatGroq(
        model=model,
        temperature=0.2,
        max_tokens=1500,
        timeout=60,
        api_key=api_key
    )

    return llm


# Generate RAG-based AI response
def get_ai_response(
    question,
    index,
    chunks,
    llm,
    personality
):

    answer = generate_rag_answer(
        question=question,
        index=index,
        chunks=chunks,
        llm=llm,
        personality=personality
    )

    return answer