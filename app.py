import os
import streamlit as st
from src.vectordb import VectorDB
from src.loader import load_pdf
from src.splitter import split_documents
from src.chatbot import ChatBot

st.set_page_config(
    page_title="Enterprise Financial Intelligence Assistant",
    layout="wide"
)

st.title("📄 Enterprise Financial Intelligence Assistant")

# ----------------------------
# Conversation History
# ----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    os.makedirs(
        "documents",
        exist_ok=True
    )

    file_path = os.path.join(
        "documents",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ PDF Uploaded Successfully")

    if st.button("Process PDF"):

        pages = load_pdf(file_path)

        chunks = split_documents(pages)

        db = VectorDB()

        db.build(chunks)

        db.save()

        st.success("✅ PDF Processed Successfully")
        st.success("✅ Vector Database Created Successfully")

        st.write(f"📄 Total Pages : {len(pages)}")
        st.write(f"🧩 Total Chunks : {len(chunks)}")

        st.divider()

        st.subheader("First Chunk")

        st.write(chunks[0]["text"])

        st.divider()

# ==========================
# Chat Section
# ==========================

question = st.text_input("Ask a Question")

if question:

    bot = ChatBot()

    answer, sources = bot.ask(question)

    # Save conversation history
    st.session_state.history.append({
        "question": question,
        "answer": answer,
        "sources": sources
    })

    st.subheader("Answer")

    st.success(answer)

    st.subheader("Sources")

    for source in sources:
        st.write("📄", source)

# ==========================
# Conversation History
# ==========================

if len(st.session_state.history) > 0:

    st.divider()

    st.header("💬 Conversation History")

    for i, chat in enumerate(st.session_state.history, start=1):

        with st.expander(f"Conversation {i}", expanded=False):

            st.markdown("### ❓ Question")
            st.write(chat["question"])

            st.markdown("### ✅ Answer")
            st.write(chat["answer"])

            st.markdown("### 📚 Sources")

            for source in chat["sources"]:
                st.write(source)