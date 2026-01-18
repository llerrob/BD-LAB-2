def caesar_encrypt(text, shift):
    encrypted = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            encrypted.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            encrypted.append(ch)
    return "".join(encrypted)

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def vigenere_encrypt(text, key):
    encrypted = []
    key = key.lower()
    key_index = 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('a')
            encrypted.append(chr((ord(ch) - base + shift) % 26 + base))
            key_index += 1
        else:
            encrypted.append(ch)
    return "".join(encrypted)

def vigenere_decrypt(text, key):
    decrypted = []
    key = key.lower()
    key_index = 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('a')
            decrypted.append(chr((ord(ch) - base - shift) % 26 + base))
            key_index += 1
        else:
            decrypted.append(ch)
    return "".join(decrypted)

def main():
    print("=== Cipher Demonstration ===\n")
    text = input("Enter the text to encrypt: ")
    
    while True:
        try:
            caesar_shift = int(input("Enter Caesar cipher shift (number): "))
            break
        except ValueError:
            print("Please enter a valid number for shift.")
    
    vigenere_key = input("Enter Vigenere cipher key (word): ")

    caesar_text = caesar_encrypt(text, caesar_shift)
    vigenere_text = vigenere_encrypt(text, vigenere_key)

    print("\n--- Encryption Results ---")
    print(f"Original text:        {text}")
    print(f"Caesar encrypted:     {caesar_text}")
    print(f"Vigenere encrypted:   {vigenere_text}")

    print("\n--- Decryption Check ---")
    print(f"Caesar decrypted:     {caesar_decrypt(caesar_text, caesar_shift)}")
    print(f"Vigenere decrypted:   {vigenere_decrypt(vigenere_text, vigenere_key)}")

    print("\n--- Length Comparison ---")
    print(f"Caesar Cipher length:   {len(caesar_text)}")
    print(f"Vigenere Cipher length: {len(vigenere_text)}")

if __name__ == "__main__":
    main()
