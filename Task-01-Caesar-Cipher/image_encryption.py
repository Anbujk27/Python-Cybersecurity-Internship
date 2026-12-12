
from PIL import Image

def encrypt_decrypt_image(input_path, output_path, key):
    image = Image.open(input_path).convert("RGBA")

    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b, a = pixels[x, y]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b, a)

    image.save(output_path)
    print("Image saved successfully:", output_path)


print("===== IMAGE ENCRYPTION TOOL =====")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = int(input("Enter your choice (1 or 2): "))

input_path = input("Enter image path: ")
key = int(input("Enter encryption key (1-255): "))

if key < 1 or key > 255:
    print("Invalid key! Enter a value between 1 and 255.")

elif choice == 1:
    encrypt_decrypt_image(input_path, "encrypted.png", key)
    print("Image encrypted successfully!")

elif choice == 2:
    encrypt_decrypt_image(input_path, "decrypted.png", key)
    print("Image decrypted successfully!")

else:
    print("Invalid choice!")