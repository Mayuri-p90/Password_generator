import random
import string

while True:
    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation

    if length >= 6:
        break
    print("Password must be at least 6 characters.")


password = ""
for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password) 