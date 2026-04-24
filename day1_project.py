import os
import json
from dotenv import load_dotenv
from anthropic import Anthropic
import anthropic

load_dotenv()
client = Anthropic()

# --- Part A: Read File + Analyze Each Feedback as JSON ---

def analyze_single_feedback(feedback):
    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=200,
            temperature=0,
            system="You are a hotel feedback analysis API. Always respond with valid JSON only. No markdown, no explanation, no code blocks.",
            messages=[{"role": "user", "content": f"""Classify this hotel feedback. Return JSON with these exact keys:
- sentiment: "positive", "negative", or "mixed"
- category: "room", "staff", "food", "billing", or "facilities"
- urgency: "low", "medium", or "high"
- summary: one sentence summary

Examples:
Feedback: "Pool was closed for renovation without notice" → {{"sentiment": "negative", "category": "facilities", "urgency": "medium", "summary": "Guest unhappy about unannounced pool closure"}}
Feedback: "The concierge helped us get last-minute dinner reservations" → {{"sentiment": "positive", "category": "staff", "urgency": "low", "summary": "Guest appreciated concierge assistance with dining"}}

Now classify:
Feedback: "{feedback}"
"""}]
        )
        return json.loads(response.content[0].text)

    except json.JSONDecodeError:
        print(f"  WARNING: Could not parse JSON for: {feedback[:50]}...")
        return None
    except anthropic.APIConnectionError:
        print("  ERROR: Cannot reach API.")
        return None
    except Exception as e:
        print(f"  ERROR: {e}")
        return None

def analyze_feedbacks_from_file(filepath):
    # Read file safely
    try:
        with open(filepath, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"ERROR: File '{filepath}' not found.")
        return []

    # Analyze each line
    results = []
    for line in lines:
        feedback = line.strip()
        if not feedback:
            continue
        print(f"Analyzing: {feedback[:60]}...")
        result = analyze_single_feedback(feedback)
        if result:
            result["original_feedback"] = feedback
            results.append(result)
    return results

# Run it
print("=== Guest Feedback Analyzer ===\n")
results = analyze_feedbacks_from_file("sample_feedback.txt")

print("\n=== Results ===\n")
for r in results:
    print(f"Feedback: {r['original_feedback']}")
    print(f"  Sentiment: {r['sentiment']} | Category: {r['category']} | Urgency: {r['urgency']}")
    print(f"  Summary: {r['summary']}\n")

# --- Part B: Summary Report with Chain-of-Thought ---

def generate_summary_report(results):
    # Convert results to a string for the prompt
    results_text = json.dumps(results, indent=2)

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=500,
            temperature=0,
            system="You are a hotel operations analyst at Marriott. Write concise, actionable reports.",
            messages=[{"role": "user", "content": f"""Here are today's guest feedback analysis results:

{results_text}

Think step by step:
1. Count feedbacks by sentiment
2. Identify the most common category
3. List all high urgency issues
4. Provide one top recommendation

Then write a brief summary report with these sections:
- Overview (total feedbacks, sentiment breakdown)
- High Priority Issues
- Top Recommendation
"""}]
        )
        return response.content[0].text

    except Exception as e:
        print(f"ERROR generating report: {e}")
        return None

# Generate and print the report
print("=== Summary Report ===\n")
report = generate_summary_report(results)
if report:
    print(report)

# --- Part C: Save Results to File ---

def save_results(results, report, output_file="feedback_report.txt"):
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("=" * 50 + "\n")
            f.write("GUEST FEEDBACK ANALYSIS REPORT\n")
            f.write("=" * 50 + "\n\n")

            # Write individual results
            f.write("--- Individual Feedback Analysis ---\n\n")
            for r in results:
                f.write(f"Feedback: {r['original_feedback']}\n")
                f.write(f"  Sentiment: {r['sentiment']}\n")
                f.write(f"  Category: {r['category']}\n")
                f.write(f"  Urgency: {r['urgency']}\n")
                f.write(f"  Summary: {r['summary']}\n\n")

            # Write summary report
            f.write("--- Summary Report ---\n\n")
            f.write(report)

            # Write JSON data for other systems
            f.write("\n\n--- Raw JSON (for system integration) ---\n\n")
            f.write(json.dumps(results, indent=2))

        print(f"\nReport saved to: {output_file}")

    except Exception as e:
        print(f"ERROR saving report: {e}")

# Save everything
save_results(results, report)