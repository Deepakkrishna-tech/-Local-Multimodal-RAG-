import os, uuid
from qdrant_client import QdrantClient, models
from image_and_text_embedder import get_image_description

# Connect to the Qdrant Docker container
client = QdrantClient(url="http://localhost:6333")
COLLECTION = "local_mrag"

def run_pipeline():
    print("Initializing Qdrant...")
    # Nomic-embed-text uses 768 dimensions
    client.recreate_collection(
        collection_name=COLLECTION,
        vectors_config={
            "image_embedding": models.VectorParams(size=768, distance=models.Distance.COSINE),
            "text_embedding": models.VectorParams(size=768, distance=models.Distance.COSINE),
        }
    )

    img_path = "img.png"
    if not os.path.exists(img_path):
        print(f"Error: {img_path} not found. Please add an image to the folder.")
        return

    # Process
    desc, vector = get_image_description(img_path)
    
    # Store
    print("Storing in Qdrant...")
    client.upsert(
        collection_name=COLLECTION,
        points=[models.PointStruct(
            id=str(uuid.uuid4()),
            vector={"image_embedding": vector, "text_embedding": vector},
            payload={"description": desc}
        )]
    )
    print("\n--- SUCCESS ---")
    print(f"Stored Description: {desc[:100]}...")

if __name__ == "__main__":
    run_pipeline()