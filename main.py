"""Entry for make.fun bounty "Funniest Time Machine Warning Label".
Entry text (revised v2): WARNING: do not shake hands with your past self. He will ask for money, and technically, you owe it to him.
Limit: 120 characters. No trailing newline is written.
"""
import os
ENTRY = "WARNING: do not shake hands with your past self. He will ask for money, and technically, you owe it to him."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
