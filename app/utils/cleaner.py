def clean_response(text: str):

    stop_words = ["Client :", "Client:", "User:", "Question :"]

    for stop_word in stop_words:
        if stop_word in text:
            text = text.split(stop_word)[0]

    return text.strip()