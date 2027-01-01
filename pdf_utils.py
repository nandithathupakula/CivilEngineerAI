import os
from pypdf import PdfReader


UPLOAD_FOLDER = "uploads"


def save_uploaded_file(uploaded_file):

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return path


def extract_pdf_text(pdf_path):

    reader = PdfReader(pdf_path)

    pages = []

    for i, page in enumerate(reader.pages):

        text = page.extract_text()

        if text:

            pages.append(
                {
                    "page": i + 1,
                    "text": text
                }
            )

    return pages