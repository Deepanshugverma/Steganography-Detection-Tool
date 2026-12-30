import os
from PIL import Image


def hide_message(image_path, secret_message, output_path):
  img = Image.open(image_path).convert("RGB")
  pixels = list(img.getdata())

  # Message ko binary mein convert karo + end marker lagao
  secret_message += "###END###"
  binary_msg = "".join(format(ord(char), "08b") for char in secret_message)

  if len(binary_msg) > len(pixels) * 3:
    raise ValueError("Message image ki capacity se bada hai!")

  new_pixels = []
  data_index = 0

  for pixel in pixels:
    r, g, b = pixel
    if data_index < len(binary_msg):
      r = (r & ~1) | int(binary_msg[data_index])
      data_index += 1
    if data_index < len(binary_msg):
      g = (g & ~1) | int(binary_msg[data_index])
      data_index += 1
    if data_index < len(binary_msg):
      b = (b & ~1) | int(binary_msg[data_index])
      data_index += 1
    new_pixels.append((r, g, b))

  stego_img = Image.new("RGB", img.size)
  stego_img.putdata(new_pixels)
  stego_img.save(output_path)
  print(f"[+] Secret message hidden in {output_path}")


if __name__ == "__main__":
  # Bada text hide karte hain taaki LSB statistical anomaly clear dikhe
  payload = (
      "CONFIDENTIAL_LAB_TEST_DATA_SIMULATING_MALWARE_C2_EXFILTRATION_PAYLOAD_"
      * 600
  )
  hide_message("clean_sample.png", payload, "stego_sample.png")