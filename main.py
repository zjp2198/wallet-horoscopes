"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is next week's horoscope for a crypto wallet, read by a tired
degen: Mercury moves into the gas fees, so the wallet will spend $47 to
move $12 — and call it conviction. The output path honours
MAKEFUN_OUTPUT_DIR so the judge harness can point it at /output;
defaulting to /output keeps the local run identical to the judged run.
"""
import os

LINE = "Mercury enters your gas fees: next week you'll spend $47 moving $12 and call it conviction."

# The entry is a single line: no newline, no leading/trailing whitespace,
# exactly one sentence. Anything else would change the judged bytes.
assert LINE == LINE.strip() and "\n" not in LINE and LINE.endswith(".")

def write_entry(out_dir):
    """Write the horoscope line to ``entry.txt`` in ``out_dir``.

    The file holds exactly LINE, with no trailing newline, so the judged
    bytes are byte-for-byte the entry text.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)

if __name__ == "__main__":
    main()
