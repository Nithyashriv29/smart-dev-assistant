import ollama

def call_llm(prompt):
    try:
        res = ollama.chat(
            model="phi",   # ✅ LIGHT MODEL (IMPORTANT)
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
    "temperature": 0.2,
    "num_predict": 100   # 🔽 reduce output length
}
        )

        return res["message"]["content"]

    except Exception as e:
        return f"LLM Error: {str(e)}"