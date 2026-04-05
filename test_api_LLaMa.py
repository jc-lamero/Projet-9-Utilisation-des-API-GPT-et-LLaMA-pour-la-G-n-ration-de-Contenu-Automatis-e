from transformers import pipeline

generator = pipeline("text-generation", model="meta-llama/Llama-2-7b-chat-hf")

response = generator("Client: Mon colis est en retard\nAgent:", max_length=100)

print(response[0]["generated_text"])