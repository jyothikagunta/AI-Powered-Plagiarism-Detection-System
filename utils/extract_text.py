import os
from docx import Document


def extract_text(file):

    # Streamlit upload
    if hasattr(file, "name"):
        filename = file.name
    else:
        filename = file

    # TXT
    if filename.endswith(".txt"):

        if hasattr(file, "read"):
            return file.read().decode("utf-8")

        else:
            with open(file, "r", encoding="utf-8") as f:
                return f.read()

    # DOCX
    elif filename.endswith(".docx"):

        doc = Document(file)

        text = ""

        for para in doc.paragraphs:
            text += para.text + "\n"

        return text

    return ""