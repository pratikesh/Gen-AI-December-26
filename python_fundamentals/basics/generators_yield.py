# def stream_words(text):
#     for word in text.split():
#         yield word + " "                   # pause here, hand over one word

# for piece in stream_words("The cat sat on the mat"):
#     print(piece, end="W", flush=True)
# print()                                    # → The cat sat on the mat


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

# def count_up_to(data):
#     counter = 1;
#     print(f"Counting up to {data}")
#     # for num in data:
#     #     print(num)
#     while counter <= data:
#         print(counter)
#         counter += 1

# me = count_up_to(10);
# print(me)



def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(3):
    print(value)