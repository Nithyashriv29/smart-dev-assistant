from rag.retriever import retrieve_docs
from llm import call_llm


def get_rag_response(query):
    docs = retrieve_docs(query)

    if not docs:
        return "No relevant information found."

    # Use top 2 docs only (better quality)
    context = "\n".join(docs[:2])

    prompt = f"""
You are a professional Python tutor.

STRICT RULES:
- Answer in 2–3 lines only
- No extra explanation
- Give ONE example

Context:
{context}

Question:
{query}

Answer:
"""

    return call_llm(prompt)