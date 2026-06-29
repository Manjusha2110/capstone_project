import os
import pickle
import faiss
import numpy as np
import google.generativeai as genai

from dotenv import load_dotenv
from src.embedding import create_embeddings

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

genai.configure(api_key=API_KEY)

# Use a model available to your account
model = genai.GenerativeModel("gemini-2.5-flash")


class ChatBot:

    def __init__(self):
        self.index = faiss.read_index("vectorstore/index.faiss")

        with open("vectorstore/chunks.pkl", "rb") as f:
            self.chunks = pickle.load(f)

    def ask(self, question):

        # Create embedding for the user's question
        question_embedding = create_embeddings([question])

        # Search top 3 similar chunks
        distances, indices = self.index.search(
            np.array(question_embedding, dtype=np.float32),
            3
        )

        context = ""
        sources = []

        for i in indices[0]:
            context += self.chunks[i]["text"] + "\n\n"
            sources.append(f"Page {self.chunks[i]['page']}")

        prompt = f"""
You are an Enterprise Financial Intelligence Assistant.

Answer ONLY using the context below.

If the answer is not available in the context, reply exactly:

I couldn't find that information in the uploaded document.

Context:
{context}

Question:
{question}
"""

        try:
            response = model.generate_content(prompt)

            if hasattr(response, "text") and response.text:
                return response.text, sources

            return "No response generated.", sources

        except Exception as e:
            return f"Gemini Error:\n{str(e)}", []