"""
v0.1 - qrcode
Generates a QR code image from text/URL input and saves it as a PNG file.

Install:
    pip install qrcode[pil]

Run:
    python v0.1_qrcode.py "https://github.com" my_qr.png
"""

import sys
import qrcode


def generate_qr(data: str, filename: str = "qr_code.png", box_size: int = 10, border: int = 4):
    """Create a QR code PNG from the given data."""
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
    print(f"Saved QR code for '{data}' to {filename}")


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "https://github.com"
    output = sys.argv[2] if len(sys.argv) > 2 else "qr_code.png"

    generate_qr(text, output)