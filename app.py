
import streamlit as st

# =====================================================
# STEP 1: IMPORT REQUIRED MODULES
# =====================================================

from backend.chat_history import ChatHistory

try:
    from prompts import PERSONALITIES
except ModuleNotFoundError:
    from Prompts import PERSONALITIES

from chatbot import get_ai_client

from backend.rag_pipeline import (
    load_or_create_knowledge_base,
    generate_rag_answer
)

# =====================================================
# STEP 2: PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# =====================================================
# STEP 3: INITIALIZE STREAMLIT SESSION STATE
# =====================================================

# Store messages for displaying in Streamlit
if "messages" not in st.session_state:
    st.session_state.messages = []

# Store conversation history for Conversational RAG
if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatHistory()

# =====================================================
# STEP 4: LOAD PERSISTENT KNOWLEDGE BASE
# =====================================================

@st.cache_resource
def load_knowledge_base():

    return load_or_create_knowledge_base(
        "documents"
    )

# =====================================================
# STEP 5: INITIALIZE GROQ LLM
# =====================================================

@st.cache_resource
def load_groq_llm():

    return get_ai_client()

# =====================================================
# STEP 6: APPLICATION TITLE
# =====================================================

st.title("🤖 Multi-Personality AI Chatbot")

st.write(
    "Choose your AI personality and start chatting!"
)

# =====================================================
# STEP 7: INITIALIZE RAG COMPONENTS
# =====================================================

try:

    with st.spinner(
        "Loading documents and initializing AI..."
    ):

        index, chunks = load_knowledge_base()

        llm = load_groq_llm()

    st.success(
        f"Knowledge base loaded successfully! "
        f"{len(chunks)} chunks available."
    )

except Exception as e:

    st.error(
        "Could not initialize the RAG chatbot."
    )

    st.exception(e)

    st.stop()

# =====================================================
# STEP 8: SIDEBAR SETTINGS
# =====================================================

st.sidebar.title("Chatbot Settings")

personality = st.sidebar.selectbox(
    "Select Personality",
    list(PERSONALITIES.keys())
)

# =====================================================
# STEP 9: CLEAR CHAT FUNCTIONALITY
# =====================================================

if st.sidebar.button("Clear Chat"):

    # Clear Streamlit displayed messages
    st.session_state.messages = []

    # Clear Conversational RAG history
    st.session_state.chat_history.clear_history()

    st.rerun()

# =====================================================
# STEP 10: DISPLAY PREVIOUS CHAT MESSAGES
# =====================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =====================================================
# STEP 11: ACCEPT USER QUESTION
# =====================================================

user_input = st.chat_input(
    "Ask me anything..."
)

if user_input:

    # Save user question for Streamlit display
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Save user question in ChatHistory
    st.session_state.chat_history.add_user_message(
        user_input
    )

    # Display user question
    with st.chat_message("user"):

        st.markdown(user_input)

    # =================================================
    # STEP 12: GENERATE CONVERSATIONAL RAG ANSWER
    # =================================================

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents and generating answer..."
        ):

            try:

                answer = generate_rag_answer(
                    question=user_input,
                    index=index,
                    chunks=chunks,
                    llm=llm,
                    personality=PERSONALITIES[personality],
                    chat_history=st.session_state.chat_history
                )

                # =====================================
                # STEP 13: VALIDATE AI RESPONSE
                # =====================================

                if hasattr(answer, "content"):

                    answer = answer.content

                if (
                    answer is None
                    or not str(answer).strip()
                ):

                    st.warning(
                        "The AI returned an empty response. "
                        "Please try again."
                    )

                else:

                    answer = str(answer)

                    # Display AI answer
                    st.markdown(answer)

                    # Save answer for Streamlit display
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                    # Save answer in ChatHistory
                    st.session_state.chat_history.add_assistant_message(
                        answer
                    )

            except Exception as e:

                st.error(
                    "Sorry, something went wrong "
                    "while generating the answer."
                )

                st.exception(e)

                print(
                    "RAG Error:",
                    repr(e)
                )