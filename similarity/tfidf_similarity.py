from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_best_match(uploaded_sentence, database):
    """
    Finds the most similar sentence from the database.

    Parameters:
        uploaded_sentence (str): Sentence from uploaded document.
        database (list): List of dictionaries returned by load_database().

    Returns:
        dict: Best matching sentence with similarity score.
    """

    # Empty database check
    if len(database) == 0:
        return None

    # Extract only sentences from database
    database_sentences = []

    for item in database:
        database_sentences.append(item["sentence"])

    # Create list containing uploaded sentence + database sentences
    all_sentences = [uploaded_sentence] + database_sentences

    # Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(all_sentences)

    # Calculate cosine similarity
    similarities = cosine_similarity(
        vectors[0:1],
        vectors[1:]
    )[0]

    # Find best match
    best_index = similarities.argmax()
    best_score = similarities[best_index]

    # No meaningful match found
    if best_score == 0:
        return {
            "uploaded_sentence": uploaded_sentence,
            "matched_sentence": None,
            "source": None,
            "sentence_number": None,
            "similarity": 0.0
        }

    # Best matching sentence
    best_match = database[best_index]

    return {
        "uploaded_sentence": uploaded_sentence,
        "matched_sentence": best_match["sentence"],
        "source": best_match["source"],
        "sentence_number": best_match["sentence_number"],
        "similarity": round(float(best_score), 4)
    }