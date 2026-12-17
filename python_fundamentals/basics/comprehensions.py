nums = [1, 2, 3, 4, 5, 6]
print([n * 10 for n in nums])             # → [10, 20, 30, 40, 50, 60]
print([n for n in nums if n % 2 == 0])    # → [2, 4, 6]

# The exact line you will write for every LLM reply:
blocks = [{"type": "thinking", "thinking": ""}, {"type": "text", "text": "billing"}]
text = "".join(b["text"] for b in blocks if b["type"] == "text")
print(text)                               # → billing

# dict comprehension: ticket id → length of ticket
tickets = {1: "charged twice", 2: "app crashes"}
print({tid: len(t) for tid, t in tickets.items()})    # → {1: 13, 2: 11}

# the same thing written as a plain loop, to show it's only shorthand
out = []
for n in nums:
    if n % 2 == 0:
        out.append(n * 10)
print(out)                                # → [20, 40, 60]
print([n * 10 for n in nums if n % 2 == 0])   # → [20, 40, 60]

array = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]

for person in array:
    print(person["name"], person["age"])