
from pathlib import Path

# =====================================================
# STEP 1: IMPORT REQUIRED MODULES
# =====================================================

from backend.document_loader import (
    load_document,
    load_documents_from_folder
)

from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings

from backend.reranker import rerank_chunks

from backend.faiss_store import (
    create_faiss_index,
    save_faiss_index,
    load_faiss_index
)

from backend.chunk_store import (
    save_chunks,
    load_chunks
)

from backend.retriever import retrieve_relevant_chunks
from backend.context_builder import build_context
from backend.rag_prompt import build_rag_prompt

from backend.long_term_memory import get_relevant_memories

from backend.memory_manager import (
    get_recent_messages,
    summarize_conversation
)


# =====================================================
# STEP 2: EXTRACT RESPONSE TEXT
# =====================================================

def extract_response_text(response):

    if isinstance(response, str):
        return response.strip()

    content = getattr(response, "content", "")

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, str):
                text_parts.append(item)

            elif isinstance(item, dict):

                text_value = item.get("text", "")

                if text_value:
                    text_parts.append(text_value)

        return "\n".join(text_parts).strip()

    return ""


# =====================================================
# STEP 3: CREATE KNOWLEDGE BASE
# =====================================================

def create_knowledge_base(source_path):

    source_path = Path(source_path)

    if source_path.is_dir():

        documents = load_documents_from_folder(
            str(source_path)
        )

    elif source_path.is_file():

        documents = load_document(
            str(source_path)
        )

    else:

        raise FileNotFoundError(
            f"Source path not found: {source_path}"
        )

    # Ensure documents is a flat list
    if not isinstance(documents, list):
        documents = [documents]

    flat_documents = []

    for item in documents:

        if isinstance(item, list):
            flat_documents.extend(item)

        else:
            flat_documents.append(item)

    documents = flat_documents

    if not documents:
        raise ValueError("No documents were loaded.")

    # Split documents into chunks
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No chunks were generated.")

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Create FAISS index
    index = create_faiss_index(embeddings)

    return index, chunks


# =====================================================
# STEP 4: LOAD OR CREATE KNOWLEDGE BASE
# =====================================================

def load_or_create_knowledge_base(
    source_path="documents",
    index_path="vector_db/documents.index",
    chunks_path="vector_db/chunks.pkl"
):

    index_path = Path(index_path)
    chunks_path = Path(chunks_path)

    if index_path.exists() and chunks_path.exists():

        print("Loading existing knowledge base...")

        try:

            index = load_faiss_index(str(index_path))
            chunks = load_chunks(str(chunks_path))

            if index.ntotal == len(chunks):

                print("FAISS index loaded successfully!")
                print("Chunks loaded successfully!")
                print("Knowledge base loaded successfully!")

                return index, chunks

            print("Index and chunks do not match.")
            print("Rebuilding knowledge base...")

        except Exception as error:

            print("Error loading knowledge base:", error)
            print("Rebuilding knowledge base...")

    # Create a new knowledge base
    index, chunks = create_knowledge_base(source_path)

    index_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    chunks_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    save_faiss_index(index, str(index_path))
    save_chunks(chunks, str(chunks_path))

    print("New knowledge base created and saved!")

    return index, chunks


# =====================================================
# STEP 5: REWRITE FOLLOW-UP QUESTIONS
# =====================================================

def rewrite_followup_question(
    question,
    chat_history,
    llm,
    history_context=None
):

    if not chat_history:
        return question

    if history_context:

        history_text = history_context

    else:

        history_text = ""

        for message in chat_history:

            history_text += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

    prompt = f"""
You are a question rewriting assistant.

Use the previous conversation to understand
the user's latest question.

Rewrite the latest question as a standalone question.

Rules:
1. Preserve the user's original meaning.
2. Use relevant information from previous messages.
3. Do not answer the question.
4. If the question is already clear, keep it unchanged.
5. Return only the rewritten question.

Previous conversation:
{history_text}

Latest question:
{question}

Standalone question:
"""

    try:

        response = llm.invoke(prompt)

        rewritten_question = extract_response_text(response)

        if not rewritten_question:
            return question

        return rewritten_question

    except Exception as error:

        print("Question rewriting failed:", error)

        return question


# =====================================================
# STEP 6: GENERATE RAG ANSWER WITH MEMORY
# =====================================================

def generate_rag_answer(
    question,
    index,
    chunks,
    llm,
    personality=None,
    chat_history=None
):

    print("\n========== RAG PIPELINE STARTED ==========")

    # -------------------------------------------------
    # 6.1: PREPARE CHAT HISTORY
    # -------------------------------------------------

    if chat_history is None:

        chat_history = []

    elif hasattr(chat_history, "get_history"):

        chat_history = chat_history.get_history()

    else:

        chat_history = list(chat_history)

    # Avoid including current question twice
    if (
        chat_history
        and chat_history[-1].get("role") == "user"
        and chat_history[-1].get("content") == question
    ):

        chat_history = chat_history[:-1]

    print("Total previous messages:", len(chat_history))

    # -------------------------------------------------
    # 6.2: SELECT RECENT MESSAGES
    # -------------------------------------------------

    recent_messages = get_recent_messages(
        chat_history,
        limit=5
    )

    print("Recent messages:", len(recent_messages))

    # -------------------------------------------------
    # 6.3: SUMMARIZE OLDER CONVERSATION
    # -------------------------------------------------

    if recent_messages:

        older_messages = chat_history[:-len(recent_messages)]

    else:

        older_messages = chat_history

    summary = ""

    if older_messages:

        print("Summarizing older conversation...")

        try:

            summary = summarize_conversation(
                older_messages,
                llm
            )

        except Exception as error:

            print("Conversation summarization failed:", error)

    # -------------------------------------------------
    # 6.4: BUILD CONVERSATION MEMORY CONTEXT
    # -------------------------------------------------

    history_text = ""

    if summary:

        history_text += (
            "Summary of older conversation:\n"
            + summary
            + "\n\n"
        )

    if recent_messages:

        history_text += "Recent conversation:\n"

        for message in recent_messages:

            history_text += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

    # -------------------------------------------------
    # 6.5: REWRITE FOLLOW-UP QUESTION
    # -------------------------------------------------

    standalone_question = rewrite_followup_question(
        question,
        chat_history,
        llm,
        history_context=history_text
    )

    print("\nOriginal question:", question)
    print("Rewritten question:", standalone_question)

    # -------------------------------------------------
    # 6.6: RETRIEVE RELEVANT DOCUMENT CHUNKS
    # -------------------------------------------------

    # STEP 1: Retrieve candidate chunks using FAISS

    retrieved_docs = retrieve_relevant_chunks(
        standalone_question,
        index,
        chunks,
        top_k=5
    )

    print(
        "\nChunks retrieved by FAISS:",
        len(retrieved_docs)
    )

    # STEP 2: Check retrieval results

    if not retrieved_docs:

        return (
            "I could not find relevant information "
            "in the uploaded documents."
        )

    # STEP 3: Rerank retrieved chunks

    reranked_docs = rerank_chunks(
        standalone_question,
        retrieved_docs,
        top_n=3
    )

    print(
        "Chunks after reranking:",
        len(reranked_docs)
    )

    # STEP 4: Use reranked chunks

    retrieved_docs = reranked_docs

    print(
        "\nRetrieved chunks:",
        len(retrieved_docs)
    )

    if not retrieved_docs:

        return (
            "I could not find relevant information "
            "in the uploaded documents."
        )

    # -------------------------------------------------
    # 6.7: BUILD DOCUMENT CONTEXT
    # -------------------------------------------------

    context = build_context(retrieved_docs)

    print("\nDocument context created.")

    # -------------------------------------------------
    # 6.8: BUILD RAG PROMPT
    # -------------------------------------------------

    prompt = build_rag_prompt(
        standalone_question,
        context,
        personality
    )

    # -------------------------------------------------
    # 6.9: ADD CONVERSATION MEMORY
    # -------------------------------------------------

    if history_text:

        prompt = (
            str(prompt)
            + "\n\nPrevious Conversation and Memory:\n"
            + history_text
            + "\nUse this information to understand "
              "follow-up questions and personalize "
              "the explanation when relevant."
        )

    # -------------------------------------------------
    # 6.10: RETRIEVE RELEVANT LONG-TERM MEMORY
    # -------------------------------------------------

    print("\n========== LONG-TERM MEMORY ==========")

    try:

        relevant_memories = get_relevant_memories(
            standalone_question
        )

    except Exception as error:

        print("Long-term memory retrieval failed:", error)

        relevant_memories = {}

    if isinstance(relevant_memories, dict) and relevant_memories:

        print("Relevant saved memories found.")

        memory_context = "Relevant User Memories:\n"

        for key, value in relevant_memories.items():

            memory_context += f"{key}: {value}\n"

        prompt = (
            str(prompt)
            + "\n\n"
            + memory_context
            + "\nUse these saved memories only "
              "when relevant to the question."
            + "\nDo not treat user memories as "
              "evidence about uploaded documents."
        )

    else:

        print("No relevant saved memories found.")

    # -------------------------------------------------
    # 6.11: GENERATE FINAL ANSWER
    # -------------------------------------------------

    print("\nGenerating final answer...")

    try:

        response = llm.invoke(prompt)

        answer = extract_response_text(response)

    except Exception as error:

        print("LLM generation failed:", error)

        return (
            "Sorry, something went wrong while "
            "generating your answer. Please try again."
        )

    # -------------------------------------------------
    # 6.12: CHECK AND RETURN ANSWER
    # -------------------------------------------------

    if not answer:

        return (
            "Sorry, I could not generate an answer. "
            "Please try asking again."
        )

    print("\n========== RAG PIPELINE COMPLETED ==========")

    return answer
