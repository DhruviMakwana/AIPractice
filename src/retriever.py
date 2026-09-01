from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore


class Retriever:
    def __init__(self, chunks):
        """
        :param chunks:
        """
        self.embedding_model = EmbeddingModel()

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_model.encode(texts)

        dimension = embeddings.shape[1]

        self.vector_store = VectorStore(dimension)

        self.vector_store.add(
            embeddings,
            chunks
        )

    def search(self, query, top_k=3):
        """
        :param query:
        :param top_k:
        :return:
        """
        query_embedding = self.embedding_model.encode(
            [query]
        )[0]

        return self.vector_store.search(
            query_embedding,
            top_k
        )