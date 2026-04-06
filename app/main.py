from fastapi import FastAPI
from pydantic import BaseModel

# Services
from services.data_service import load_data, get_relevant_examples
from services.prompt_builder import build_prompt

# Models
from models.hf_model import HFModel
from models.llama_model import LlamaModel
from models.gpt_model import GPTModel

# Utils
from utils.cleaner import clean_response

app = FastAPI()

# INIT DATA
df = load_data()

# INIT MODELS
hf_model = HFModel()
llama_model = LlamaModel()
gpt_model = GPTModel(api_key="YOUR_API_KEY")

# REQUEST
class Request(BaseModel):
    message: str
    model: str # hf / llama / gpt / auto


@app.get("/")
def home():
    return {"message": "API propre et fonctionnelle 🚀"}


@app.post("/generate")
def generate_text(request: Request):
    
    examples = get_relevant_examples(df, request.message, 3)

    prompt = build_prompt(request.message, examples)

    if request.model == "hf":
        result = hf_model.generate(prompt)

    elif request.model == "llama":
        result = llama_model.generate(prompt)

    elif request.model == "gpt":
        try:
            result = gpt_model.generate(prompt)
        except:
            return {"error": "Clé API GPT invalide ou absente"}

    elif request.model == "auto":

        responses = {}

         # HF
        try:
            responses["hf"] = hf_model.generate(prompt)
        except:
            responses["hf"] = ""

         # LLaMA
        try:
            responses["llama"] = llama_model.generate(prompt)
        except:
            responses["llama"] = ""

         # GPT
        try:
            responses["gpt"] = gpt_model.generate(prompt)
        except:
            responses["gpt"] = ""

         # Nettoyage
        for key in responses:
             responses[key] = clean_response(responses[key])

        best_model = None
        best_score = -1

        for model_name, text in responses.items():
            s = score_response(text)

            if s > best_score:
               best_score = s
               best_model = model_name

        return {
                "model_used": best_model,
                "response": responses[best_model],
                "all_responses": responses
        }

    else:
        return {"error": "Modèle non supporté"}

    return {"response": clean_response(result)}

def score_response(text):
    score = 0

    if len(text) > 20:
        score += 1

    if "désolé" in text.lower():
        score += 1

    if "?" not in text:
        score += 1

    return score
