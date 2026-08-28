
message = input("Enter your message: ")
shift = 4
encrypted = ""
for ch in message:
    encrypted = encrypted + chr(ord(ch) + shift)
print("Encrypted:", encrypted)
decrypted = ""
for ch in encrypted:
    decrypted = decrypted + chr(ord(ch) - shift)
print("Decrypted:", decrypted)







