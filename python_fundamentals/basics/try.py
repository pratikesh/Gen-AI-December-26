def to_number(text):
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' is not a number")
        return None

print(to_number("42"))                    # → 42
print(to_number("abc"))                   # → 'abc' is not a number   then   None



import json

llm_reply = '{"category": "billing"}'      # broken JSON: the closing } is missing

try:
    data = json.loads(llm_reply)
except json.JSONDecodeError as e:
    print("model returned invalid JSON:", e.msg)    # → model returned invalid JSON: Expecting ',' delimiter
    data = None
else:
    print("parsed fine")
finally:
    print("this always runs")                        # → this always runs


class SToolError(Exception):
    """Raised when a tool can't do what the model asked."""

def refund(amount):
    if amount > 100:
        raise SToolError(f"refund of {amount} needs a human to approve")
    return f"refunded {amount}"

for amt in (30, 500, 20):
    try:
        print(refund(amt))
    except SToolError as e:
        print("blocked:", e)
# → refunded 30
# → blocked: refund of 500 needs a human to approve


attempts = 0

def flaky_api():
    global attempts
    attempts += 1
    if attempts < 3:
        raise TimeoutError("server too slow")
    return "answer"

for attempt in range(1, 5):
    try:
        print("result:", flaky_api())
        break
    except TimeoutError as e:
        print(f"attempt {attempt} failed: {e}")
# → attempt 1 failed: server too slow
# → attempt 2 failed: server too slow
# → result: answer


# try:
#     number = int(input("Enter a number: "))
#     print(100 / number)

# except ValueError:
#     print("Please enter a valid integer.")

# except ZeroDivisionError:
#     print("Cannot divide by zero.")
    
    
    
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount

print(withdraw(1.1, 50))  # → 50