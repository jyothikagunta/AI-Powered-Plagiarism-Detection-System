from similarity.tfidf_similarity import find_best_match

SIMILARITY_THRESHOLD = 0.80


def check_plagiarism(sentences, database):

    results = []

    plagiarized_sentences = 0

    for sentence in sentences:

        match = find_best_match(sentence, database)

        if match["similarity"] >= SIMILARITY_THRESHOLD:
            plagiarized = True
            plagiarized_sentences += 1
        else:
            plagiarized = False

        results.append({
            "uploaded_sentence": sentence,

            "matched_sentence":
                match["matched_sentence"]
                if match["matched_sentence"]
                else "No matching source found",

            "source":
                match["source"]
                if match["source"]
                else "-",

            "similarity": round(match["similarity"] * 100, 2),

            "plagiarized": plagiarized
        })

    overall_score = 0

    if len(sentences) > 0:
        overall_score = round(
            (plagiarized_sentences / len(sentences)) * 100,
            2
        )

    return {
        "overall_score": overall_score,
        "results": results
    }