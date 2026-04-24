import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load variables from .env file into the environment
load_dotenv()

# Read the API key
api_key = os.getenv("ANTHROPIC_API_KEY")

# Create the client (it automatically reads ANTHROPIC_API_KEY from environment)
client = Anthropic()


# --- Reading Files and Feeding to LLM ---
# --- Complete Error Handling (File + API) ---
def analyze_feedback_file(filepath):
    # Step 1: Read the file safely
    try:
        with open(filepath, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"ERROR: File '{filepath}' not found.")
        return None
    except PermissionError:
        print(f"ERROR: No permission to read '{filepath}'.")
        return None

    # Step 2: Check if file is empty
    if not content.strip():
        print("ERROR: File is empty.")
        return None

    # Step 3: Build prompt
    prompt = f"""Analyze these guest feedbacks and provide:
1. Overall sentiment (Positive/Negative/Mixed)
2. Top issue to address
3. One actionable recommendation

Feedbacks:
{content}"""

    # Step 4: Send to Claude with API error handling
    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text

    except anthropic.AuthenticationError:
        print("ERROR: Invalid API key. Check your .env file.")
        return None
    except anthropic.RateLimitError:
        print("ERROR: Too many requests. Try again later.")
        return None
    except anthropic.APIConnectionError:
        print("ERROR: Cannot reach the API. Check your internet.")
        return None
    except anthropic.BadRequestError as e:
        print(f"ERROR: Bad request - {e}")
        return None
    except Exception as e:
        print(f"ERROR: Unexpected - {e}")
        return None

# Test with valid file
print("\n--- Feedback Analysis ---")
result = analyze_feedback_file("sample_feedback.txt")
if result:
    print(result)

# Test with invalid file
print("\n--- Testing Error Handling ---")
analyze_feedback_file("nonexistent_file.txt")