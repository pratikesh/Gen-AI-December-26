history = [{"role": "user", "content": "My name is Asha."}]
history.append({"role": "assistant", "content": "Hi Asha!"})
history.append({"role": "user", "content": "What's my name?"})

print(len(history))                       # → 3
print(history)
print(history[-1]["content"])             # → What's my name?
print([m["role"] for m in history])       # → ['user', 'assistant', 'user']

for message in history:
    print(message["role"], ":", message["content"])
# # Slicing: keep only the last 2 messages
print(len(history[-2:]))                  # → 2. it is used for slicing the list to keep only the last 2 messages.       
print(history[-2:])                        # → [{'role': 'assistant', 'content': 'Hi Asha!'}, {'role': 'user', 'content': "What's my name?"}]                                                                                                                                                                                                                                                                                                                                                   

nums = [5, 2, 9, 1]
print(sorted(nums), nums)                 # → [1, 2, 5, 9] [5, 2, 9, 1]    (original is untouched)
nums.sort()                               # sorts IN PLACE
print(nums)                               # → [1, 2, 5, 9]
print(nums.pop(), nums)                   # → 9 [1, 2, 5]

print("billing" in ["billing", "technical"])   # → True



topics = ["Python", "APIs", "LLMs"]

print(topics[0])  # Python

topics.append("RAG")
topics.remove("APIs")

print(topics)