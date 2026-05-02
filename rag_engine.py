import os
import fitz
import numpy as np
import faiss
from google import genai
from google.genai import types
from docx import Document
from pptx import Presentation
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Add it to .env locally or Streamlit Secrets on cloud.")
client = genai.Client(api_key=api_key)

# ─────────────────────────────────────────
# 1. EXTRACT TEXT FROM ANY FILE TYPE
# ─────────────────────────────────────────

def extract_text(file_bytes, filename):
    ext = filename.split(".")[-1].lower()

    if ext == "pdf":
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        return "\n".join(page.get_text() for page in doc)

    elif ext == "txt":
        return file_bytes.decode("utf-8", errors="ignore")

    elif ext == "docx":
        from io import BytesIO
        doc = Document(BytesIO(file_bytes))
        return "\n".join(para.text for para in doc.paragraphs)

    elif ext == "pptx":
        from io import BytesIO
        prs = Presentation(BytesIO(file_bytes))
        text = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text.append(shape.text)
        return "\n".join(text)

    else:
        return ""


# ─────────────────────────────────────────
# 2. SPLIT TEXT INTO CHUNKS
# ─────────────────────────────────────────

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


# ─────────────────────────────────────────
# 3. EMBED TEXT USING GEMINI
# ─────────────────────────────────────────

def embed_texts(texts):
    embeddings = []
    for text in texts:
        result = client.models.embed_content(
            model="gemini-embedding-001",
            contents=text,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
        )
        embeddings.append(result.embeddings[0].values)
    return np.array(embeddings, dtype="float32")


def embed_query(query):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=query,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY")
    )
    return np.array(result.embeddings[0].values, dtype="float32")


# ─────────────────────────────────────────
# 4. BUILD FAISS INDEX
# ─────────────────────────────────────────

def build_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index


# ─────────────────────────────────────────
# 5. SEARCH SIMILAR CHUNKS
# ─────────────────────────────────────────

def search(index, chunks, query, top_k=4):
    query_vec = embed_query(query).reshape(1, -1)
    _, indices = index.search(query_vec, top_k)
    return [chunks[i] for i in indices[0] if i < len(chunks)]


# ─────────────────────────────────────────
# 6. ASK GEMINI WITH CONTEXT
# ─────────────────────────────────────────

def ask_gemini(context_chunks, question):
    context = "\n\n".join(context_chunks)
    prompt = f"""You are a helpful study assistant. Answer the question based ONLY on the context below.
If the answer is not in the context, say "I couldn't find this in the uploaded document."

Context:
{context}

Question: {question}

Answer:"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


# ─────────────────────────────────────────
# 7. FULL PIPELINE — called from app.py
# ─────────────────────────────────────────

def process_file(file_bytes, filename):
    text = extract_text(file_bytes, filename)
    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
    index = build_index(embeddings)
    return chunks, index
