
def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isupper():
            new_char = chr((ord(char) - 65 + shift) % 26 + 65)
            result += new_char

        elif char.islower():
            new_char = chr((ord(char) - 97 + shift) % 26 + 97)
            result += new_char

        else:
            result += char

    return result


print("===== CAESAR CIPHER =====")
print("1. Encryption")
print("2. Decryption")

choice = int(input("Enter your choice (1 or 2): "))

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == 1:
    encrypted = caesar_cipher(message, shift, "encrypt")
    print("Encrypted Message:", encrypted)

elif choice == 2:
    decrypted = caesar_cipher(message, shift, "decrypt")
    print("Decrypted Message:", decrypted)

else:
    print("Invalid choice! Please enter 1 or 2.")
