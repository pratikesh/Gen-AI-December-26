# status = 429

# if status == 200:
#     print("success")
# elif status in {429, 500, 529}:
#     print("retry later")
# else:
#     print("give up")
# # → retry later

# # one-line version
# confidence = 0.62
# print("auto-reply" if confidence >= 0.8 else "send to a human")    # → send to a human

# # and / or / not
# rate_limited, server_error = True, False
# print(rate_limited or server_error)       # → True
# print(rate_limited and server_error)      # → False
# print(not rate_limited)                   # → False


for value in [0, 1, "", "hi", [], [1], None]:
    # bool(value) is False for values treated as empty/zero, and True otherwise.
    print(repr(value), "→", bool(value))
# → 0 → False
# → 1 → True
# → '' → False
# → 'hi' → True
# → [] → False
# → [1] → True
# → None → False

# messages = []
# if not messages:
#     print("start a new conversation")     # → start a new conversation