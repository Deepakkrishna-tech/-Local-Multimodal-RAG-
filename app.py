import streamlit as st
from qdrant_client import QdrantClient, models
import uuid
import socket # Added to help find the brain
from src.image_and_text_embedder import get_image_description, get_text_embedding

# --- UI CONFIG: MINIMIZE SIDEBAR ---
st.set_page_config(page_title="Qwen3 RAG", layout="wide", initial_sidebar_state="collapsed")

# Setup Qdrant
client = QdrantClient(url="http://localhost:6333")
COLLECTION = "streamlit_mrag"

if not client.collection_exists(COLLECTION):
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config={"image_embedding": models.VectorParams(size=768, distance=models.Distance.COSINE)}
    )

st.title("🖼️ Multimodal RAG Vault")

# --- SECTION 1: UPLOAD ---
st.subheader("1. Ingest New Image")
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Selected Image", width=400) # Fixed width
    if st.button("Store in Vault"):
        with st.spinner("AI is thinking..."):
            try:
                desc, vector = get_image_description(uploaded_file.getvalue())
                client.upsert(
                    collection_name=COLLECTION,
                    points=[models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector={"image_embedding": vector},
                        payload={"description": desc}
                    )]
                )
                st.success("Successfully Stored!")
                st.info(f"AI Description: {desc}")
            except Exception as e:
                st.error(f"Brain Error: Is Ollama running with OLLAMA_HOST=0.0.0.0? \n\n {e}")

# --- SECTION 2: SEARCH ---
st.divider()
st.subheader("2. Search the Vault")
query = st.text_input("Find an image by description...")

if query:
    query_vector = get_text_embedding(query)
    results = client.query_points(COLLECTION, query=query_vector, using="image_embedding", limit=3)
    
    for hit in results.points:
        st.write(f"✅ Match (Score: {hit.score:.2f})")
        st.caption(hit.payload["description"])

# --- SIDEBAR (Minimized by default) ---
with st.sidebar:
    st.header("Settings")
    if st.button("🚨 Clear Vault"):
        client.delete_collection(COLLECTION)
        st.rerun()