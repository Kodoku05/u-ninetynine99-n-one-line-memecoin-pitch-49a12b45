from pathlib import Path

NAME = "SockCoin"
CLAIM = "is the world's first deflationary laundry asset:"
TWIST = "every wash permanently burns one sock, so supply can only go down."

text = " ".join((NAME, CLAIM, TWIST))
# Enforce the gate and a single sentence ending in one terminal period.
assert 1 <= len(text) <= 160
assert text.strip()
assert text.endswith(".") and text.count(".") == 1
assert not any(mark in text for mark in "!?")

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text, encoding="utf-8")
print(text)
print(f"{len(text)} characters")
