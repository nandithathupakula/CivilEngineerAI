import streamlit as st
from utils import save_uploaded_file
from rag import create_vector_db
from rag import ask_question

st.set_page_config(
    page_title="Civil Engineering AI Assistant",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ Civil Engineering AI Assistant")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    pdf_path = save_uploaded_file(uploaded_file)

    with st.spinner("Creating AI Index..."):

        create_vector_db(pdf_path)

    st.success("PDF Indexed Successfully!")

    question = st.text_input(
        "Ask a question"
    )

    if question:

        with st.spinner("Thinking..."):

            answer, sources = ask_question(
                question
            )

        st.subheader("Answer")

        st.write(answer)

        st.subheader("Sources")

        for source in set(sources):
            st.write(source)