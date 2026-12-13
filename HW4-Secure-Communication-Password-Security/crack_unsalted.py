# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

import hashlib # Gives SHA-256 hashing functionality
import itertools # Generates every possible password combination
import string # Gives letters and numbers for the password character set
import time # Measures how long the dictionary attack takes

filename = input("Enter password file: ") # Gets the password file name from the user
N = int(input("Enter password length N: ")) # Gets the password length from the user

characters = string.digits + string.ascii_uppercase + string.ascii_lowercase + "#$%^&*" # Creates the possible password characters

targets = {} # Stores the usernames and password hashes

with open(filename, "r") as file: # Opens the password hash file
    for line in file: # Goes through each row in the file
        username, password_hash = line.strip().split(",") # Separates the username and hash
        targets[username] = password_hash # Stores the username and hash

start_time = time.time() # Starts the timer

recovered = {} # Stores passwords that are successfully recovered

for combination in itertools.product(characters, repeat=N): # Generates every possible N-character password
    password = "".join(combination) # Converts the character combination into a string
    password_hash = hashlib.sha256(password.encode()).hexdigest() # Calculates the SHA-256 hash

    for username, target_hash in targets.items(): # Checks the generated hash against each user's hash
        if username not in recovered and password_hash == target_hash: # Checks whether the password matches
            recovered[username] = password # Saves the recovered password
            print(f"Recovered {username}: {password}") # Prints the recovered password

    if len(recovered) == len(targets): # Checks whether all passwords have been recovered
        break # Stops searching once every password is found

end_time = time.time() # Stops the timer

print(f"Time needed: {end_time - start_time:.6f} seconds") # Prints the total cracking time