from tool_chat import chat_with_tools
from rag_assistant import ask_manual


def chat_assistant(question):
    tool_result = chat_with_tools(question)

    if tool_result["status"] != "success":
        raise RuntimeError("Tool processing failed")

    if tool_result["tools_used"]:
        return {
            "answer": tool_result["answer"],
            "mode": "tools",
            "sources": [],
            "tools_used": tool_result["tools_used"]
        }

    rag_result = ask_manual(question)

    return {
        "answer": rag_result["answer"],
        "mode": "rag",
        "sources": rag_result["sources"],
        "tools_used": []
    }