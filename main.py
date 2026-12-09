import os

TEXT = "A whole slice of cheese fell on the floor at 6:42 and they picked it up in four seconds. Four seconds! One star, because I did get to smell it."

# Gate: entry must be 1-200 characters.
assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, outside 1-200"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
