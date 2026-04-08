import streamlit as st

from components.loader import load_pdf
from components.splitter import split_docs
from components.embeddings import get_embeddings
from components.vectorstore import create_vectorstore
from components.retriever import get_retriever
from components.llm import get_llm
from components.chain import build_chain
from utils.helpers import save_uploaded_file

st.set_page_config(page_title="AI Doc Chatbot", layout="wide")

st.title("📄 AI Multi-Document Chatbot")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    with st.spinner("Processing documents..."):
        all_docs = []

        for file in uploaded_files:
            path = save_uploaded_file(file)
            docs = load_pdf(path)
            all_docs.extend(docs)

        if not all_docs:
            st.error("No documents loaded")
            st.stop()

        chunks = split_docs(all_docs)

        embeddings = get_embeddings()
        vectorstore = create_vectorstore(chunks, embeddings)

        retriever = get_retriever(vectorstore)
        llm = get_llm()

        qa_chain = build_chain(llm, retriever)

        st.session_state.qa_chain = qa_chain

    st.success("✅ Documents processed successfully!")

# Chat UI
if "qa_chain" in st.session_state:
    query = st.text_input("Ask your question:")

    if query:
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.qa_chain.invoke(query)
                st.write("### 🤖 Answer")
                st.write(response)
            except Exception as e:
                st.error(f"Error: {e}")