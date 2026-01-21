import base64
import requests
import subprocess

# --- AUTOMATICALLY FIND WINDOWS HOST IP ---
try:
    # This command asks WSL: "What is the IP of my Windows host?"
    cmd = "ip route show | grep default | awk '{print $3}'"
    WINDOWS_IP = subprocess.check_output(cmd, shell=True).decode().strip()
    OLLAMA_URL = f"http://{WINDOWS_IP}:11434/api"
except:
    # Fallback if the command fails
    OLLAMA_URL = "http://localhost:11434/api"

def image_to_base64(image_bytes):
    return base64.b64encode(image_bytes).decode('utf-8')

def get_image_description(image_bytes):
    img_b64 = image_to_base64(image_bytes)
    
    payload = {
        "model": "qwen3-vl:2b",
        "messages": [{
            "role": "user", 
            "content": "Describe this image in detail.", 
            "images": [img_b64]
        }],
        "stream": False
    }
    
    # We use the dynamic OLLAMA_URL here
    response = requests.post(f"{OLLAMA_URL}/chat", json=payload)
    response.raise_for_status() 
    description = response.json()['message']['content']
    
    text_embedding = get_text_embedding(description)
    return description, text_embedding

def get_text_embedding(text: str):
    payload = {"model": "nomic-embed-text", "prompt": text}
    res = requests.post(f"{OLLAMA_URL}/embeddings", json=payload)
    res.raise_for_status()
    return res.json()['embedding']