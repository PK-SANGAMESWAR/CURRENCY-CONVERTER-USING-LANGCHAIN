import os
import requests
import json
from dotenv import load_dotenv
from typing import Annotated

from langchain_core.tools import tool, InjectedToolArg
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_ollama import OllamaLLM
from langchain_core.output_parsers.openai_tools import parse_tool_calls

# Load environment
load_dotenv()

API_URL = os.getenv("EXCHANGE_API_URL")

# ---------------------------------------------------------
# Tool 1: Get Conversion Factor
# ---------------------------------------------------------
@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
    """Fetch the conversion factor between two currencies."""
    url = f"{API_URL}/{base_currency}"
    data = requests.get(url).json()
    return data["rates"][target_currency]


# ---------------------------------------------------------
# Tool 2: Convert Currency
# ---------------------------------------------------------
@tool
def convert_currency(
    base_currency_value: int,
    conversion_rate: Annotated[float, InjectedToolArg]
) -> float:
    """Convert base currency using conversion rate."""
    return base_currency_value * conversion_rate


# Map tool names to functions
tools = {
    "get_conversion_factor": get_conversion_factor,
    "convert_currency": convert_currency,
}

# ---------------------------------------------------------
# LLM Setup (NEW SYSTEM)
# ---------------------------------------------------------
llm = OllamaLLM(model="llama3.2:3b").with_structured_output(tools)

# User message
messages = [
    HumanMessage(
        content="What is the conversion factor between USD and INR, and based on that convert 20 USD to INR?"
    )
]

# First LLM response (tool call)
ai_msg = llm.invoke(messages)
messages.append(ai_msg)

tool_calls = parse_tool_calls(ai_msg)

conversion_rate = None

# ---------------------------------------------------------
# Execute Tools
# ---------------------------------------------------------
for call in tool_calls:
    fn = tools[call["name"]]
    args = call["args"]

    # Inject conversion rate into second tool
    if call["name"] == "convert_currency":
        args["conversion_rate"] = conversion_rate

    result = fn.invoke(args)

    # Save rate for second tool
    if call["name"] == "get_conversion_factor":
        conversion_rate = float(result)

    messages.append(
        ToolMessage(content=str(result), name=call["name"])
    )

# ---------------------------------------------------------
# Final Answer
# ---------------------------------------------------------
final_msg = llm.invoke(messages)
print(final_msg.content)
