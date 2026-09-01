from src.retriever import Retriever
from src.llm import LocalLLM

class RAG:
    """
    Retrieves relevant context from a knowledge base and generates an answer.
    """
    def __init__(self, chunks):
        """
        :param chunks:
        """
        self.retriever = Retriever(chunks)
        self.llm = LocalLLM()

    def answer(self, question, top_k=3):
        """
        :param question:
        :param top_k:
        :return:
        """
        results = self.retriever.search(
            question,
            top_k
        )

        context_parts = []

        for result in results:
            context_parts.append(
                result["document"]["text"]
            )

        context = "\n\n".join(context_parts)

        prompt = f"""
        You are a helpful technical assistant.
        
        Answer the question using only the provided context.
        
        If the answer is not present in the context,
        say: "I don't have enough information in the documents."
        
        Context:
        {context}
        
        Question:
        {question}
        
        Answer:
        """

        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "sources": results
        }