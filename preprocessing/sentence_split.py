import nltk
from nltk.tokenize import sent_tokenize

# Download tokenizer (only first time)
nltk.download("punkt")

def split_sentences(text):
    return sent_tokenize(text)