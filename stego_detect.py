import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def analyze_image(image_path):
  img = Image.open(image_path).convert("RGB")
  data = np.array(img)
  lsb = data & 1
  total_bits = lsb.size
  ones = int(np.sum(lsb))
  zeros = total_bits - ones

  p1 = ones / total_bits
  p0 = zeros / total_bits

  # Shannon Entropy
  entropy = -sum(p * np.log2(p) for p in (p0, p1) if p > 0)

  # Global LSB Chi-Square
  expected = total_bits / 2.0
  chi_sq = ((zeros - expected) ** 2 / expected) + (
      (ones - expected) ** 2 / expected
  )

  # Adjacent bit transition rate
  flat_lsb = lsb.flatten()
  transitions = np.sum(flat_lsb[:-1] != flat_lsb[1:]) / (len(flat_lsb) - 1)

  # Verdict using Chi-Square divergence & transition shift
  if chi_sq > 500 or (transitions > 0.52 and chi_sq > 50):
    verdict = "SUSPICIOUS (High probability of hidden LSB data!)"
  elif chi_sq > 100 or (0.505 < transitions <= 0.52):
    verdict = "MODERATE RISK (Unusual LSB distribution detected)"
  else:
    verdict = "CLEAN (No strong LSB steganography indicators)"

  print(f"\n==========================================")
  print(f" Analyzing Image : {image_path}")
  print(f" Dimensions      : {img.size[0]} x {img.size[1]} px")
  print(f" LSB 0s / 1s     : {zeros} ({p0*100:.2f}%) / {ones} ({p1*100:.2f}%)")
  print(f" LSB Entropy     : {entropy:.6f}")
  print(f" Chi-Square Stat : {chi_sq:.4f}")
  print(f" Transition Rate : {transitions*100:.2f}%")
  print(f" Verdict         : {verdict}")
  print(f"==========================================")
  return zeros, ones, entropy, chi_sq, transitions


if __name__ == "__main__":
  print("--- Running Updated Steganography Detection Tool ---")
  analyze_image("clean_sample.png")
  analyze_image("stego_sample.png")