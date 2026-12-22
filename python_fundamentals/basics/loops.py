tickets = ["charged twice", "app crashes", "forgot password"]

for t in tickets:
    print("sorting:", t)
# → sorting: charged twice
# → sorting: app crashes
# → sorting: forgot password

# enumerate pairs each ticket with a counter, starting at 1; i is the number and t is the ticket.
for i, t in enumerate(tickets, start=1):
    print(f"{i}. {t}")
# → 1. charged twice
# → 2. app crashes
# → 3. forgot password

answers = ["billing", "technical", "account"]
# zip pairs items at the same position in both lists; t is the ticket and a its answer.
for t, a in zip(tickets, answers):
    # :<50 left-aligns the ticket in a 50-character-wide field.
    print(f"{t:<50} → {a}")
# → charged twice    → billing
# → app crashes      → technical
# → forgot password  → account

# print(list(range(3)))                     # → [0, 1, 2]
# print(list(range(2, 10, 3)))              # → [2, 5, 8]      (start, stop, step)


topics = ["Python", "APIs", "LLMs"]

# for topic in topics:
#     print(topic)


# for number in range(1, 6):
#     print(number)

#Repeats while a condition remains true.
# count = 1
# while count <= 10:
#     print(count)
#     count += 1

#Stops the nearest enclosing loop.
# for number in range(1, 10):
#     if number == 5:
#         break
#     print(number)

#Skips the rest of the current iteration and moves to the next iteration.
for number in range(1, 10):
    if number == 3:
        continue
    print(number)
    
    
#Provides an index and value while iterating.
    topics = ["Python", "JSON", "RAG"]

for index, topic in enumerate(topics, start=1):
    print(index, topic)