def build_prompt(message, examples):

    examples_text = ""

    for c, r in examples:
        examples_text += f"Client: {c}\nAgent: {r}\n\n"

    prompt = f"""
Tu es un agent de support client professionnel.

Voici des exemples réels :
{examples_text}

Ta mission :
Répondre de manière utile et concise.

Client : {message}

Réponse :
"""

    return prompt
