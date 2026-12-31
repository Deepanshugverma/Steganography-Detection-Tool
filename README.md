# Steganography Detection Tool (LSB Analysis)

A lightweight Python toolkit for hiding, extracting, and statistically detecting hidden payloads embedded in PNG images using Least Significant Bit (LSB) steganography.

## Files
- `create_sample.py` — Generates a 512x512 clean RGB baseline image (`clean_sample.png`).
- `stego_hide.py` — Embeds a mock confidential payload into `stego_sample.png` using LSB substitution.
- `stego_extract.py` — Recovers and verifies the hidden message from `stego_sample.png`.
- `stego_detect.py` — Runs LSB Shannon Entropy, Chi-Square divergence, and transition-rate analysis.

## Setup & Usage
```bash
pip install pillow numpy matplotlib
python create_sample.py
python stego_hide.py
python stego_extract.py
python stego_detect.py
