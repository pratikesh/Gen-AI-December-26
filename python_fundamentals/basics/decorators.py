# # import time
# # from functools import wraps

# # def timed(fn):
# #     @wraps(fn)                             # keeps the original name and docstring
# #     def wrapper(*args, **kwargs):
# #         print(f"calling {fn.__name__} with {args} {kwargs}")
# #         start = time.perf_counter()
# #         result = fn(*args, **kwargs)       # run the real function
# #         print(f"{fn.__name__} took {time.perf_counter() - start:.1f}s")
# #         return result
# #     return wrapper

# # @timed
# # def slow_lookup(x):
# #     time.sleep(0.2)
# #     return x * 2

# # print(slow_lookup(21))
# # # → slow_lookup took 0.2s
# # # → 42


# # TOOLSSS = {}

# # def tool(fn):                              # decorator: remember this function as a tool
# #     TOOLSSS[fn.__name__] = fn #this is 
# #     return fn

# # @tool
# # def get_weather(city: str) -> str:
# #     """Get the weather for a city."""
# #     return f"Sunny in {city}"

# # @tool
# # def add(a: int, b: int) -> int:
# #     """Add two numbers."""
# #     return a + b

# # DEAR = {}
# # def dear(f):                              # decorator: remember this function as a tool
# #     DEAR[f.__name__] = f
# #     return f

# # @dear
# # def multiply(a: int, b: int) -> int:
# #     """Multiply two numbers."""
# #     return a * b

# # print(DEAR['multiply'](2, 3))                       # → 6

# #print((TOOLSSS))                         # → ['get_weather', 'add']
# # print(TOOLSSS["add"](2, 3))                  # → 5
# # for name, fn in TOOLSSS.items():
# #     print(name, "→", fn.__doc__)
# # → get_weather → Get the weather for a city.
# # → add → Add two numbers.



# from functools import lru_cache

# @lru_cache
# def load_settings():
#     print("reading settings...")
#     return {"model": "claude-opus-5-5"}

# load_settings()                            # → reading settings...
# print(load_settings())                            # (nothing printed: the answer was remembered) 


# x = "Hello"
# print(type(x))                             # → <class 'str'>
# print([m for m in dir(x) if not m.startswith("_")][:8])  #how to get the first 8 methods of a string object that don't start with an underscore
# → ['capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find']

#help(str.strip)                            # opens the manual page (press q to leave if it pauses)
# → strip(self, chars=None, /) ...
# →     Return a copy of the string with leading and trailing whitespace removed.
# → (exact wording and layout differ a little between Python versions)

# import json
# print(json.loads.__doc__.splitlines()[0])  # the first line of any function's docstring
# # → Deserialize ``s`` (a ``str``, ``bytes`` or ``bytearray`` instance   (wording varies by version)



def log_calll(function):
    def wrapperssss():
        print("1 Function is starting")
        function()
        print("2 Function has finished")
    return wrapperssss

@log_calll
def greet():
    print("3 greet()");
    print("Hello")

greet();

