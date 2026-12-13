# Name: Ibrahim Khan
# Date: 10/15/2026
# Assignment: Homework 3

from Crypto.PublicKey import RSA # Imports RSA for creating and loading RSA keys
from Crypto.Signature import pkcs1_15 # Imports RSA PKCS#1 signature functions
from Crypto.Hash import SHA256 # Imports SHA-256 for hashing the message
import os # Imports os to check if the RSA key files already exist

if not os.path.exists("alice_private.pem") or not os.path.exists("alice_public.pem"): # Checks if Alice's RSA keys have already been created
    key = RSA.generate(2048) # Generates Alice's 2048-bit RSA private/public key pair

    with open("alice_private.pem", "wb") as private_file: # Opens a file for Alice's private key
        private_file.write(key.export_key()) # Saves Alice's private key to the file

    with open("alice_public.pem", "wb") as public_file: # Opens a file for Alice's public key
        public_file.write(key.publickey().export_key()) # Saves Alice's public key to the file

    print("Alice's 2048-bit RSA key pair has been generated.") # Confirms that the keys were generated

with open("alice_private.pem", "rb") as private_file: # Opens Alice's private key file
    private_key = RSA.import_key(private_file.read()) # Reads Alice's private RSA key

message = input("Alice - Enter an 18-byte message: ") # Gets Alice's message from the command line
message_bytes = message.encode("utf-8") # Converts the message into bytes

if len(message_bytes) != 18: # Checks that the message is exactly 18 bytes
    print("Error: Message must be exactly 18 bytes.") # Prints an error for an invalid message size
    exit() # Stops the program

message_hash = SHA256.new(message_bytes) # Generates the SHA-256 hash of Alice's message
signature = pkcs1_15.new(private_key).sign(message_hash) # Signs the message hash using Alice's private key
signature_hex = signature.hex() # Converts the binary signature into hexadecimal text for the file

print("Generated RSA signature:", signature_hex) # Prints Alice's RSA signature

with open("sigtext", "w") as file: # Opens sigtext so Alice can write the message and signature
    file.write(message + "\n") # Writes Alice's original message to the first line
    file.write(signature_hex + "\n") # Writes Alice's RSA signature to the second line

print("Message and RSA signature written to sigtext.") # Confirms that the information was written