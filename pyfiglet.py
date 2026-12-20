"""
v0.2 - pyfiglet
Generates an ASCII text banner from a string, with a chosen font.
Optionally saves the banner to a .txt file.

Install:
    pip install pyfiglet

Run:
    python v0.2_pyfiglet.py "HELLO" slant
    python v0.2_pyfiglet.py "HELLO" slant banner.txt
"""

import sys
import pyfiglet


def make_banner(text: str, font: str = "standard") -> str:
    """Return an ASCII art banner for the given text and font."""
    return pyfiglet.figlet_format(text, font=font)


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "HELLO"
    font = sys.argv[2] if len(sys.argv) > 2 else "standard"
    output_file = sys.argv[3] if len(sys.argv) > 3 else None

    banner = make_banner(text, font)
    print(banner)

    if output_file:
        with open(output_file, "w") as f:
            f.write(banner)
        print(f"Saved banner to {output_file}")