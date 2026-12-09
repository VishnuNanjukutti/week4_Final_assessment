from pathlib import Path
import pymupdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / "documents" / "product_manual.pdf"

splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,
    chunk_overlap=50
)


def load_and_chunk_pdf():
    chunks = []

    with pymupdf.open(PDF_PATH) as document:
        print(f"Total PDF pages: {len(document)}")

        for page_number, page in enumerate(document, start=1):
            text = page.get_text().strip()

            if not text:
                continue

            page_chunks = splitter.split_text(text)

            for chunk_number, chunk in enumerate(page_chunks, start=1):
                chunks.append({
                    "id": f"page_{page_number}_chunk_{chunk_number}",
                    "text": chunk,
                    "metadata": {
                        "page": page_number,
                        "source": PDF_PATH.name
                    }
                })

    return chunks


if __name__ == "__main__":
    chunks = load_and_chunk_pdf()

    print(f"Total chunks: {len(chunks)}")

    if chunks:
        print("\nFirst chunk:")
        print(chunks[0]["text"])

        print("\nMetadata:")
        print(chunks[0]["metadata"])
    else:
        print("No extractable text found.")