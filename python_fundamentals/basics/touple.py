# Tuple: fixed pair, and "unpacking" it into names
result = ("billing", 0.93);
result.append(123)   #AttributeError: 'tuple' object has no attribute 'append'
print(result)
category, confidence = result
# category = 'testtest';
# confidence = 123465465
# print(category, confidence)               # → billing 0.93


results= []
results.append(result)
print(results)                            # → [('billing', 0.93)]


# Swap two values in one line
a, b = 1, 2
a, b = b, a
print(a, b)                               # → 2 1

# Set: duplicates vanish
seen = {"doc1", "doc2", "doc1"}
print(seen, len(seen))                    # → {'doc1', 'doc2'} 2   (order may vary)
print("doc2" in seen)                     # → True

# Common trick: remove duplicates from a list
tickets = ["refund", "crash", "refund", "login"]
print(sorted(set(tickets)))               # → ['crash', 'login', 'refund']

# Set maths: what is in A but not in B?
allowed = {"billing", "technical", "account", "other"}
returned = {"billing", "spam"}
print(returned - allowed)                 # → {'spam'}       (invalid categories the model invented)