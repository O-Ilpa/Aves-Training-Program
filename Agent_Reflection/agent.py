
import pandas as pd

from analyzer import analyze_dataset
from evaluator import evaluate_analysis
from reviser import revise_analysis

MAX_ITERATIONS = 3

def run_agent(csv_path: str):
    df = pd.read_csv(csv_path)

    # Limit the preview sent to Gemini
    dataset_preview = df.head(30).to_csv(index=False)

    print("\n[1] Analyzing dataset...")
    current_review = analyze_dataset(df)

    if "error" in current_review:
        return {"error": current_review["error"]}

    print("[2] Evaluating findings...")
    for _ in range(0, MAX_ITERATIONS): 
      feedback = evaluate_analysis(dataset_preview, current_review)
      if feedback["passed"]:
        break
      

      print(f"[3.{_ + 1}] Revising report...")
      current_review = revise_analysis(
          dataset_preview,
          current_review,
          feedback
      )

    return {
        "final_review": current_review,
        "evaluation": feedback,
        "passed": feedback["passed"]
    }


if __name__ == "__main__":
    import json

    result = run_agent("data/sample.csv")
    print("\nFINAL RESULT:")
    print(json.dumps(result, indent=2))
