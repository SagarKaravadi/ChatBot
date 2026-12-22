
# from langchain_text_splitters import RecursiveCharacterTextSplitter


# def split_documents(documents):

#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size=100,
#         chunk_overlap=10
#     )

#     chunks = text_splitter.split_documents(documents)

#     return chunks




from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
):

    text_splitter = RecursiveCharacterTextSplitter(

        chunk_size=chunk_size,

        chunk_overlap=chunk_overlap,

        length_function=len,

        add_start_index=True

    )

    chunks = text_splitter.split_documents(documents)

    return chunks

