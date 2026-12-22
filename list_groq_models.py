import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

models = client.models.list()

print("========== AVAILABLE MODELS ==========")

for model in models.data:
    print(model.id)




# llm = Groq(
#     model="openai/gpt-oss-120b",
#     temperature=0.2,
#     api_key=os.getenv("GROQ_API_KEY")
# )

# question = "Explain machine learning"

# response = llm.invoke(question)

# answer = response.content

# print(answer)