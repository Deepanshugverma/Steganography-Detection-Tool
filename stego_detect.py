import sys
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def calculate_lsb_entropy(image_path):
  img = Image.open(image_path).convert("RGB")
  data = np.array(img)

  # Saare channels (R, G, B) ke LSB bits nikalo
  lsb = data & 1
  total_bits = lsb.size
  ones = np.sum(lsb)
  zeros = total_bits - ones

  p1 = ones / total_bits
  p0 = zeros / total_bits

  # Shannon Entropy calculate karo (max 1.0 hota hai binary ke liye)
  entropy = 0.0
  for p in (p0, p1):
    if p > 0:
      entropy -= p * np.log2(p)

  # Chi-Square test (Pair-of-Values simplified uniformity check)
  # Agar LSB natural image se random ho jaye toh zeros aur ones 50-50% ke bahut kareeb hote hain
  expected = total_bits / 2.0
  chi_sq = ((zeros - expected) ** 2 / expected) + (
      (ones - expected) ** 2 / expected
  )

  # Adjacent LSB transition rate (hidden payload randomness badha deta hai)
  flat_lsb = lsb.flatten()
  transitions = np.sum(flat_lsb[:-1] != flat_lsb[1:]) / (len(flat_lsb) - 1)

  print(f"\n==========================================")
  print(f" Analyzing Image : {image_path}")
  print(f" Image Dimensions: {img.size[0]} x {img.size[1]} pixels")
  print(f" Total LSB Bits  : {total_bits}")
  print(f" LSB 0s Count    : {zeros} ({p0*100:.2f}%)")
  print(f" LSB 1s Count    : {ones} ({p1*100:.2f}%)")
  print(f" LSB Entropy     : {entropy:.6f} (Max: 1.000000)")
  print(f" Chi-Square Stat : {chi_sq:.4f}")
  print(f" Transition Rate : {transitions*100:.2f}%")

  # Detection logic
  if entropy > 0.9990 and 0.48 <= transitions <= 0.52:
    verdict = "SUSPICIOUS (High probability of hidden LSB data!)"
  elif entropy > 0.9950 and transitions > 0.25:
    verdict = "MODERATE RISK (Unusual LSB randomness detected)"
  else:
    verdict = "CLEAN (No strong LSB steganography indicators)"

  print(f" Verdict         : {verdict}")
  print(f"==========================================")

  return zeros, ones, entropy, chi_sq, transitions


def plot_comparison(clean_stats, stego_stats):
  labels = ["Clean Image", "Stego Image"]
  entropies = [clean_stats[2], stego_stats[2]]
  transitions = [clean_stats[4] * 100, stego_stats[4] * 100]

  fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

  ax1.bar(labels, entropies, color=["#2ecc71", "#e74c3c"])
  ax1.set_ylim(0.9, 1.01)
  ax1.set_title("LSB Shannon Entropy Comparison")
  ax1.set_ylabel("Entropy (Closer to 1.0 = More Random)")

  ax2.bar(labels, transitions, color=["#3498db", "#f39c12"])
  ax2.set_title("LSB Transition Rate (%)")
  ax2.set_ylabel("Bit Flip Rate (%)")

  plt.tight_layout()
  plt.savefig("lsb_comparison_chart.png")
  print("\n[+] Comparison chart saved as lsb_comparison_chart.png")


if __name__ == "__main__":
  print("--- Running Steganography Detection Tool ---")
  clean_res = calculate_lsb_entropy("clean_sample.png")
  stego_res = calculate_lsb_entropy("stego_sample.png")
  plot_comparison(clean_res, stego_res)