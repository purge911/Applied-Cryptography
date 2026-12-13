# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

import hmac # Imports the HMAC library
import hashlib # Imports the hashing library

with open("shared_key.txt", "rb") as key_file: # Opens the shared secret key file in binary mode
    key = key_file.read().strip() # Reads the 16-byte shared secret key

message = input("Alice - Enter an 18-byte message: ") # Gets the message from the command line
message_bytes = message.encode("utf-8") # Converts the message into bytes

if len(message_bytes) != 18: # Checks if the message is exactly 18 bytes
    print("Error: Message must be exactly 18 bytes.") # Prints an error if it is not 18 bytes
    exit() # Stops the program

mac = hmac.new(key, message_bytes, hashlib.sha256).hexdigest() # Generates the HMAC using SHA-256

print("Generated HMAC:", mac) # Prints the generated HMAC to the command line

with open("mactext", "w") as file: # Opens mactext so Alice can write the message and HMAC
    file.write(message + "\n") # Writes the original message to the first line
    file.write(mac + "\n") # Writes the HMAC to the second line

print("Message and HMAC written to mactext.") # Confirms that the information was written to the file