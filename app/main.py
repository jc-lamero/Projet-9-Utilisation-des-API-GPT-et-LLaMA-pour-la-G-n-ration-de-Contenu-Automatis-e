from fastapi import FastAPI
from pydantic import BaseModel

import locale
locale.getpreferredencoding = lambda: "UTF-8"

# Models
from models.hf_model import HFModel
from openai import OpenAI
from transformers import pipeline

app = FastAPI()

# INIT GPT
client = OpenAI(api_key="YOUR_API_KEY")

# INIT LLaMA (TinyLlama optimisé)
llama_pipeline = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)

# INIT HF MODEL
hf_model = HFModel()

# -------- CLEAN FUNCTION --------
def clean_response(text: str):
    if "Agent:" in text:
        text = text.split("Agent:")[-1]

    if "Réponse :" in text:
        text = text.split("Réponse :")[-1]

    return text.strip()


# -------- REQUEST --------
class Request(BaseModel):
    message: str
    model: str  # gpt / llama / hf


@app.get("/")
def home():
    return {"message": "API opérationnelle 🚀"}


# -------- ROUTE --------
@app.post("/generate")
def generate_text(request: Request):

    message = request.message

    # 🔥 CONTEXTE MÉTIER SIMPLE (anti-hallucination)
    if "remboursement" in message.lower():
        contexte = "Le client demande un remboursement."
    elif "retard" in message.lower():
        contexte = "Le client a un problème de livraison."
    elif "produit" in message.lower():
        contexte = "L'entreprise vend des services numériques."
    else:
        contexte = ""

    # 🔥 PROMPT PRO
    prompt = f"""
{contexte}

Tu es un agent de support client professionnel.

Contraintes STRICTES :
- Réponds en français
- Maximum 2 phrases
- Ne génère PAS de dialogue
- Ne répète PAS la question
- Ne JAMAIS inventer d'informations
- Si tu ne sais pas → demande une précision

Question client :
{message}

Réponse :
"""

    # -------- GPT --------
    if request.model == "gpt":
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "Tu es un agent SAV expert."},
                {"role": "user", "content": prompt}
            ]
        )
        return {"response": clean_response(response.choices[0].message.content)}

    # -------- LLaMA --------
    elif request.model == "llama":
        result = llama_pipeline(
            prompt,
            max_new_tokens=60,
            do_sample=True,
            temperature=0.6,
            top_p=0.9,
            return_full_text=False,
            eos_token_id=llama_pipeline.tokenizer.eos_token_id
        )

        return {"response": clean_response(result[0]["generated_text"])}

    # -------- HF --------
    elif request.model == "hf":
        return {"response": clean_response(hf_model.generate(prompt))}

    else:
        return {"error": "Modèle non supporté"}