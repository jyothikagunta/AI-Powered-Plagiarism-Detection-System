import streamlit as st

from utils.extract_text import extract_text
from utils.load_database import load_database
from preprocessing.clean_text import clean_text
from preprocessing.sentence_split import split_sentences
from similarity.plagiarism_checker import check_plagiarism

st.set_page_config(
    page_title="AI Plagiarism Detector",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI-Powered Plagiarism Detection System")
st.write("Upload a document to begin plagiarism analysis.")

uploaded_file = st.file_uploader(
    "Choose a file",
    type=["pdf", "docx", "txt"]
)

if uploaded_file is not None:

    st.success("✅ File uploaded successfully!")

    st.write("### File Details")
    st.write(f"**Name:** {uploaded_file.name}")
    st.write(f"**Type:** {uploaded_file.type}")
    st.write(f"**Size:** {uploaded_file.size / 1024:.2f} KB")

    # Extract Text
    text = extract_text(uploaded_file)
    st.write("Length of extracted text:", len(text))

    st.subheader("📄 Extracted Text")

    st.text_area(
        "Original Document",
        text,
        height=200
    )

    # Clean Text
    cleaned_text = clean_text(text)

    st.subheader("🧹 Cleaned Text")

    st.text_area(
        "Cleaned Document",
        cleaned_text,
        height=200
    )

    # Split Sentences
    sentences = split_sentences(cleaned_text)

    st.subheader("📑 Sentences")
    st.write(f"**Total Sentences:** {len(sentences)}")

    # Load Local Database
    database = load_database()

    # Check Plagiarism
    report = check_plagiarism(sentences, database)

    st.divider()

    st.header("📊 Plagiarism Report")

    st.metric(
        label="Overall Plagiarism",
        value=f"{report['overall_score']}%"
    )

    st.progress(report["overall_score"] / 100)

    st.divider()

    for index, item in enumerate(report["results"], start=1):

        with st.container():

            st.subheader(f"Sentence {index}")

            st.write("**Uploaded Sentence**")
            st.info(item["uploaded_sentence"])

            st.write("**Best Match**")
            st.write(item["matched_sentence"])

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Similarity",
                    f"{item['similarity']}%"
                )

            with col2:
                st.write("**Source**")
                st.write(item["source"])

            with col3:
                st.write("**Status**")

                if item["plagiarized"]:
                    st.error("🚨 Plagiarized")
                else:
                    st.success("✅ Original")

            st.divider()