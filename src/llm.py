from transformers import pipeline


class LocalLLM:
    """
    Local LLM for text generation.

    :param generator:
    :type generator:

    :return:
    :rtype:

    :raises:
    """
    def __init__(self):
        print("Loading language model...")

        self.generator = pipeline(
            "text-generation",
            model="Qwen/Qwen2.5-0.5B-Instruct"
        )

    def generate(self, prompt):
        result = self.generator(
            prompt,
            max_new_tokens=150,
            do_sample=False
        )

        generated_text = result[0]["generated_text"]

        # Remove the original prompt from the returned text
        if generated_text.startswith(prompt):
            generated_text = generated_text[len(prompt):]

        return generated_text.strip()