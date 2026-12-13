# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

import hmac # Imports the HMAC library
import hashlib # Imports the hashing library

with open("shared_key.txt", "rb") as key_file: # Opens the shared secret key file in binary mode
    key = key_file.read().strip() # Reads the 16-byte shared secret key

with open("mactext", "r") as file: # Opens the file containing Alice's message and HMAC
    message = file.readline().rstrip("\n") # Reads Alice's message from the first line
    received_mac = file.readline().strip() # Reads Alice's HMAC from the second line

message_bytes = message.encode("utf-8") # Converts Alice's message into bytes

expected_mac = hmac.new(key, message_bytes, hashlib.sha256).hexdigest() # Generates the expected HMAC

print("Message received:", message) # Prints the message Bob received
print("Received HMAC:", received_mac) # Prints the HMAC Bob received

if hmac.compare_digest(received_mac, expected_mac): # Safely compares the received HMAC with the expected HMAC
    print("HMAC verification succeeded.") # Prints success when the HMAC values match
else: # Runs if the HMAC values do not match
    print("HMAC verification failed.") # Prints failure when the message or HMAC was modified