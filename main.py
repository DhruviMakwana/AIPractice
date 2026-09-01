# from src.document_loader import (
from src.document_loder import load_documents
from src.chunker import chunk_text
from src.rag import RAG


def build_chunks():
    """
    Text chunking and loading into memory.
    :return:
    """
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


def main():
    print("Building knowledge base...\n")

    # Build text chunks from documents
    chunks = build_chunks()

    print(f"Created {len(chunks)} chunks\n")
    # Initialize RAG
    rag = RAG(chunks)

    while True:
        question = input("\nAsk a question (type 'exit' to quit): ")

        if question.lower() == "exit":
            break
        # Get answer from RAG
        result = rag.answer(question)

        print("\nAnswer:")
        print(result["answer"])

        print("\nSources:")

        for source in result["sources"]:
            print(
                f"- {source['document']['source']} "
                f"(score={source['score']:.3f})"
            )


if __name__ == "__main__":
    main()