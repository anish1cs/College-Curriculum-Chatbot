import os
from dotenv import load_dotenv

from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

from langchain_groq import ChatGroq

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()


def load_chain(course):

    print(f"Loading vector database for {course}")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    if course == "bba":
        path = "data/vector_store_bba"

    elif course == "bca":
        path = "data/vector_store_bca"

    else:
        raise ValueError("Invalid course")

    db = FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = db.as_retriever(search_kwargs={"k": 10})

    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile",
        temperature=0
    )

    template = """
You are an academic curriculum assistant.

Answer ONLY using the syllabus documents.

If the information is not present in the documents say:
"This information is not available in the curriculum."

Context:
{context}

Question:
{question}

Answer:
"""

    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )


    # Debug: Print retrieved context for a sample query using retriever.invoke
    try:
        debug_docs = retriever.invoke("semester 1 syllabus")
        print("\n[DEBUG] Retrieved context for 'semester 1 syllabus':\n")
        if isinstance(debug_docs, list):
            for i, doc in enumerate(debug_docs, 1):
                print(f"Chunk {i}:\n{getattr(doc, 'page_content', str(doc))[:500]}\n---")
        else:
            print(str(debug_docs))
    except Exception as e:
        print(f"[DEBUG] Error retrieving context: {e}")

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt}
    )

    return qa_chain