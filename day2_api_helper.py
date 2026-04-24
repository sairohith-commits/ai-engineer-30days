"""
Day 2 - Step 4: Reusable API Helper Function
A clean, production-style wrapper for the Claude API.
Like building a @Service class in Spring Boot.
"""

import requests
import os
from dotenv import load_dotenv

load_dotenv()

# --- Reusable Claude API Helper ---

def ask_claude(prompt, model="claude-sonnet-4-6", max_tokens=1024, system=None):
    """
    Send a prompt to Claude and get a response.
    
    Args:
        prompt: Your question or instruction (required)
        model: Which Claude model to use (default: claude-sonnet-4-6)
        max_tokens: Max response length (default: 1024)
        system: Optional system prompt to set Claude's behavior
    
    Returns:
        dict with 'text', 'model', 'input_tokens', 'output_tokens'
        None if request fails
    """
    url = "https://api.anthropic.com/v1/messages"
    
    headers = {
        "x-api-key": os.getenv("ANTHROPIC_API_KEY"),
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json"
    }
    
    body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}]
    }
    
    # Add system prompt if provided
    if system:
        body["system"] = system
    
    try:
        response = requests.post(url, headers=headers, json=body, timeout=(5, 120))
        response.raise_for_status()
        data = response.json()
        
        return {
            "text": data["content"][0]["text"],
            "model": data["model"],
            "input_tokens": data["usage"]["input_tokens"],
            "output_tokens": data["usage"]["output_tokens"]
        }
    
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e.response.status_code} - {e.response.text}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"💥 Request failed: {e}")
        return None


# --- Test it out ---

if __name__ == "__main__":
    
    # Test 1: Simple question
    print("=" * 50)
    print("Test 1: Simple Question")
    print("=" * 50)
    result = ask_claude("What is Python in one sentence?")
    if result:
        print(f"Response: {result['text']}")
        print(f"Tokens: {result['input_tokens']} in / {result['output_tokens']} out")
    
    # Test 2: With system prompt
    print("\n" + "=" * 50)
    print("Test 2: With System Prompt")
    print("=" * 50)
    result = ask_claude(
        prompt="What is Kubernetes?",
        system="You are a senior DevOps engineer. Explain concepts simply in 2 sentences."
    )
    if result:
        print(f"Response: {result['text']}")
    
    # Test 3: Using it for your Marriott work context
    print("\n" + "=" * 50)
    print("Test 3: Work Context (Spring Boot)")
    print("=" * 50)
    result = ask_claude(
        prompt="When should I use Spring Batch vs Kafka for data processing?",
        system="You are a Java architect. Give a brief comparison in 3 bullet points."
    )
    if result:
        print(f"Response: {result['text']}")