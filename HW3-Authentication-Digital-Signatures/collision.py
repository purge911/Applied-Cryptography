# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

import hashlib # Imports SHA-256 for hashing messages
import secrets # Imports secure random generation for creating random messages

def get_8_bit_hash(message): # Creates the custom 8-bit hash function
    full_hash = hashlib.sha256(message.encode("utf-8")).digest() # Generates the full SHA-256 hash of the message
    return full_hash[0] # Returns only the first byte, which is the first 8 bits

def find_collision(show_result): # Searches for two different messages with the same 8-bit hash
    seen_hashes = {} # Stores hashes and the messages that produced them
    trials = 0 # Keeps track of how many random messages have been tested

    while True: # Continues generating messages until a collision is found
        message = secrets.token_hex(8) # Generates a random message represented as hexadecimal text
        hash_value = get_8_bit_hash(message) # Calculates the first 8 bits of SHA-256
        trials += 1 # Increases the number of trials by one

        if hash_value in seen_hashes and seen_hashes[hash_value] != message: # Checks if a different message already produced this hash
            first_message = seen_hashes[hash_value] # Gets the previous message that had the same hash

            if show_result: # Prints collision details only when requested
                print("Collision found!") # Announces that two different messages collided
                print("First message:", first_message) # Prints the first colliding message
                print("Second message:", message) # Prints the second colliding message
                print("8-bit hash:", format(hash_value, "08b")) # Prints the matching hash as exactly 8 binary bits
                print("Number of trials:", trials) # Prints how many trials were needed

            return trials # Returns the number of trials needed to find the collision

        seen_hashes[hash_value] = message # Stores the message using its 8-bit hash as the dictionary key

print("Part 4(a):") # Labels the single collision experiment
find_collision(True) # Runs one experiment and prints the collision information

total_trials = 0 # Stores the total number of trials from all 20 experiments

for i in range(20): # Repeats the collision experiment 20 times
    total_trials += find_collision(False) # Adds each experiment's trial count without printing its details

average_trials = total_trials / 20 # Calculates the average number of trials across the 20 experiments

print("\nPart 4(b):") # Labels the 20-experiment result
print("Average number of trials over 20 iterations:", average_trials) # Prints only the final average for Part 4(b)