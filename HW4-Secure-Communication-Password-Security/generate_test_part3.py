# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

import hashlib # Gives the SHA-256 for hashing the test passwords

users = { # Creates three fake users for testing
    "alice": "a1",
    "bob": "B2",
    "charlie": "#3"
}

with open("passwords_unsalted.txt", "w") as file: # Creates the fake grader input file
    for username, password in users.items(): # Goes through each test username and password
        password_hash = hashlib.sha256(password.encode("utf-8")).hexdigest() # Calculates SHA-256 of the password
        file.write(f"{username},{password_hash}\n") # Writes the username and password hash to the file

print("Test password file created successfully.") # Confirms that the test file was created