import os
from google import genai
from google.genai import types

# Initialize the Gemini client using your API key
# Get a free key from Google AI Studio: https://aistudio.google.com/
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def run_study_agent(topic: str) -> str:
    """Runs an AI agent that structures a learning guide and quiz for any topic."""
    system_instruction = (
        "You are an expert AI Study Agent. When given a topic, output:\n"
        "1. A 3-sentence beginner summary.\n"
        "2. Three core concepts with brief explanations.\n"
        "3. Two short self-check questions with answers."
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Create a structured study guide for: {topic}",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.4,
        ),
    )
    return response.text

if __name__ == "__main__":
    user_topic = input("Enter a topic to study: ")
    print("\n--- Generating Study Guide ---\n")
    print(run_study_agent(user_topic))
