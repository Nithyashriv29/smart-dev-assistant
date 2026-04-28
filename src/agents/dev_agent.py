import re
from rag.retriever import retrieve_docs
from llm import call_llm

# ❌ REMOVE local tools
# from tools.code_executor import run_code
# from tools.error_analyzer import analyze_error
# from tools.code_fixer import fix_code

# ✅ USE MCP CLIENT
from mcp.client import call_tool


def handle_query(query):
    q = query.lower()

    # -------------------------------
    # 🚨 Prevent multi-question confusion
    # -------------------------------
    if query.count("?") > 1:
        return "Please ask one question at a time."

    # -------------------------------
    # STEP 0: Rule-based override
    # -------------------------------
    if "what is loop" in q:
        return """A loop repeats code multiple times.

Example:
for i in range(5):
    print(i)"""

    if "what is list" in q:
        return """A list stores multiple items in order.

Example:
nums = [1, 2, 3]"""

    # -------------------------------
    # 🔥 MCP TOOL ROUTING (FAST PATH)
    # -------------------------------

    # ✅ 1. Run code (MCP)
    if any(k in q for k in ["run this code", "execute", "run code"]):
        code = query.split(":", 1)[-1].strip() if ":" in query else ""
        if not code:
            return "Please provide code to execute."

        res = call_tool("run_code", {"code": code})
        return extract_result(res)

    # ✅ 2. Fix code (MCP)
    if any(k in q for k in ["fix this code", "correct this code", "debug this code"]):
        code = query.split(":", 1)[-1].strip() if ":" in query else query

        res = call_tool("fix_code", {"code": code})
        return extract_result(res)

    # ✅ 3. Bug detection (LLM)
    if "find bug" in q or "what is wrong" in q:
        prompt = f"""
You are a Python code reviewer.

Give:
1. Problem
2. Fix
3. Corrected code

Code:
{query}
"""
        return clean_output(call_llm(prompt))

    # ✅ 4. Error handling (MCP)
    if (
        any(e in q for e in ["error", "exception", "traceback", "not defined"])
        and not any(w in q for w in ["what is", "explain", "define"])
    ):
        res = call_tool("fix_error", {"error": query})
        return extract_result(res)

    # -------------------------------
    # STEP 1: RAG + LLM fallback
    # -------------------------------
    return generate_rag_answer(query)


# -------------------------------
# 🔥 Extract MCP Response
# -------------------------------
def extract_result(response):
    try:
        import json
        data = json.loads(response)

        if data.get("status") == "success":
            return data.get("result")

        return f"Error: {data.get('result')}"

    except Exception:
        return response


# -------------------------------
# 🔥 RAG Answer Generator
# -------------------------------
def generate_rag_answer(query):
    docs = retrieve_docs(query)
    context = "\n".join(docs[:5])

    # ✅ No docs → LLM fallback
    if not context.strip():
        prompt = f"""
You are a Python expert.

RULES:
- Max 3 lines
- One example

Question:
{query}
"""
        return clean_output(call_llm(prompt))

    # ✅ RAG
    prompt = f"""
You are a strict Python tutor.

RULES:
- Max 3 lines
- ONE example
- No extra explanation

Context:
{context}

Question:
{query}

Answer:
"""
    return clean_output(call_llm(prompt))


# -------------------------------
# Output Cleaner
# -------------------------------
def clean_output(text):
    text = text.strip()

    lines = text.split("\n")
    seen = set()
    clean_lines = []

    for line in lines:
        l = line.strip().lower()
        if l and l not in seen:
            seen.add(l)
            clean_lines.append(line.strip())

    return "\n".join(clean_lines[:5])