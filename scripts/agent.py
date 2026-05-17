from dotenv import load_dotenv
from google import genai
from tools import TOOL_REGISTRY

import os
import json

# -----------------------------
# Load ENV
# -----------------------------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

# -----------------------------
# Tool Descriptions
# -----------------------------
TOOLS_DESCRIPTION = """
Available tools:

1. get_customer_360
   -> Returns full customer context:
      tickets, usage, NPS, meetings, account details

2. get_at_risk_accounts
   -> Returns accounts likely to churn
"""

# -----------------------------
# Chat Memory
# -----------------------------
conversation_history = []

# -----------------------------
# Run Tool
# -----------------------------
def run_tool(tool_name, account_name=None):

    if tool_name not in TOOL_REGISTRY:
        return {"error": "Unknown tool"}

    if account_name:
        return TOOL_REGISTRY[tool_name](account_name)

    return TOOL_REGISTRY[tool_name]()

# -----------------------------
# Ask Agent
# -----------------------------
def ask_agent(user_query):

    history_text = "\n".join(conversation_history[-6:])

    routing_prompt = f"""
You are a Customer Success AI Agent.

Conversation History:
{history_text}

User Query:
{user_query}

Available Tools:
{TOOLS_DESCRIPTION}

Tasks:
1. Decide if this is:
   - single-account
   - portfolio-level

2. If single-account:
   use get_customer_360

3. If portfolio-level:
   use get_at_risk_accounts

Return ONLY valid JSON.

Examples:

{{
  "tool_name": "get_customer_360",
  "account_name": "Acme Corp"
}}

OR

{{
  "tool_name": "get_at_risk_accounts"
}}
"""

    # -----------------------------
    # Tool Selection
    # -----------------------------
    tool_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=routing_prompt
    )

    clean_text = tool_response.text.strip()
    clean_text = clean_text.replace("```json", "")
    clean_text = clean_text.replace("```", "")
    clean_text = clean_text.strip()

    print("\nRouting Decision: Please Wait...\n")
    print(clean_text)

    tool_json = json.loads(clean_text)

    tool_name = tool_json["tool_name"]
    account_name = tool_json.get("account_name")

    # -----------------------------
    # Run Tool
    # -----------------------------
    tool_result = run_tool(tool_name, account_name)

    # -----------------------------
    # Final Reasoning
    # -----------------------------
    final_prompt = f"""
You are an expert Customer Success AI Copilot.

Conversation History:
{history_text}

User Question:
{user_query}

Tool Used:
{tool_name}

Tool Output:
{json.dumps(tool_result, indent=2)}

Instructions:
- Answer naturally
- Be analytical
- Mention risks
- Mention customer sentiment
- Mention business impact
- Recommend actions
- Use bullet points when helpful
"""

    final_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=final_prompt
    )

    # Save memory
    conversation_history.append(f"User: {user_query}")
    conversation_history.append(f"Assistant: {final_response.text}")

    return final_response.text

# -----------------------------
# Chat Loop
# -----------------------------
print("\n===== CUSTOMER SUCCESS AI COPILOT =====\n")
print("Type 'exit' anytime to quit.\n")

while True:

    query = input("You: ")

    if query.lower() == "exit":
        break

    try:

        answer = ask_agent(query)

        print("\nAI:\n")
        print(answer)
        print("\n" + "="*60 + "\n")

    except Exception as e:

        print("\nAgent Error:")
        print(str(e))