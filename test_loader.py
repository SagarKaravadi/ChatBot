
# Original Data
# from backend.document_loader import load_document

# file_paths = [
#     "documents/Python_Notes.txt",
#     "documents/ML_Notes.txt",
#     "documents/Python_Notes.docx",
#     "documents/Python_Notes.pdf"
# ]

# for file_path in file_paths:

#     print("\n========================")

#     print("FILE:", file_path)

#     try:

#         documents = load_document(file_path)

#         print("Total pages/documents:", len(documents))

#         for document in documents:

#             print("\nCONTENT:")
#             print("Content:", document.page_content)

#             print("\nMETADATA:")
#             print(document.metadata)

#     except Exception as error:

#         print("Error:", error)


# 2nd-One
# from langchain_core.documents import Document

# # Create a Document object
# doc = Document(
#     page_content="Python is a programming language.",
#     metadata={
#         "source": "Python_Notes.txt",
#         "topic": "Python"
#     }
# )

# # Display the complete document
# print("COMPLETE DOCUMENT:")
# print(doc)

# # Display page content
# print("\nPAGE CONTENT:")
# print(doc.page_content)

# # Display metadata
# print("\nMETADATA:")
# print(doc.metadata)

# # Access individual metadata values
# print("\nSOURCE:")
# print(doc.metadata["source"])

# print("\nTOPIC:")
# print(doc.metadata["topic"])



from langchain_core.documents import Document

documents = [

    Document(
        page_content="Python is a programming language.",
        metadata={
            "source": "Python_Notes.txt",
            "topic": "Python"
        }
    ),

    Document(
        page_content="Machine Learning enables computers to learn from data.",
        metadata={
            "source": "ML_Notes.txt",
            "topic": "Machine Learning"
        }
    ),

    Document(
        page_content="Inheritance is an OOP concept.",
        metadata={
            "source": "OOP_Notes.docx",
            "topic": "OOP"
        }
    )

]

# Count documents
print("Total Documents:", len(documents))

# Display every document
for index, doc in enumerate(documents):

    print("\n----------------------")

    print("Document Number:", index + 1)

    print("Content:", doc.page_content)

    print("Metadata:", doc.metadata)

    print("Source:", doc.metadata["source"])
