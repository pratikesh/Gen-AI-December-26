def build_prompt(question):
    return f"Explain this to a beginner: {question}"

def get_llm_response(prompt):
    # An actual provider SDK or HTTP request goes here.
    # Authenticate securely, send the request,
    # handle errors, and extract the model response.
    raise NotImplementedError("Connect an LLM provider here")

question = input("Ask a question: ")
prompt = build_prompt(question)
answer = get_llm_response(prompt)

print(answer)