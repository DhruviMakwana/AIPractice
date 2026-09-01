from pathlib import Path


DOCUMENTS_PATH = Path("data/documents")


def load_documents():
    """
    :return:
    """
    documents = []

    for file_path in DOCUMENTS_PATH.glob("*.md"):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "text": text
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print(f"Loaded {len(documents)} documents")

    for document in documents:
        print("\nSource:", document["source"])
        print(document["text"][:200])