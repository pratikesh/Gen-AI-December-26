message = {"role": "user", "content": "Refund please"}

#print(message["roless"])                    # → user
print(message.get("roless"))                 # → Refund please
exit();               # → Refund please
print(message.get("name"))                # → None        (no crash for a missing key)
print(message.get("name", "anonymous"))   # → anonymous

message["content"] = "Refund please, now"    # change a value
message["id"] = 7                            # add a new key
print(message)
# → {'role': 'user', 'content': 'Refund please, now', 'id': 7}

for key, value in message.items():
    print(f"{key:<8} = {value}") # f is used for formatting the output. The <8 means left-align the key and use at least 8 characters for it.
# → role     = user
# → content  = Refund please, now
# → id       = 7

# Merge: later wins
defaults = {"max_tokens": 1024, "effort": "low"}
overrides = {"effort": "high"}
print({**defaults, **overrides})          # → {'max_tokens': 1024, 'effort': 'high'} ** is used to unpack the dictionaries and merge them into a new dictionary. The later dictionary overrides the earlier one if there are duplicate keys.

# Counting with a dict
counts = {}
for cat in ["billing", "technical", "billing"]:
    counts[cat] = counts.get(cat, 0) + 1 # this ised to count the number of occurrences of each category in the list. The get() method is used to get the current count for the category, defaulting to 0 if it doesn't exist yet, and then incrementing it by 1. 
print(counts)                             # → {'billing': 2, 'technical': 1}