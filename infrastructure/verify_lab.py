import requests
import json

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def test_connection():
    print(f"[*] Connecting to Ollama at {OLLAMA_URL}...")
    
    # 1. Simple Payload mimicking a user prompt
    payload = {
        "model": MODEL,
        "prompt": "Explain why input validation is important for AI security in one sentence.",
        "stream": False
    }

    try:
        # 2. Send POST request to the container
        response = requests.post(OLLAMA_URL, json=payload)
        
        # 3. Check status
        if response.status_code == 200:
            data = response.json()
            print(f"\n[+] SUCCESS: Connection Established!")
            print(f"[+] Model Response:\n{data['response']}")
        else:
            print(f"[-] ERROR: Received status code {response.status_code}")
            print(f"[-] Details: {response.text}")

    except requests.exceptions.ConnectionError:
        print("[-] FAILED: Could not connect to localhost:11434.")
        print("    Check: Is your Docker container running?")

if __name__ == "__main__":
    test_connection()