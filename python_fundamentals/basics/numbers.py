print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)      # → 3.5 3 1 1024
print(round(2.456, 1))                    # → 2.5

# A real agent calculation: what did this call cost?
input_tokens, output_tokens = 1080, 240
price_in, price_out = 4.00, 20.00         # dollars per 1,000,000 tokens
cost = (input_tokens * price_in + output_tokens * price_out) / 1_000_000
print(f"${cost:.4f}")                     # → $0.0091

# Retry delays that double: 0.5, 1, 2, 4 seconds
print([0.5 * 2 ** attempt for attempt in range(4)])    # → [0.5, 1.0, 2.0, 4.0]

# Batches of 5
print(12 // 5, "full batches and", 12 % 5, "left over")   # → 2 full batches and 2 left over

print("input_tokens " + "output_tokens", "tokens total")   # → 1320 tokens tota;