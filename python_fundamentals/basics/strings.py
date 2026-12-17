name = "Asha"
ticket = "I was charged twice"
# f-string: the f before the quote lets you use {}
# print("Hello {name}, your ticket is: {ticket}") #it will not print the values of name and ticket because it is not an f-string
# print(f'Hello {name}, your ticket is: {ticket}')

# → Hello Asha, your ticket is: I was charged twice
# cleaning an LLM-style reply
#reply = " Billing\n  "
# print(reply) # → ' Billing\n' 
# print(reply.strip()) # → 'Billing' (removes whitespace)
# print(repr(reply.strip().lower())) # → 'billing'
# print(repr(reply.strip().upper())) # → 'BILLING'

# what is use repr();
# repr() returns the string representation of an object, including quotes and escape characters

# split and join
a = "billing,technical,account";
parts = a.split(",")
print(parts) # → ['billing', 'technical', 'account']
#print(" | ".join(parts)) # → billing | technical | account
array = ["billing", "technical", "account",1 , 3.3];
# print(type(array)) # → <class 'list'>
# print(len(array)) # → 5 strat from 1;
# print(array[0]) # → billing
# print(array[-1]) # → 3.3
# array.append("new item")
# print(array) # → ['billing', 'technical', 'account', 1, 3.3, 'new item']
# array.remove("technical")
# print(array) # → ['billing', 'account', 1, 3.3, 'new item']

# Default split (by whitespace)
text = "Python is fun"
words = text.split()
print(words)  # Output: ['Python', 'is', 'fun']

# Custom separator
data = "apple,banana,cherry"
fruits = data.split(",")
print(fruits)  # Output: ['apple', 'banana', 'cherry']

# Using maxsplit (splits only once)
limited = data.split(",", 1)
print(limited)  # Output: ['apple', 'banana,cherry']


print(" | ".join(a)) #

# checking and slicing
print("refund" in "Refund please".lower()) # → True
print(ticket.startswith("I was")) # → True
print(ticket[:10]) # → I was cha
print(ticket[-5:]) # → twice
print(len(ticket)) # → 19

# # a multi-line prompt template
prompt = f"""You sort support tickets.
Ticket: {ticket}
Reply with one word."""
print(prompt)
# → You sort support tickets.
# → Ticket: I was charged twice
# → Reply with one word.



print("a-b-c".replace("-", "+"))         # → a+b+c
print("Ticket #7".split("#")[1])         # → 7
print("price: {:.2f}".format(3.14159))   # → price: 3.14 # it is used to format the number to 2 decimal places. .2f means 2 decimal places and f means float.
print(f"{3.14159:.2f}")                  # → 3.14      (same, written as an f-string)
print(f"{1234567:,}")  # → 1,234,567 (adds commas as thousands separators)