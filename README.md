# 🤖 Assistant IA Multi-Modèles (GPT, LLaMA, Hugging Face)

## 📌 Description

Ce projet implémente un système de génération de contenu automatisé basé sur plusieurs modèles de langage (GPT, LLaMA, Hugging Face Transformers).

L'objectif est de construire un assistant de support client intelligent capable de générer des réponses pertinentes en fonction du contexte utilisateur, tout en comparant plusieurs modèles IA et en sélectionnant automatiquement la meilleure réponse.

---

## 🚀 Fonctionnalités

- 🔹 Génération de réponses via plusieurs modèles :
  - GPT (API OpenAI)
  - LLaMA (via Hugging Face)
  - TinyLlama (Transformers)

- 🔹 Mode intelligent `auto` :
  - Génère plusieurs réponses
  - Évalue leur qualité
  - Sélectionne la meilleure automatiquement

- 🔹 Intégration d’un dataset réel (Twitter Customer Support)
- 🔹 Construction dynamique de prompts (prompt engineering)
- 🔹 Interface interactive avec Streamlit
- 🔹 API REST avec FastAPI

---

## 🏗️ Architecture
app/
│
├── main.py
├── models/
├── services/
├── utils/
├── data/
└── ui.py


---

## 🧠 Technologies utilisées

- FastAPI
- Streamlit
- Hugging Face Transformers
- OpenAI API
- Python
- Docker

---

## ⚙️ Installation

```bash
git clone <repo>
cd app
pip install -r requirements.txt

## ▶️ Lancement
API : uvicorn main:app --reload
Interface : streamlit run ui.py

## 🐳 Docker
docker build -t ia-support-ui -f Dockerfile.ui .
docker build -t ia-support-api -f Dockerfile.api .

docker run -p 8501:8501 ia-support-ui
docker run -p 8000:8000 ia-support-api

## 📊Dataset
Twitter Customer Support Dataset
https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter

🎯 Objectifs pédagogiques
* Intégration d’API IA
* Prompt engineering
* Comparaison de modèles
* Déploiement d'applications IA
* Architecture backend propre