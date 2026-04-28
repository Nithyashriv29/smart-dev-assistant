import ollama

def call_llm(prompt):
    try:
        res = ollama.chat(
            model="llama3",   # 🔥 UPGRADE MODEL
            messages=[
                {
                    "role": "system",
                    "content": "You are a strict Python expert. Give short, correct answers."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0.3,   # 🔥 more accurate
                "num_predict": 300    # 🔥 control length
            }
        )

        return res["message"]["content"]

    except Exception as e:
        return f"LLM Error: {str(e)}"