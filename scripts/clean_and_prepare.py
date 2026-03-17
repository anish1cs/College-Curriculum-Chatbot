import os
import re

from langchain_community.document_loaders import PyPDFLoader

RAW_FOLDER = "data/raw"
OUTPUT_FOLDER = "data/processed"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def clean_text(text: str):
    """
    Basic text cleaning
    """

    text = re.sub(r"\n+", " ", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"Page\s+\d+", "", text)

    return text.strip()


def detect_course(filename):
    """
    Detect course from filename
    """

    filename = filename.lower()

    if "bba" in filename:
        return "bba"

    if "bca" in filename:
        return "bca"

    return "unknown"


def process_pdf(pdf_path):

    print(f"Processing {pdf_path}")

    loader = PyPDFLoader(pdf_path)

    pages = loader.load()

    processed_pages = []

    course = detect_course(pdf_path)

    for page in pages:

        cleaned = clean_text(page.page_content)

        processed_pages.append(
            {
                "text": cleaned,
                "metadata": {
                    "course": course,
                    "source": os.path.basename(pdf_path),
                    "page": page.metadata.get("page", 0)
                }
            }
        )

    return processed_pages


def main():

    all_docs = []

    for file in os.listdir(RAW_FOLDER):

        if file.endswith(".pdf"):

            path = os.path.join(RAW_FOLDER, file)

            docs = process_pdf(path)

            all_docs.extend(docs)

    print(f"Total processed pages: {len(all_docs)}")

    # Save cleaned text (optional but useful)
    output_file = os.path.join(OUTPUT_FOLDER, "cleaned_documents.txt")

    with open(output_file, "w", encoding="utf-8") as f:

        for doc in all_docs:
            f.write(doc["text"] + "\n\n")

    print("Cleaned text saved at:", output_file)


if __name__ == "__main__":
    main()