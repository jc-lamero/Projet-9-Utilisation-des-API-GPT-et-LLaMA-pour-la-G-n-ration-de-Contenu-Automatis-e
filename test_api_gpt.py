from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": "Tu es un agent de support client."},
        {"role": "user", "content": "Mon colis est en retard, que faire ?"}
    ]
)

print(response.choices[0].message.content)