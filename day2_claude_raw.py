import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Claude API endpoint
url = "https://api.anthropic.com/v1/messages"

# Headers — this is what the SDK sets automatically for you
headers = {
    "x-api-key": os.getenv("ANTHROPIC_API_KEY"),
    "anthropic-version": "2023-06-01",
    "Content-Type": "application/json"
}

# Request body — same structure as client.messages.create()
body = {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [
        {
            "role": "user",
            "content": "What is an API? Explain in 2 sentences."
        }
    ]
}

try:
    response = requests.post(url, headers=headers, json=body, timeout=(5, 120))
    response.raise_for_status()
    
    data = response.json()
    
    # The response text is inside: data["content"][0]["text"]
    print("✅ Claude's Response:")
    print(data["content"][0]["text"])
    print()
    
    # Let's also see the full response structure
    print("📦 Full Response Metadata:")
    print(f"  Model: {data['model']}")
    print(f"  Role: {data['role']}")
    print(f"  Stop Reason: {data['stop_reason']}")
    print(f"  Input Tokens: {data['usage']['input_tokens']}")
    print(f"  Output Tokens: {data['usage']['output_tokens']}")

except requests.exceptions.HTTPError as e:
    print(f"❌ HTTP Error: {e.response.status_code}")
    print(f"   Details: {e.response.text}")
except requests.exceptions.RequestException as e:
    print(f"💥 Request failed: {e}")