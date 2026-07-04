from utils.load_database import load_database
from similarity.plagiarism_checker import check_plagiarism

database = load_database()

uploaded_sentences = [

    "Python is one of the most popular programming languages.",

    "Artificial Intelligence is transforming the healthcare industry.",

    "I love playing cricket during weekends."
]

report = check_plagiarism(uploaded_sentences, database)

print()

print("Overall Plagiarism:", report["overall_score"], "%")

print()

for item in report["results"]:

    print("------------------------------------")

    print("Uploaded :", item["uploaded_sentence"])

    print("Matched  :", item["matched_sentence"])

    print("Source   :", item["source"])

    print("Similarity :", item["similarity"], "%")

    print("Plagiarized :", item["plagiarized"])