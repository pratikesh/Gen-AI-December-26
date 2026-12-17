import json

# --- tools: plain functions in a dict (sections 10, 6) -------------------
def get_order_status(order_id: int) -> str:
    """Look up the shipping status of an order."""
    return {101: "shipped", 102: "packing"}.get(order_id, "not found")

TOOLS = {"get_order_status": get_order_status}

# --- a fake model so this runs without an API key (section 8) -----------
def fake_model(history):
    if not any(m["role"] == "tool" for m in history):          # section 11: any()
        return {"action": "tool", "name": "get_order_status", "arguments": {"order_id": 101}}
    return {"action": "answer", "text": "Your order 101 has shipped."}

# --- the agent loop (sections 7, 8, 4, 12) -------------------------------
history = [{"role": "user", "content": "Where is order 101?"}]

for step in range(5):                                          # a step limit keeps it safe
    decision = fake_model(history)
    if decision["action"] == "answer":
        print("FINAL:", decision["text"])
        break
    try:
        result = TOOLS[decision["name"]](**decision["arguments"])   # section 10: tools[name](**args)
    except (KeyError, TypeError) as e:
        result = f"tool error: {e}"
    print(f"step {step}: ran {decision['name']} → {result}")
    history.append({"role": "tool", "content": json.dumps({"result": result})})
else:
    print("gave up: too many steps")
# → step 0: ran get_order_status → shipped
# → FINAL: Your order 101 has shipped.