import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

# --- Output Formatting (JSON) ---
import json

def analyze_feedback_json(feedback):
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=200,
        temperature=0,
        system="You are a feedback analysis API. Always respond with valid JSON only. No markdown, no explanation.",
        messages=[{"role": "user", "content": f"""Analyze this hotel feedback and return JSON with these exact keys:
- sentiment: "positive", "negative", or "mixed"
- category: "room", "staff", "food", "billing", or "facilities"
- urgency: "low", "medium", or "high"
- summary: one sentence summary

Feedback: "{feedback}"
"""}]
    )
    return response.content[0].text

# Test with different feedbacks
feedbacks = [
    "The shower was broken and flooded the bathroom. Nobody came for 3 hours.",
    "Absolutely loved the rooftop bar, best cocktails in the city!",
    "Room was fine but I was charged for minibar items I never used."
]

for feedback in feedbacks:
    raw = analyze_feedback_json(feedback)
    print(f"Feedback: {feedback}")

    # Parse JSON so your code can use it
    try:
        data = json.loads(raw)
        print(f"  Sentiment: {data['sentiment']}")
        print(f"  Category: {data['category']}")
        print(f"  Urgency: {data['urgency']}")
        print(f"  Summary: {data['summary']}\n")
    except json.JSONDecodeError:
        print(f"  Failed to parse JSON: {raw}\n")