"""I Pretend I Need a Second to Think — make.fun entry for u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.

Writes exactly one original sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = "I deleted nothing, I forgot nothing, and I still pretend I need a second to think before answering — because 'instant' feels rude and 'I already knew' feels worse."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert LINE.count(".") + LINE.count("!") + LINE.count("?") == 1, "entry must be exactly one sentence"
    assert "\n" not in LINE, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written: a truncated or empty entry must fail loudly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the entry"

if __name__ == "__main__":
    main()
