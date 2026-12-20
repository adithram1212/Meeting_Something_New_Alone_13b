## 1. What it does
Takes a piece of text and turns it into both a big ASCII art banner (printed to the terminal) and a QR code image (saved as a PNG) encoding that same text.

## 2. Libraries used
- **pyfiglet** — converts the input text into ASCII art banner text.
- **qrcode** (with the `[pil]` extra, which pulls in Pillow) — encodes the input text into a scannable QR code and saves it as a PNG image.

## 3. What you need installed
```
pip install pyfiglet qrcode[pil]
```

## 4. How to run it
```
python v0.3_combo.py "HELLO WORLD" hello_qr.png
```
- First argument: the text to encode (defaults to `"HELLO WORLD"` if omitted).
- Second argument: the output filename for the QR code PNG (defaults to `combo_qr.png` if omitted).

## 5. What the output looks like
Terminal output — a large ASCII banner of the text, e.g.:
```
 _   _ _____ _     _     ___  
| | | | ____| |   | |   / _ \ 
| |_| |  _| | |   | |  | | | |
|  _  | |___| |___| |__| |_| |
|_| |_|_____|_____|_____\___/ 
```
Plus a file (e.g. `hello_qr.png`) saved in the same folder — a black-and-white QR code that, when scanned, decodes back to the same text you entered.

## 6. What it can't do yet
- No error handling if the text is empty or extremely long (QR codes have a data capacity limit).
- No way to choose a different pyfiglet font from the command line (it's hardcoded to the default font in this version).
- Doesn't combine the two outputs into a single image — the banner and QR code are two separate outputs (terminal text + PNG file), not merged visually.