
import sys
from datetime import date

from dotenv import load_dotenv
from google import genai
from google.genai import types

from database import get_employee
from retrieval import search
from rules import check_leave, mentions_other_employee

load_dotenv()
client = genai.Client()

LLM_MODEL = "gemini-3.5-flash-lite"
AS_OF = date(2026, 12, 23)

INSTRUCTIONS = """You are an HR assistant for a fictional company.
Always call a tool before answering. Use only facts returned by the tools.
For the employee's own paid leave eligibility, call check_my_paid_leave and never change its result.
That tool only covers the employee_id in its result. If the question is about any other person, do not call it and reply exactly: NOT_ALLOWED
For policy questions, call search_policy. Cite the source like [P03, page 1].
If the tool results do not contain the answer, reply exactly: NOT_FOUND
Answer in the same language as the question, in at most 3 sentences."""


def ask(question, employee_id):
    tool_log = []

    if mentions_other_employee(question, employee_id):
        return {"answer": "NOT_ALLOWED", "tools": tool_log}

    def search_policy(english_query: str) -> dict:
        """Search HR policy documents.

        Args:
            english_query: The question rewritten as a short English search query.
        """
        hits = search(english_query)
        tool_log.append({
            "tool": "search_policy",
            "query": english_query,
            "found": [(h["source"], h["page"]) for h in hits]
        })
        return {"results": hits}

    def check_my_paid_leave() -> dict:
        """Check whether the current employee can take paid leave now."""
        employee = get_employee(employee_id)

        if employee is None:
            result = {"error": "Employee not found"}
        else:
            result = {
                "employee_id": employee_id,
                **check_leave(employee, AS_OF)
            }

        tool_log.append({
            "tool": "check_my_paid_leave",
            "result": result
        })
        return result

    chat = client.chats.create(
        model=LLM_MODEL,
        config=types.GenerateContentConfig(
            system_instruction=INSTRUCTIONS,
            tools=[search_policy, check_my_paid_leave],
        ),
    )

    response = chat.send_message(question)

    return {
        "answer": (response.text or "").strip(),
        "tools": tool_log
    }


if __name__ == "__main__":
    result = ask(sys.argv[2], sys.argv[1])
    print(result["answer"])

    for call in result["tools"]:
        print("TOOL:", call)
