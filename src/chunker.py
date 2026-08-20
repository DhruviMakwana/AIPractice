def chunk_text(text, chunk_size=80, overlap=20):
    words = text.split()

    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    text = """
    Django is a Python web framework.
    Django ORM allows developers to interact with databases.
    Django middleware processes requests and responses.
    Django REST Framework is used to build APIs.
    """

    chunks = chunk_text(text)

    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index + 1}:")
        print(chunk)