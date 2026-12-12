def caesar_cipher(text: str, shift: int, mode: str = "encrypt") -> str:
    if mode == "decrypt":
        shift = -shift

    result = []
    for char in text:
        if char.isalpha():
            # Determine ASCII offset (65 for uppercase, 97 for lowercase)
            base = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around the 26-letter alphabet
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            # Keep punctuation, spaces, and numbers unchanged
            result.append(char)

    return "".join(result)

message = "KDNOJG ZMPKO VWNJMW OJHVO"
key = 3  # Julius Caesar historically used a shift of 3

encrypted = caesar_cipher(message, key, mode="encrypt")
decrypted = caesar_cipher(encrypted, key, mode="decrypt")

# print(f"Original:  {message}")
# print(f"Encrypted: {encrypted}")
# print(f"Decrypted: {decrypted}")


def brute_force_caesar(ciphertext: str):
    for shift in range(1, 26):
        attempt = caesar_cipher(ciphertext, shift, mode="decrypt")
        print(f"Shift {shift:2d}: {attempt}")

secret = "KDNOJG ZMPKO VWNJMW OJHVO"
brute_force_caesar(secret)
