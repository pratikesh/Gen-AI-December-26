def build_prompt(user_input):
     return f"Explain this topic to a beginner: {user_input}"

prompt = build_prompt("What is an embedding?")
print(prompt)  # → Explain this topic to a beginner: What is an embedding?