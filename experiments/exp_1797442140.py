# Caesar cipher with brute-force decoder
# The classic substitution cipher used by Julius Caesar

def caesar_encode(text, shift):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

def caesar_decode(text, shift):
    return caesar_encode(text, -shift)

def brute_force(ciphertext):
    print("Brute force all 25 shifts:")
    for shift in range(1, 26):
        attempt = caesar_decode(ciphertext, shift)
        print(f"  shift={shift:2d}: {attempt}")

# Demo
secret = "Khoor, Zruog! Wkh dqvzhu lv 42."
print(f"Ciphertext: {secret}")
print(f"Decoded (shift=3): {caesar_decode(secret, 3)}")
print()
brute_force("Gur dhvpx oebja sbk whzcf bire gur ynml qbt.")
