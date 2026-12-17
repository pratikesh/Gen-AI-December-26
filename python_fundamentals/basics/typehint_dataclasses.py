# def total_cost(input_tokens: int, output_tokens: int, price_in: float = 4.0, price_out: float = 20.0) -> float:
#     """Return the dollar cost of one call."""
#     #return (input_tokens * price_in + output_tokens * price_out) / 1_000_000
#     return (input_tokens * output_tokens)

# print(total_cost(1080, 240))               # → 259200

# def find_ticket(ticket_id: int, tickets: dict[int, str]) -> int: #this is a type hint, not enforced
#     """Look up a ticket by its id."""
#     return tickets.get(ticket_id)

# print(find_ticket(1, {1: "refund"}))       # → refund
# print(find_ticket(9, {1: "refund"}))       # → None


from dataclasses import dataclass, field, asdict

@dataclass
class ToolCall:
    name: str
    arguments: dict
    id: int = 0
    notes: list[str] = field(default_factory=list)   # safe way to default to an empty list

    def test(self):
        print(f"ToolCall: {self.name} with arguments {self.arguments} and notes {self.notes} and id {self.id}")

call = ToolCall("get_order_status", {"order_id": 101}, 50, ["urgent", "priority"])
call.test()


class ToolCallTwo:
    def __init__(self, name: str, arguments: dict, id: int = 0, notes: list[str] | None = None):
        self.name = name
        self.arguments = arguments
        self.id = id
        self.notes = notes if notes is not None else []  # safe fresh list per object

    def test(self):
        print(f"ToolCall: {self.name} with arguments {self.arguments} and notes {self.notes} and id {self.id}")

# 1. Create an object (instance)
call = ToolCallTwo(name="refund", arguments={"amount": 50})

# 2. Call test() on the object
call.test()
# Output: ToolCall: refund with arguments {'amount': 50}