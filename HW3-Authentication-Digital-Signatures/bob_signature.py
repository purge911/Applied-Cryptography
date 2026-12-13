# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

from Crypto.PublicKey import RSA # Imports RSA so Bob can load Alice's public key
from Crypto.Signature import pkcs1_15 # Imports RSA PKCS#1 signature verification
from Crypto.Hash import SHA256 # Imports SHA-256 for hashing the received message

with open("alice_public.pem", "rb") as public_file: # Opens Alice's public key file
    public_key = RSA.import_key(public_file.read()) # Reads Alice's public RSA key

with open("sigtext", "r") as file: # Opens the file containing Alice's message and signature
    message = file.readline().rstrip("\n") # Reads Alice's message from the first line
    received_signature_hex = file.readline().strip() # Reads Alice's signature from the second line

message_bytes = message.encode("utf-8") # Converts the received message into bytes
message_hash = SHA256.new(message_bytes) # Generates the SHA-256 hash of the received message

try: # Attempts to convert and verify Alice's signature
    received_signature = bytes.fromhex(received_signature_hex) # Converts the hexadecimal signature back into bytes
    pkcs1_15.new(public_key).verify(message_hash, received_signature) # Verifies the signature using Alice's public key
    print("Message received:", message) # Prints the message Bob received
    print("RSA signature verification succeeded.") # Prints success if the signature is valid

except (ValueError, TypeError): # Runs if the signature is invalid or cannot be converted
    print("Message received:", message) # Prints the message Bob received
    print("RSA signature verification failed.") # Prints failure if the message or signature was modified