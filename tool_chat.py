import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from tools import TOOLS, execute_tool

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASE_URL"),
    timeout=60.0,
    max_retries=2
)

MODEL = os.getenv("OPENROUTER_MODEL")

SYSTEM_PROMPT = """
You are a software company support assistant.

Use the available tools to retrieve customer and order details.

Rules:
- Call all necessary tools when a question requires multiple tools.
- Never invent customer details or order information.
- Use only the information returned by the tools.
- If a customer or order is not found, clearly explain that.
- If the question cannot be answered using the tools,
  return "I don't know."
- Keep answers clear and concise.
"""


def chat_with_tools(question):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question}
    ]

    tools_used = []

    try:
        for _ in range(5):
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto"
            )

            message = response.choices[0].message

            if not message.tool_calls:
                return {
                    "status": "success",
                    "answer": message.content or "I don't know.",
                    "tools_used": tools_used
                }

            messages.append(message)

            for tool_call in message.tool_calls:
                name = tool_call.function.name

                try:
                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    result = execute_tool(name, arguments)

                except (json.JSONDecodeError, TypeError):
                    arguments = {}

                    result = {
                        "status": "error",
                        "message": "Invalid tool arguments"
                    }

                print(f"Tool: {name}({arguments})")
                print(f"Tool result: {json.dumps(result)}")

                tools_used.append({
                    "name": name,
                    "arguments": arguments,
                    "result": result
                })

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                })

        return {
            "status": "failed",
            "answer": "Maximum tool calling rounds reached.",
            "tools_used": tools_used
        }

    except Exception as error:
        return {
            "status": "failed",
            "answer": f"Request failed: {type(error).__name__}",
            "tools_used": tools_used
        }


if __name__ == "__main__":
    question = (
        "Which plan is customer 2 on "
        "and where is order 1042?"
    )

    print(f"Question: {question}")

    result = chat_with_tools(question)

    print("\nFinal result:")
    print(json.dumps(result, indent=4))