def greet(name, greeting="Hello"):
    """Return a greeting for the given name."""
    return f"{greeting}, {name}!"

print(greet("Asha"))                       # → Hello, Asha!
print(greet("Asha", greeting="Namaste"))   # → Namaste, Asha!
print(greet(greeting="Hi", name="Ravi"))   # → Hi, Ravi!     (order doesn't matter when named)
print(greet.__doc__)                       # → Return a greeting for the given name.



def classify(text):
    category = "billing" if "charged" in text else "other"
    confidence = 0.9 if category == "billing" else 0.4
    return category, confidence            # really a tuple

cat, conf = classify("I was ioio twice")
print(cat, conf)                           # → billing 0.9



def get_order_status(order_id: int) -> str:  #this is a type hint, not enforced
    """Look up the shipping status of an order.""" #this is a docstring, not a comment
    fake_database = {101: "shipped", 102: "packing"}
    return fake_database.get(order_id, "not found")

# Pretend the model said: call get_order_status with {"order_id": 101}
tools = {"get_order_status": get_order_status}     # a dict of name → function
requested = {"name": "get_order_status", "arguments": {"order_id": 102}}

result = tools[requested["name"]](**requested["arguments"])
print(result)                              # → shipped

def show(*args, **kwargs):
    print(args, kwargs)

show(1, 2, 'eeee', {'test': 'me'}, hello='hi', model="opus", effort="low")     # → (1, 2) {'model': 'opus', 'effort': 'low'}




#variable scope

def calculate():
    result = 10 + 20
    print(result) # 30

print(calculate()) # None