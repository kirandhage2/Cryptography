def caesar_encrypt(plaintext, key):
    ciphertext = ""

    for ch in plaintext:
        if ch.isupper():
            ch = chr((ord(ch) - ord('A') + key) % 26 + ord('A'))

        elif ch.islower():
            ch = chr((ord(ch) - ord('a') + key) % 26 + ord('a'))

        ciphertext += ch

    return ciphertext


plaintext = input("Enter Plaintext: ")

if not plaintext.isalpha():
    print("Invalid Input! Enter alphabets only.")

else:
    key = int(input("Enter Shift Key: "))

    print("\nIntermediate Steps:")

    for ch in plaintext:
        if ch.isalpha():
            encrypted = caesar_encrypt(ch, key)
            print(ch, "->", encrypted)

    ciphertext = caesar_encrypt(plaintext, key)

    print("\nOriginal Text:", plaintext)
    print("Shift Key:", key)
    print("Encrypted Text:", ciphertext)