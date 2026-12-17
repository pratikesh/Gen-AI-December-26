usage = [180, 175, 190]
print(len(usage), sum(usage), min(usage), max(usage))     # → 3 545 175 190
print(sum(usage) / len(usage))                            # → 181.66666666666666

blocks = [{"type": "text"}, {"type": "tool_use"}]
print(any(b["type"] == "tool_use" for b in blocks))       # → True   (the model wants a tool)
print(all(b["type"] == "text" for b in blocks))           # → False

results = ["billing", ValueError("boom"), "other"]        # a result list can contain errors
print([isinstance(r, Exception) for r in results])        # → [False, True, False]

# Streaming effect: print pieces on the same line
import time
for piece in ["Hel", "lo ", "agents!"]:
    print(piece, end="") # this lined used to be print(piece, end="") but that doesn't flush the output buffer
    time.sleep(0.2)
#print()                                                   # → Hello agents!

#print(repr("  billing\n"))                                # → '  billing\n'