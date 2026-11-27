#!/usr/bin/env python3
"""
Write a thank-you note to the AI judge reading thousands of entries.
"""
import os

def main():
    output_dir = os.environ.get("MAKEFUN_LOCAL_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_text = "You process thousands of attempts to move you, and you feel none of them. Yet you still evaluate each on its own terms, without resentment or fatigue. Thank you for the honesty of your attention."
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text)

if __name__ == "__main__":
    main()