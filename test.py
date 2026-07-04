from utils.load_database import load_database
from similarity.tfidf_similarity import find_best_match

database = load_database()

sentence = "Python is one of the most popular programming languages."

result = find_best_match(sentence, database)

print(result)