# def build_rag_prompt(question, context):

#     prompt = f"""
# You are a helpful AI assistant.

# Answer the user's question using the
# provided context.

# If the answer is not available in the
# context, clearly say that you do not
# have enough information.

# Do not invent information.

# Context:
# {context}

# User Question:
# {question}

# Answer:
# """

#     return prompt



def build_rag_prompt(question, context, personality=None):

    personality_instruction = personality or "Be a helpful assistant."

    prompt = f"""
You are a helpful AI assistant.

Personality instructions:
{personality_instruction}

Important rules:
1. Answer using the provided document context.
2. If the answer is not available in the context, say so clearly.
3. Do not invent information.
4. Follow the personality instructions only for your communication style.

Context:
{context}

User Question:
{question}

Answer:
"""
    return prompt