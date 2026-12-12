from PIL import Image

img = Image.open("/home/neko/Desktop/CTF/winter/ch9.png")

for idx, band in enumerate(img.getbands()):
    # Extract LSB (bit 0) and scale 1 -> 255 (white) for visibility
    plane = img.getchannel(idx).point(lambda p: (p & 1) * 255)
    plane.save(f"/home/neko/Desktop/CTF/winter/lsb_{band}.png")

    # Also check bit 1 just in case
    plane1 = img.getchannel(idx).point(lambda p: ((p >> 1) & 1) * 255)
    plane1.save(f"/home/neko/Desktop/CTF/winter/bit1_{band}.png")

print("Saved bit plane images. Open them in an image viewer to check for text or QR codes.")
