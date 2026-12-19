
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy

from schemas import IncidentReport
from prompts import SYSTEM_PROMPT
from tools import (
    list_log_files,
    read_logs,
    detect_errors,
    identify_recurring_errors
)
load_dotenv(".env", override=True)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.environ["GOOGLE_API_KEY"]
)

# Register investigation tools
tools = [
    list_log_files,
    read_logs,
    detect_errors,
    identify_recurring_errors
]

# Create the AI agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    response_format=ToolStrategy(IncidentReport)
)


def investigate_incident(incident: str):

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": incident
                }
            ]
        },
        config={"recursion_limit": 20}
    )

    # Display the tools used during investigation
    print("\nINVESTIGATION ACTIVITY")

    for message in result["messages"]:
        for call in getattr(message, "tool_calls", []):
            print("Tool called:", call["name"])

    report = result["structured_response"]
    report.requires_human_review = True

    return report
