
import json
import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def evaluate_analysis(dataset_preview: str, current_review: str) -> dict:
    prompt = f"""
You are an independent data quality evaluator.

Review the Python analyzer's findings against the dataset.

Dataset:
{dataset_preview}

Current review:
{current_review}

Identify:
1. Incorrect findings.
2. Overlooked data quality issues.
3. Why each issue matters.
4. Specific corrections.

Only report issues supported by the data.

Return JSON with:
- passed: boolean
- issues: list of strings
- missed_issues: list of strings
- recommendations: list of strings
- feedback: string
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)
