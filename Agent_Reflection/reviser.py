
import json
import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def revise_analysis(dataset_preview: str, analysis: dict, feedback: dict) -> dict:
    prompt = f"""
Look bro, you are a data quality analyst.

Review the original analysis and evaluator feedback.

Original analysis:
{json.dumps(analysis, indent=2)}

Evaluator feedback:
{json.dumps(feedback, indent=2)}

Original dataset:
{dataset_preview}

Produce a corrected analysis report.

Do not invent data or claim issues were fixed without evidence.

Return JSON with:

  "summary": "string",
  "confirmed_issues": [],
  "corrections_made": [],
  "remaining_uncertainties": []

"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)
