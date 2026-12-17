import os, time, re, uuid
from collections import Counter
from datetime import datetime

import json                       # use as json.loads(...)
from json import loads            # use as loads(...)
import json as j                  # use as j.loads(...)

# Environment variables: where API keys live
os.environ["DEMO_KEY"] = "sk-demo"
print(os.environ.get("DEMO_KEY"))          # → sk-demo
print(os.environ.get("NOT_SET", "none"))   # → none

# Timing a call
start = time.perf_counter()
time.sleep(0.3)
print(f"took {time.perf_counter() - start:.1f}s")      # → took 0.3s

# Counting categories
print(Counter(["billing", "technical", "billing"]))    # → Counter({'billing': 2, 'technical': 1})

# A unique id to tag one request
print(uuid.uuid4().hex[:16])                # → e.g. 3fa85f64

# A timestamp
print(datetime.now().strftime("%Y-%m-%d %H:%M"))       # → e.g. 2026-11-30 14:05

# Regex: pull an answer out of a chatty reply
reply = "Sure! <answer>billing</answer> Hope that helps."
match = re.search(r"<answer>(.*?)</answer>", reply)
print(match.group(1) if match else None)   # → billing