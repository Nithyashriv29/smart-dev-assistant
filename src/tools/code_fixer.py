from llm import call_llm

def fix_code(code):
    prompt = f"""
You are a Python expert.

Fix the given code.

RULES:
- Return only corrected code
- No explanation
- Proper indentation

Code:
{code}
"""
    return call_llm(prompt)