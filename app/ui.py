import streamlit as st
import requests

st.set_page_config(
    page_title="Assistant IA",
    page_icon="🤖",
    layout="centered"
)

# STYLE
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    </style>
""", unsafe_allow_html=True)

# HEADER
st.title("🤖 Assistant Support Client IA")
st.markdown("Pose une question et laisse l'IA répondre intelligemment.")

# INPUT
message = st.text_area("💬Entrez votre Message client :", height=100)

# Choix du modèle
model = st.selectbox(
    "Choisissez un modèle :",
    ["hf", "llama", "gpt", "auto"]
)

# Bouton
if st.button("Générer une réponse"):

    if message:
       with st.spinner("⏳ Génération en cours..."):
        response = requests.post(
            "http://host.docker.internal:8000/generate",
            # "https:///generate",
            # "http://127.0.0.1:8000/generate",
            json={
                "message": message,
                "model": model
            }
        )

        if response.status_code == 200:
            data = response.json()

            # Debug optionnel
            with st.expander("🔎 Voir la réponse brute API"):
                st.json(data)

            # CAS AUTO (intelligent)
            if model == "auto":

                st.subheader("🤖 Réponse sélectionnée automatiquement")

                if "model_used" in data:
                    st.write("Modèle choisi :", data["model_used"])

                if "response" in data:
                    st.success(data["response"])

                # Voir toutes les réponses
                if "all_responses" in data:
                    with st.expander("🧠 Voir toutes les réponses des modèles"):
                        for model_name, text in data["all_responses"].items():
                            st.write(f"**{model_name.upper()}** : {text}")

            # CAS NORMAL (hf / llama / gpt)
            else:
                if "response" in data:
                    st.success(data["response"])
                elif "generated_text" in data:
                    st.success(data["generated_text"])
                elif "answer" in data:
                    st.success(data["answer"])
                else:
                    st.warning("Clé inconnue dans la réponse API.")

        else:
            st.error("Erreur API")

    else:
        st.warning("Veuillez entrer un message")