# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

import hashlib # Gives the SHA-256 for hashing password guesses
import itertools # Generates every possible N-character password combination
import string # Gives the digits, uppercase letters, and lowercase letters
import time # Measures how long the attack takes

filename = input("Enter password file: ") # Gets the salted password file from the user
N = int(input("Enter password length N: ")) # Gets the password length from the user

characters = string.digits + string.ascii_uppercase + string.ascii_lowercase + "#$%^&*" # Creates the exact allowed character set

targets = [] # Stores each user's username, salt, and target hash

with open(filename, "r") as file: # Opens the salted password file
    for line in file: # Reads the file one row at a time
        clean_line = line.strip().strip("[]") # Removes whitespace and optional square brackets
        username, salt, password_hash = [item.strip() for item in clean_line.split(",")] # Separates the username, salt, and SHA-256 hash
        targets.append((username, salt, password_hash)) # Stores the user's information

recovered = {} # Stores usernames and their recovered passwords

start_time = time.perf_counter() # Starts the attack timer

for combination in itertools.product(characters, repeat=N): # Generates every possible N-character password
    password = "".join(combination) # Converts the generated characters into a password string

    for username, salt, target_hash in targets: # Tests the password guess separately for each user
        if username in recovered: # Checks whether this user's password was already recovered
            continue # Skips users whose passwords have already been recovered

        salted_password = password + salt # Creates password || salt
        password_hash = hashlib.sha256(salted_password.encode("utf-8")).hexdigest() # Calculates SHA-256(password || salt)

        if password_hash == target_hash: # Checks whether the calculated hash matches the stored hash
            recovered[username] = password # Saves the recovered password
            print(f"Recovered {username}: {password}") # Prints the recovered username and password

    if len(recovered) == len(targets): # Checks whether all passwords have been recovered
        break # Stops searching once every password has been found

end_time = time.perf_counter() # Stops the attack timer

print(f"Time needed: {end_time - start_time:.6f} seconds") # Prints the total cracking time