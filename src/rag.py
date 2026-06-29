from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from src.loader import load_documents
from src.embedding import get_embedding_model
def create_vector_store():
    documents = load_documents()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    embeddings = get_embedding_model()

    vector_store = FAISS.from_documents(chunks, embeddings)

    vector_store.save_local("vectorstore")

    return vector_store