"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is next week's horoscope for a crypto wallet, read by a tired
degen: Mercury moves into the gas fees, so the wallet will spend $47 to
move $12 — and call it conviction. The output path honours
MAKEFUN_OUTPUT_DIR so the judge harness can point it at /output;
defaulting to /output keeps the local run identical to the judged run.
"""
import os

LINE = "Mercury enters your gas fees: next week you'll spend $47 moving $12 and call it conviction."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
