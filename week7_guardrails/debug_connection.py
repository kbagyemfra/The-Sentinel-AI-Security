from langchain_openai import ChatOpenAI
import os

print("[*] Testing Direct Connection to Ollama via LangChain...")

try:
    # This is exactly how NeMo connects under the hood
    llm = ChatOpenAI(
        model="llama3",
        api_key="ollama",
        base_url="http://localhost:11434/v1",
        temperature=0.1
    )

    print("[*] Sending 'Hello'...")
    response = llm.invoke("Hello")
    
    print("\n[RESULT]:")
    print(f"Content: '{response.content}'")
    
    if response.content:
        print("✅ Connection is GOOD.")
    else:
        print("❌ Connection returned EMPTY string.")

except Exception as e:
    print(f"❌ Connection FAILED: {e}")