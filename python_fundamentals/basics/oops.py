class Agent:
    def __init__(self, name, max_steps=5):
        self.name = name                   # data that belongs to THIS agent
        self.max_steps = max_steps
        self.history = []

    def say(self, text):                   # a method
        self.history.append(text)
        return f"{self.name}: {text}"

    def __repr__(self):
        return f"Agent({self.name!r}, messages={len(self.history)})"

sorter = Agent("sorter")
helper = Agent("helper", max_steps=2)

#print(sorter.say("hello"))                 # → sorter: hello
#print(sorter.say("again"))                 # → sorter: again
print(sorter, helper)                      # → Agent('sorter', messages=2) Agent('helper', messages=0)
print(sorter.max_steps, helper.max_steps)  # → 5 2


class LLMError(Exception):
    """Anything that goes wrong with an LLM call."""

class RateLimitError(LLMError):            # a more specific kind of LLMError
    pass

try:
    raise RateLimitError("429")
except LLMError as e:                      # catching the parent also catches the child
    print("caught:", type(e).__name__)     # → caught: RateLimitError



class Connection:
    def __enter__(self): #this method is called when the context manager is entered, and it opens the connection
        print("opening")
        return self
    def __exit__(self, *exc): #this method is called when the context manager is exited, and it closes the connection
        print("closing")

with Connection():  #this line is used to create a context manager that automatically opens and closes the connection
    print("working")
# → opening
# → working
# → closing