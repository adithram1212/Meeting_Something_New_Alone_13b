"""
v0.3 - combo: pyfiglet + qrcode
Takes a piece of text, prints it as an ASCII banner (pyfiglet),
and encodes the same text into a QR code PNG (qrcode).

Install:
    pip install pyfiglet qrcode[pil]

Run:
    python v0.3_combo.py "HELLO WORLD" hello_qr.png
"""

import sys
import pyfiglet
import qrcode


def make_banner(text: str, font: str = "standard") -> str:
    return pyfiglet.figlet_format(text, font=font)


def make_qr(data: str, filename: str, box_size: int = 10, border: int = 4):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "HELLO WORLD"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "combo_qr.png"

    banner = make_banner(text)
    print(banner)

    make_qr(text, output_file)
    print(f"Saved QR code encoding '{text}' to {output_file}")