def stream_words(text):
    for word in text.split():
        yield word + " "                   # pause here, hand over one word

for piece in stream_words("The cat sat on the mat"):
    print(piece, end="W", flush=True)
print()                                    # → The cat sat on the mat


# def count_to(n):
#     for i in range(1, n + 1):
#         print(f"  (producing {i})")
#         yield i

# for value in count_to(3):
#     print("got", value)
# # →   (producing 1)
# # → got 1
# # →   (producing 2)
# # → got 2
# # →   (producing 3)
# # → got 3