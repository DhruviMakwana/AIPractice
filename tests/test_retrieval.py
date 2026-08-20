from src.chunker import chunk_text
from src.document_loder import load_documents

from src.retriever import Retriever

def build_chunks():
    documents = load_documents()

    chunks = []

    for document in documents:
        document_chunks = chunk_text(
            document["text"]
        )

        for chunk in document_chunks:
            chunks.append({
                "source": document["source"],
                "text": chunk
            })

    return chunks


if __name__ == "__main__":
    chunks = build_chunks()

    print(f"Created {len(chunks)} chunks")

    retriever = Retriever(chunks)

    question = "What is Django middleware?"

    results = retriever.search(
        question,
        top_k=3
    )

    print("\nQuestion:")
    print(question)

    print("\nRetrieved chunks:")

    for result in results:
        print("\n--------------------")
        print("Source:", result["document"]["source"])
        print("Score:", result["score"])
        print("Text:", result["document"]["text"])