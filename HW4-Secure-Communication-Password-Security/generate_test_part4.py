# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

import hashlib # Gives the SHA-256 for hashing the passwords with their salts
import random #  Generates random 32-bit salts

users = { # Creates three fake users for testing
    "alice": "a1",
    "bob": "B2",
    "charlie": "#3"
}

with open("passwords_salted.txt", "w") as file: # Creates the fake grader input file
    for username, password in users.items(): # Goes through each test username and password
        salt = random.getrandbits(32) # Generates a random 32-bit salt
        salted_password = password + str(salt) # Creates password || salt
        password_hash = hashlib.sha256(salted_password.encode("utf-8")).hexdigest() # Calculates SHA-256(password || salt)
        file.write(f"{username},{salt},{password_hash}\n") # Writes username, salt, and hash to the file

print("Salted test password file created successfully.") # Confirms that the test file was created