"""Late-to-work excuse entry: writes one line to /output/entry.txt."""
import os

LINE = "My alarm clock filed for divorce at 7 a.m. and took the snooze button, the car keys, and my last clean shirt."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
# Deterministic: same line every run, no network.
# Revised: excuse kept under 120 chars for the one-line rule.
