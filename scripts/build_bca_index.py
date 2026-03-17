import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

PDFS = [
    "data/raw/BCA-syllabus.pdf",
    "data/raw/BCA FINAL.pdf"
]

VECTOR_PATH = "data/vector_store_bca"

def main():

    docs = []

    for pdf in PDFS:
        loader = PyPDFLoader(pdf)
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.from_documents(chunks, embeddings)

    os.makedirs(VECTOR_PATH, exist_ok=True)

    db.save_local(VECTOR_PATH)

    print("BCA vector DB created")

if __name__ == "__main__":
    main()