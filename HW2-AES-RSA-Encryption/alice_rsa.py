# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Encrypts an 18-byte message using Bob's RSA public key and writes ciphertext to ctext

from Crypto.PublicKey import RSA # imports RSA library so the public key can be used
from Crypto.Cipher import PKCS1_OAEP # imports OAEP so the message can be encrypted using RSA

message = input("Enter an 18-byte plaintext message: ") # prompts the user to enter 18-byte message

message_bytes = message.encode("utf-8") # Converts the messag einto bytes

if len(message_bytes) != 18: #checks if messages are 18 bytes
    print("Error: Message must be exactly 18 bytes")
    exit()

with open("bob_public.pem", "rb") as file: # Opens Bob's public key file in the binary read mode
    public_key = file.read() #read bob's public key from the file

key = RSA.import_key(public_key) # Imports Bob's public key so RSA can use it

cipher = PKCS1_OAEP.new(key) # Creates an RSA cipher using Bob's public key and OAEP

ciphertext = cipher.encrypt(message_bytes) # Encrypts the mssage using bob's public key

print("Ciphertext:", ciphertext.hex()) # prints the encrypted message in hexadecimal

with open("ctext", "wb") as file: # writes the encrypted message into the ctext file
    file.write(ciphertext)

