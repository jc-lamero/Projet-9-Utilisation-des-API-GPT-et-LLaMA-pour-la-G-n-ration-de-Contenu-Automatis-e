from transformers import pipeline

class HFModel:
    def __init__(self):
        self.generator = pipeline(
            "text-generation",
            model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
        )

    def generate(self, prompt: str):

        result = self.generator(
            prompt,
            max_new_tokens=60,
            do_sample=True,
            temperature=0.5,
            top_p=0.9,
            return_full_text=False
        )

        return result[0]["generated_text"]