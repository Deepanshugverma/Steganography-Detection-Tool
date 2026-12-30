from PIL import Image
import numpy as np

# 512x512 ki smooth gradient image banate hain
width, height = 512, 512
array = np.zeros((height, width, 3), dtype=np.uint8)

for y in range(height):
  for x in range(width):
    array[y, x, 0] = x % 256  # Red
    array[y, x, 1] = y % 256  # Green
    array[y, x, 2] = (x + y) % 256  # Blue

img = Image.fromarray(array)
img.save("clean_sample.png")
print("[+] clean_sample.png successfully created!")