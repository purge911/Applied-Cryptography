# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

import hmac # Imports the HMAC library
import hashlib # Imports SHA-256 for the HMAC
import time # Imports the timer used to measure performance
from Crypto.PublicKey import RSA # Imports RSA to load Alice's RSA keys
from Crypto.Signature import pkcs1_15 # Imports RSA signature and verification functions
from Crypto.Hash import SHA256 # Imports SHA-256 for RSA signatures

with open("shared_key.txt", "rb") as key_file: # Opens the shared HMAC key file
    hmac_key = key_file.read().strip() # Reads the 16-byte shared secret key

with open("alice_private.pem", "rb") as private_file: # Opens Alice's private RSA key
    private_key = RSA.import_key(private_file.read()) # Loads Alice's private RSA key

with open("alice_public.pem", "rb") as public_file: # Opens Alice's public RSA key
    public_key = RSA.import_key(public_file.read()) # Loads Alice's public RSA key

message = input("Enter a 7-byte message: ") # Gets the test message from the command line
message_bytes = message.encode("utf-8") # Converts the message into bytes

if len(message_bytes) != 7: # Checks that the message is exactly 7 bytes
    print("Error: Message must be exactly 7 bytes.") # Prints an error if the message is the wrong size
    exit() # Stops the program

hmac_start = time.perf_counter() # Records the starting time for HMAC generation

for i in range(100): # Generates an HMAC 100 times
    hmac.new(hmac_key, message_bytes, hashlib.sha256).digest() # Generates one HMAC-SHA256 value

hmac_end = time.perf_counter() # Records the ending time for HMAC generation
average_hmac = (hmac_end - hmac_start) / 100 # Calculates the average HMAC generation time

message_hash = SHA256.new(message_bytes) # Generates the SHA-256 hash used for RSA signing
signatures = [] # Creates a list to store the 100 generated RSA signatures

sign_start = time.perf_counter() # Records the starting time for RSA signature generation

for i in range(100): # Generates an RSA signature 100 times
    signature = pkcs1_15.new(private_key).sign(message_hash) # Signs the message hash using Alice's private key
    signatures.append(signature) # Stores the generated signature for verification

sign_end = time.perf_counter() # Records the ending time for RSA signature generation
average_sign = (sign_end - sign_start) / 100 # Calculates the average RSA signature generation time

verify_start = time.perf_counter() # Records the starting time for RSA signature verification

for signature in signatures: # Verifies each of the 100 generated RSA signatures
    pkcs1_15.new(public_key).verify(message_hash, signature) # Verifies the signature using Alice's public key

verify_end = time.perf_counter() # Records the ending time for RSA verification
average_verify = (verify_end - verify_start) / 100 # Calculates the average RSA verification time

print("Average HMAC generation time:", average_hmac, "seconds") # Prints the average HMAC generation time
print("Average RSA signature generation time:", average_sign, "seconds") # Prints the average RSA signing time
print("Average RSA signature verification time:", average_verify, "seconds") # Prints the average RSA verification time