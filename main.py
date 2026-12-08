import os

SENTENCE = "You held the door for a stranger this morning, and by lunch that stranger had held it for seven more people."

# Gate check: one sentence, UTF-8, 1-280 characters, no trailing newline.
assert 1 <= len(SENTENCE) <= 280
assert SENTENCE.strip() == SENTENCE
assert SENTENCE.count(".") == 1

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
    f.write(SENTENCE.encode("utf-8"))
