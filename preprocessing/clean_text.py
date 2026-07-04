import re

def clean_text(text):

    # lowercase
    text = text.lower()

    # remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()