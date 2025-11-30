def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt text using Caesar Shift Cipher."""
    encrypted = []
    for ch in text:
        if ch.isalpha():
            start = ord('A') if ch.isupper() else ord('a')
            encrypted.append(chr((ord(ch) - start + shift) % 26 + start))
        else:
            encrypted.append(ch)
    return "".join(encrypted)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt text encrypted using Caesar Shift Cipher."""
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    print("\n===== Caesar Shift Cipher =====")
    message = input("Enter your text: ")
    
    shift_key = int(input("Enter shift key (number): "))
    choice = input("Encrypt or Decrypt? (E/D): ").strip().upper()

    if choice == "E":
        result = caesar_encrypt(message, shift_key)
        print("\nEncrypted Text:", result)

    elif choice == "D":
        result = caesar_decrypt(message, shift_key)
        print("\nDecrypted Text:", result)

    else:
        print("\nInvalid choice! Please enter E or D.")
