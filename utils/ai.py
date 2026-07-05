import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-2.5-flash"


def analyze_feedback(feedback):
    prompt = f"""
You are a UX Research Expert.

Analyze the following student feedback.

Feedback:
{feedback}

Provide your analysis in the following format:

## 1. Sentiment
- Positive / Neutral / Negative
- Explain briefly

## 2. UX Problems
- List the usability issues found

## 3. UX Recommendations
- Suggest improvements for each problem

## 4. Overall Summary
- Give a concise summary

Return the response in Markdown.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    return response.text