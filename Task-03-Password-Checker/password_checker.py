import string

def check_password(password):

    score = 0

    print("\n===== PASSWORD ANALYSIS =====")

    # Check password length
    if len(password) >= 8:
        print("Length: Valid")
        score += 1
    else:
        print("Length: Too short (minimum 8 characters)")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        print("Uppercase: Present")
        score += 1
    else:
        print("Uppercase: Missing")

    # Check lowercase letters
    if any(char.islower() for char in password):
        print("Lowercase: Present")
        score += 1
    else:
        print("Lowercase: Missing")

    # Check numbers
    if any(char.isdigit() for char in password):
        print("Number: Present")
        score += 1
    else:
        print("Number: Missing")

    # Check special characters
    if any(char in string.punctuation for char in password):
        print("Special Character: Present")
        score += 1
    else:
        print("Special Character: Missing")

    # Display password strength
    print("\nPassword Strength:")

    if score <= 2:
        print("WEAK PASSWORD")
    elif score <= 4:
        print("MEDIUM PASSWORD")
    else:
        print("STRONG PASSWORD")


print("===== PASSWORD COMPLEXITY CHECKER =====")

password = input("Enter your password: ")

check_password(password)