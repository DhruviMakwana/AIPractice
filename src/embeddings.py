from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"


class EmbeddingModel:
    def __init__(self):
        print("Loading embedding model...")

        self.model = SentenceTransformer(MODEL_NAME)

    def encode(self, texts):
        """
        Text embedding.
        Returns numpy array of shape (len(texts), 384).
        :param texts:
        :return:
        """
        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )


if __name__ == "__main__":
    """
    Example usage of EmbeddingModel
    """
    embedding_model = EmbeddingModel()

    texts = [
        "Django is a Python web framework.",
        "Docker runs applications inside containers.",
        "Amazon EC2 provides virtual servers."
    ]

    vectors = embedding_model.encode(texts)

    print("Number of vectors:", len(vectors))
    print("Vector dimension:", vectors.shape[1])
    print("First vector:")
    print(vectors[0])