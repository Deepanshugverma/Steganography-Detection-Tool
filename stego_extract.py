from PIL import Image


def extract_message(image_path):
  img = Image.open(image_path).convert("RGB")
  pixels = list(img.getdata())

  bits = []
  for r, g, b in pixels:
    bits.append(str(r & 1))
    bits.append(str(g & 1))
    bits.append(str(b & 1))

  chars = []
  for i in range(0, len(bits), 8):
    byte = "".join(bits[i : i + 8])
    if len(byte) < 8:
      break
    char = chr(int(byte, 2))
    chars.append(char)
    if "".join(chars[-9:]) == "###END###":
      return "".join(chars[:-9])

  return "[!] No hidden end marker found."


if __name__ == "__main__":
  msg = extract_message("stego_sample.png")
  print("[+] Extracted Message:")
  print(msg[:200] + ("..." if len(msg) > 200 else ""))