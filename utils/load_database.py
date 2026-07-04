import os

from utils.extract_text import extract_text
from preprocessing.clean_text import clean_text
from preprocessing.sentence_split import split_sentences

DATABASE_PATH = "database/documents"


def get_all_documents():
    """
    Returns all document paths from the database folder.
    """

    files = []

    for file in os.listdir(DATABASE_PATH):

        if file.endswith(".txt") or file.endswith(".docx"):
            files.append(os.path.join(DATABASE_PATH, file))

    return files


def load_database():
    """
    Loads every document, preprocesses it,
    and stores every sentence with its source.
    """

    database = []

    sentence_id = 1

    files = get_all_documents()

    for file in files:

        # Read document
        text = extract_text(file)

        # Clean text
        cleaned_text = clean_text(text)

        # Split into sentences
        sentences = split_sentences(cleaned_text)

        # Store every sentence
        for index, sentence in enumerate(sentences, start=1):

            database.append({
                "id": sentence_id,
                "source": os.path.basename(file),
                "sentence_number": index,
                "sentence": sentence
            })

            sentence_id += 1

    return database