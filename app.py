import sys
import os

# Add project root so local modules can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st

from ingest import load_file
from store import VectorStore
from llm import generate_response


# App title
st.title(
    "AI Knowledge Assistant with Ollama and FAISS",
    width="stretch",
    text_alignment="center",
)


# Load vector store once (avoid reloading on reruns)
@st.cache_resource
def get_store():
    return VectorStore()


store = get_store()

# PDF upload
file = st.file_uploader("Upload PDF", type=["pdf"])

# Session state initialization
if "doc_ready" not in st.session_state:
    st.session_state.doc_ready = False

if "messages" not in st.session_state:
    st.session_state.messages = []


# Document ingestion pipeline
if file:
    file_name = "data/temp.pdf"

    # Save uploaded file locally
    with open(file_name, "wb") as f:
        f.write(file.read())

    # Process document into chunks and store embeddings
    if st.button("Process document"):
        text = load_file(file_name)
        # Chunk + embed + store in FAISS
        chunks = store.chunk_text(text)
        store.add_chunks(chunks)
        st.success("Document processed successfully")
        st.session_state.doc_ready = True


# Chat UI (scrollable history)
chat_container = st.container(height=500)

with chat_container:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


# Question answering pipeline
if st.session_state.doc_ready:
    question = st.chat_input("Ask a question about the document")

    if question:

        # Save user message
        st.session_state.messages.append({"role": "user", "content": question})

        with chat_container:
            with st.chat_message("user"):
                st.markdown(question)

        # Retrieve relevant chunks from FAISS
        results = store.search(question, top_k=3)

        # Combine retrieved context
        context = "\n\n".join(results)

        with chat_container:
            with st.chat_message("assistant"):

                # Stream LLM response using context
                full_response = st.write_stream(generate_response(question, context))

                # Save assistant response
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )

                # Debug view of retrieved chunks
                with st.expander("Retrieved context"):
                    st.write(context)
