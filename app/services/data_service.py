import pandas as pd

def load_data(path="data/twcs.csv"):
    return pd.read_csv(path)

def get_relevant_examples(df, message, n=3):

    message = message.lower()

    if "remboursement" in message:
        keyword = "refund"
    elif "retard" in message or "livraison" in message:
        keyword = "delay"
    elif "produit" in message:
        keyword = "product"
    else:
        keyword = None

    examples = []

    for i in range(len(df) - 1):
        try:
            client = str(df.iloc[i]['text']).lower()
            response = str(df.iloc[i+1]['text'])

            if keyword and keyword in client:
                examples.append((client, response))

            if len(examples) >= n:
                break

        except:
            continue

    return examples