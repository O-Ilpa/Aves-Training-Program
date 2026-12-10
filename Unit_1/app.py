from smolagents import CodeAgent, HfApiModel, tool
import datetime
import os
from pathlib import Path
from dotenv import load_dotenv
from zoneinfo import ZoneInfo
import yaml
from tools.final_answer import FinalAnswerTool
from tools.my_first_tool import cm_to_meter

@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.
    Args:
        timezone: A string representing a valid timezone (e.g., 'America/New_York').
    """
    try:
        # Create timezone object
        tz = ZoneInfo(timezone)
        # Get current time in that timezone
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is: {local_time}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"


final_answer = FinalAnswerTool()

load_dotenv(Path(__file__).with_name(".env"))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in .env before starting the agent.")

model = HfApiModel(
    max_tokens=2096,
    temperature=0.5,
    model_id="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
    model=os.getenv("GEMINI_MODEL", "gemini-4-hydrogen"),
    token=api_key,
    custom_role_conversions=None,
)


with open("prompts.yaml", "r") as stream:
    prompt_templates = yaml.safe_load(stream)

agent = CodeAgent(
    model=model,
    tools=[final_answer, get_current_time_in_timezone, cm_to_meter],  ## add your tools here (don't remove final answer)
    max_steps=6,
    verbosity_level=1,
    grammar=None,
    planning_interval=None,
    name=None,
    description=None,
    prompt_templates=prompt_templates,
)


if __name__ == "__main__":
    question = input("Ask the agent: ").strip()
    if question:
        print(agent.run(question))
