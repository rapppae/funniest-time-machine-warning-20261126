"""Entry for make.fun bounty "Funniest Time Machine Warning Label".
Entry text (revised v2): WARNING: do not meet yourself. He knows what you did, and he is extremely disappointed in your life choices.
Limit: 120 characters. No trailing newline is written.
"""
import os
ENTRY = "WARNING: do not meet yourself. He knows what you did, and he is extremely disappointed in your life choices."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
