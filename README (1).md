<!-- # AI Chatbot Project -- Retrieval-Augmented Generation (RAG)

A learning project to build an AI chatbot that can answer questions
using information from uploaded documents. The project is being
developed step by step, starting with document loading and ending with a
Retrieval-Augmented Generation (RAG) pipeline.

> **Project progress:** Learning and implementation work has been
> covered through Day 17. Some practical scripts still need a successful
> run or final verification. The progress table below distinguishes
> confirmed work from topics that have been taught but not yet verified.

## 1. Project objectives

-   Load documents in TXT, PDF, and DOCX formats.
-   Split long documents into smaller text chunks.
-   Generate vector embeddings from document text.
-   Store and search embeddings using FAISS.
-   Retrieve the original text chunks relevant to a user's question.
-   Build context from retrieved chunks.
-   Construct a RAG prompt that can be sent to a language model.
-   Integrate the retrieval pipeline with the chatbot interface in a
    later stage.

## 2. Technologies and libraries

  -----------------------------------------------------------------------
  Technology / library                Purpose
  ----------------------------------- -----------------------------------
  Python                              Main programming language

  LangChain                           Document loading, document objects,
                                      and text splitting

  PyPDF / PyPDFLoader                 Reading PDF documents

  python-docx / Docx2txtLoader        Reading Word documents

  Sentence Transformers               Creating local text embeddings

  `all-MiniLM-L6-v2`                  Embedding model used in the
                                      lessons; produces 384-dimensional
                                      vectors

  FAISS                               Storing and searching vector
                                      embeddings

  NumPy                               Preparing vectors in the format
                                      expected by FAISS

  Streamlit                           Chatbot user interface in the
                                      existing project

  Groq API                            Language-model responses in the
                                      existing chatbot setup

  python-dotenv                       Loading environment variables from
                                      `.env`
  -----------------------------------------------------------------------

## 3. Project folder structure

The following is the structure discussed during development. Some files
may still need to be created or checked in the local project.

``` text
AI_Chatbot_Project/
│
├── app.py
├── chatbot.py
├── prompts.py
├── requirements.txt
├── .env
├── .gitignore
│
├── backend/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── faiss_store.py
│   ├── retriever.py
│   ├── context_builder.py
│   └── rag_prompt.py
│
├── documents/
│   ├── Python_Notes.txt
│   ├── ML_Notes.txt
│   ├── Python_Notes.docx
│   └── Python_Notes.pdf
│
├── vector_db/
│   └── documents.index
│
├── test_loader.py
├── test_splitter.py
├── test_chunk_comparison.py
├── test_embeddings.py
├── test_faiss_basic.py
├── test_faiss_documents.py
├── test_faiss_search.py
├── test_faiss_retrieval.py
├── save_faiss_index.py
├── load_faiss_index.py
├── test_retriever.py
└── test_rag_context.py
```

**Note:** `vector_db/documents.index` is generated when the FAISS save
script runs successfully. The structure above is a target/reference
structure, not a claim that every listed file has been verified on disk.

## 4. Backend modules

### `backend/document_loader.py`

Loads supported document formats: - `.txt` using `TextLoader` - `.pdf`
using `PyPDFLoader` - `.docx` using `Docx2txtLoader`

It returns LangChain `Document` objects containing `page_content` and
`metadata`.

### `backend/text_splitter.py`

Splits loaded documents into smaller chunks using
`RecursiveCharacterTextSplitter`.

The implementation supports configurable: - `chunk_size` -
`chunk_overlap`

It also uses `add_start_index=True` to preserve each chunk's starting
character position in metadata.

### `backend/embeddings.py`

Uses Sentence Transformers to convert text into numerical vectors.

Model used in the lessons:

``` text
sentence-transformers/all-MiniLM-L6-v2
```

The model produces 384-dimensional embeddings. The same compatible
embedding model should be used for document chunks and user queries.

### `backend/faiss_store.py`

Contains functions for: - Creating a FAISS index from embeddings. -
Saving an index using `faiss.write_index()`. - Loading an index using
`faiss.read_index()`.

The basic FAISS index stores vectors, not the original document text and
metadata. Keep the corresponding chunks in the same order as the vectors
added to the index.

### `backend/retriever.py`

Converts a user's question into an embedding, searches the FAISS index,
and returns the matching original chunks with metadata and distances.

### `backend/context_builder.py`

Combines retrieved text chunks into one context string. It also includes
source labels when source metadata is available.

### `backend/rag_prompt.py`

Combines the assistant instructions, retrieved context, and user's
question into a final RAG prompt. The prompt instructs the model to
acknowledge when the supplied context does not contain enough
information.

## 5. RAG workflow

The intended document-question-answering pipeline is:

``` text
Documents (TXT / PDF / DOCX)
              |
              v
       Document Loader
              |
              v
        Text Splitter
              |
              v
      Document Chunks
              |
              v
     Sentence Transformers
       (Embeddings)
              |
              v
          FAISS Index
              |
              |             User Question
              |                    |
              |                    v
              |             Query Embedding
              |                    |
              +---------> FAISS Similarity Search
                                   |
                                   v
                         Retrieve Original Chunks
                                   |
                                   v
                            Build Context
                                   |
                                   v
                             Build RAG Prompt
                                   |
                                   v
                         Language Model (LLM)
                                   |
                                   v
                            Final Answer
```

The Day 17 work prepares the final RAG prompt. A successful end-to-end
LLM call using that prompt is a separate integration step.

## 6. Learning progress: Day 1 to Day 17

  -----------------------------------------------------------------------
  Day                     Topic                   Progress
  ----------------------- ----------------------- -----------------------
  1                       Project setup and       TXT loading test was
                          document loading        run successfully

  2                       Loading TXT, PDF, and   User confirmed the
                          DOCX documents          document-loading test

  3                       LangChain Document      Topic covered
                          objects and metadata    

  4                       Text splitting          Topic and practical
                          fundamentals            code covered

  5                       Chunk size, overlap,    User confirmed
                          and metadata            completion
                          preservation            

  6                       Text embeddings and     Topic and practical
                          Sentence Transformers   code covered

  7--10                   Embedding and retrieval Topics covered; not all
                          foundations / revision  practical checks
                                                  independently confirmed

  11                      Introduction to FAISS   Topic and basic search
                                                  code covered

  12                      Creating a FAISS index  Practical code covered;
                          from document           final run needs
                          embeddings              confirmation

  13                      FAISS similarity search Topic and test code
                                                  covered; final run
                                                  needs confirmation

  14                      Retrieving original     Test was run but
                          chunks using FAISS      encountered an
                          indices                 embeddings
                                                  function-signature
                                                  error; fix and rerun
                                                  need confirmation

  15                      Saving and loading a    Save/load code and
                          FAISS index             concepts covered;
                                                  successful execution
                                                  needs confirmation

  16                      Building a reusable     User reported
                          retrieval function      completing the day;
                                                  practice quiz score was
                                                  8/10

  17                      Context building and    Lesson covered; MCQ
                          RAG prompt creation     test score was 8/10;
                                                  practical execution
                                                  still needs
                                                  confirmation
  -----------------------------------------------------------------------

### Day 17 knowledge check

Latest Day 17 MCQ result: **8/10**.

Topics to revise: 1. `"\n\n".join(context_parts)` returns one string
with a blank line between items; it does not return a list. 2.
`build_context()` prepares context. It does not itself call an LLM or
generate the final answer.

## 7. Setup

Open PowerShell and move into the project folder:

``` powershell
cd C:\AI_Chatbot_Project
```

Activate the virtual environment:

``` powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies if they are not already installed:

``` powershell
python -m pip install langchain langchain-community langchain-text-splitters langchain-huggingface langchain-classic faiss-cpu sentence-transformers pypdf python-docx docx2txt streamlit python-dotenv
```

If your project uses Groq, install its client library if it is not
already installed:

``` powershell
python -m pip install groq
```

The first use of Sentence Transformers may download the embedding model.
An internet connection may be required for that initial download.

## 8. Running practical tests

Run the relevant test scripts from the project root, after activating
the virtual environment.

``` powershell
python test_loader.py
python test_splitter.py
python test_chunk_comparison.py
python test_embeddings.py
python test_faiss_documents.py
python test_faiss_search.py
python test_faiss_retrieval.py
python save_faiss_index.py
python load_faiss_index.py
python test_retriever.py
python test_rag_context.py
```

Run only scripts that currently exist in your project. If a script
reports an error, fix that error before treating the corresponding
practical task as verified.

## 9. Important implementation notes

-   `chunk_size` and `chunk_overlap` are character counts when the
    splitter uses Python's `len` function.
-   `chunk_overlap` must be smaller than `chunk_size`.
-   The embedding array for four chunks with 384 dimensions has shape
    `(4, 384)`.
-   A single query vector normally needs shape `(1, 384)` before FAISS
    search.
-   FAISS indices are zero-based positions in the vectors added to the
    index.
-   Keep the original `chunks` list in exactly the same order as the
    vectors stored in FAISS.
-   With `IndexFlatL2`, returned distances are squared L2 distances; a
    smaller distance indicates a nearer vector.
-   Use `k = min(top_k, index.ntotal)` to avoid requesting more results
    than the index contains.
-   The basic FAISS index does not save original text or LangChain
    metadata. Preserve the chunk data separately or recreate it in
    exactly the same order.
-   Do not switch embedding models between document indexing and query
    embedding without a compatible shared embedding space.

## 10. API key and environment security

Keep API keys in `.env`, not directly in Python source code.

Example `.env` entry:

``` text
GROQ_API_KEY=your_actual_api_key_here
```

Load it through environment variables in Python, for example with
`python-dotenv` and `os.getenv()`.

**Never commit `.env` to GitHub or share your real API key.** Ensure
`.env` is listed in `.gitignore`. If an API key is accidentally exposed,
rotate it with the provider.

## 11. Next development steps

1.  Confirm and fix the `generate_embeddings()` function signature if
    the Day 14 error is still present.
2.  Run the Day 14 retrieval test successfully.
3.  Run and verify the Day 15 FAISS save/load scripts.
4.  Run and verify the Day 16 retriever test.
5.  Run and verify the Day 17 context and prompt test.
6.  Integrate the generated RAG prompt with the existing Groq/chatbot
    function.
7.  Connect the retrieval pipeline to the Streamlit interface.
8.  Test questions whose answers are present and absent from the
    uploaded documents.
9.  Improve error handling, source citations, and retrieval quality.

## 12. Current project summary

The project has progressed from basic document loading to the main
building blocks of a RAG system:

-   Document ingestion
-   Text chunking
-   Embedding generation
-   FAISS vector indexing and similarity search
-   Original chunk retrieval
-   Context construction
-   RAG prompt construction

The next major milestone is to connect the Day 17 prompt to the language
model and then integrate the complete RAG pipeline into the chatbot
application.

------------------------------------------------------------------------

**Maintainer:** Project learner\
**Project:** AI Chatbot with Retrieval-Augmented Generation (RAG)\
**Documentation status:** Updated through the Day 17 learning stage -->



# AI Chatbot with Retrieval-Augmented Generation (RAG)

## 1. Project Overview

The AI Chatbot with RAG is an intelligent document-based question-answering application developed using Python.

The chatbot allows users to ask questions and receive answers based on the information available in uploaded documents.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate context-aware answers using a Large Language Model (LLM).

The application also supports conversational history, long-term memory, and document retrieval optimization.

## 2. Project Objectives

- Build an intelligent AI-powered chatbot.
- Answer questions using uploaded documents.
- Implement a complete RAG pipeline.
- Improve retrieval accuracy using reranking.
- Maintain conversational context.
- Store and retrieve important user memories.
- Reduce unsupported or hallucinated answers.
- Provide an interactive interface using Streamlit.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| LangChain | LLM integration and document workflows |
| Sentence Transformers | Text embeddings |
| FAISS | Vector database and similarity search |
| CrossEncoder | Retrieved document reranking |
| Groq API | Large Language Model inference |
| PyPDF | PDF document loading |
| python-docx | DOCX document processing |
| NumPy | Numerical operations |
| Pickle | Chunk persistence |
| JSON | Long-term memory storage |
| python-dotenv | Environment configuration |

## 4. Main Features

### Document Processing
- Load TXT, PDF, and DOCX documents.
- Extract text from documents.
- Split large documents into smaller chunks.
- Maintain document metadata.

### Embedding Generation
- Convert document chunks into numerical vectors.
- Use Sentence Transformers.
- Generate embeddings for user questions.

### Vector Database
- Store document embeddings using FAISS.
- Search for relevant document chunks.
- Save and load the vector index.

### RAG Pipeline
- Accept user questions.
- Retrieve relevant document chunks.
- Rerank retrieved chunks.
- Build context from relevant information.
- Generate answers using the Groq LLM.

### Conversational Memory
- Maintain previous chat messages.
- Understand follow-up questions.
- Rewrite follow-up questions into standalone questions.
- Use recent conversation history.

### Long-Term Memory
- Store selected user information in JSON.
- Extract useful information from conversations.
- Add and update saved memories.
- Retrieve relevant memories when needed.
- Preserve saved information across application restarts.

### RAG Optimization
- Configure retrieval Top-K.
- Use FAISS similarity search.
- Apply CrossEncoder reranking.
- Improve the quality of retrieved context.

### Evaluation and Reliability
- Evaluate retrieval using precision, recall, and F1.
- Check answer relevance and faithfulness.
- Reduce hallucinations using context-based prompts.
- Implement error handling and logging.
- Test individual components and complete workflows.

## 5. Project Architecture

```text
User
 |
 v
Streamlit Interface
(app.py)
 |
 v
RAG Pipeline
(rag_pipeline.py)
 |
 +-----------------------+
 |                       |
 v                       v
Question Processing   Conversation Memory
 |                       |
 v                       v
Embeddings             Recent History
 |
 v
FAISS Retriever
 |
 v
CrossEncoder Reranker
 |
 v
Context Builder
 |
 v
RAG Prompt
 |
 v
Groq LLM
 |
 v
Final Answer
 |
 v
Streamlit Interface
```

## 6. Project Folder Structure

```text
AI_Chatbot_Project/
│
├── app.py
├── chatbot.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── backend/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── faiss_store.py
│   ├── retriever.py
│   ├── context_builder.py
│   ├── rag_prompt.py
│   ├── rag_pipeline.py
│   ├── chunk_store.py
│   ├── chat_history.py
│   ├── memory_manager.py
│   ├── long_term_memory.py
│   └── reranker.py
│
├── documents/
│   └── sample documents
│
├── vector_db/
│   ├── documents.index
│   └── chunks.pkl
│
├── long_term_memory.json
│
└── test files/
```

Note: This is the logical project structure based on the developed modules. Adjust filenames or folders if your actual project differs.

## 7. Installation

### Step 1: Clone or open the project

```bash
cd AI_Chatbot_Project
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the environment

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your real API key to a public repository.

## 8. Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 9. How the Chatbot Works

1. The user enters a question through Streamlit.
2. The RAG pipeline receives the question.
3. The question is converted into an embedding.
4. FAISS retrieves relevant document chunks.
5. CrossEncoder reranks the retrieved chunks.
6. The context builder prepares relevant information.
7. Conversation history and relevant saved memories are considered.
8. The RAG prompt is sent to the Groq LLM.
9. The LLM generates a context-based answer.
10. Streamlit displays the final response.

## 10. Testing

The project includes tests for individual modules and integrated workflows.

Examples of testing areas:

- Document loading.
- Text splitting.
- Embedding generation.
- FAISS storage and retrieval.
- RAG pipeline execution.
- Conversational question handling.
- Memory storage and retrieval.
- Memory extraction.
- CrossEncoder reranking.
- Answer generation.
- Streamlit application functionality.

## 11. Security

- Store API keys in environment variables.
- Never expose `.env` publicly.
- Exclude virtual environments from Git.
- Validate user inputs.
- Avoid logging private information.
- Use trusted files when loading serialized data such as pickle files.

## 12. Future Improvements

- Deploy the chatbot to a cloud platform.
- Support additional document formats.
- Add user authentication.
- Improve semantic memory retrieval.
- Add automated RAG evaluation.
- Improve document update and deletion workflows.
- Add source citations to generated answers.
- Improve response speed and scalability.

## 13. Conclusion

This project demonstrates the implementation of an AI-powered document question-answering chatbot using Retrieval-Augmented Generation.

It combines document processing, embeddings, vector search, reranking, conversational memory, long-term memory, and Large Language Model integration.

The project provides practical experience in Python, AI application development, information retrieval, and building end-to-end chatbot systems.

---

**Project Name:** AI Chatbot with RAG

**Primary Language:** Python

**User Interface:** Streamlit

**LLM Provider:** Groq

**Vector Database:** FAISS