import os

ENTRY = (
    "We're delaying the game again because our playtesters held a funeral for a "
    "tutorial NPC we deleted, and HR says we have to honor the grieving period."
)
MAX_CHARS = 200
assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the gate"
assert ENTRY.strip(), "entry must not be only white space"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
