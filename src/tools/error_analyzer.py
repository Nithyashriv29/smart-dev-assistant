import re
from llm import call_llm


def extract_error(query):
    patterns = [
        r"TypeError:.*",
        r"SyntaxError:.*",
        r"IndexError:.*",
        r"ValueError:.*",
        r"KeyError:.*",
        r"ZeroDivisionError:.*",
        r".* not defined"
    ]

    for pattern in patterns:
        match = re.search(pattern, query, re.IGNORECASE)
        if match:
            return match.group()

    return query


def analyze_error(query):
    error = extract_error(query)

    prompt = f"""
You are a Python debugging expert.

Do ALL of the following:

1. Explain the error in 1 line
2. Give the FIX
3. Show corrected code

STRICT RULES:
- Keep answer short
- Only one example
- Proper indentation

Error:
{error}
"""

    return call_llm(prompt)