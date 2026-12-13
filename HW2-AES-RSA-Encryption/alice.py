# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Encrypts an 18-byte message using AES-128 in CBC mode and writes the ciphertext to ctext

from Crypto.Cipher import AES # imports AES so the message can be encrypted
from Crypto.Random import get_random_bytes # imports a function to generate random bytes
from Crypto.Util.Padding import pad, unpad # imports padding functions for AES
import os # imports os so the problem can check if the AES file exists

message = input("Enter an 18-byte plaintext message: ") # prompts the user to enter an 18-byte message

message_bytes = message.encode("utf-8") # converts the message into bytes

if len(message_bytes) != 18: # checks if the message is exactly 18 bytes
    print("Error: Message must be exactly 18 bytes.")
    exit()

if not os.path.exists("aes_key"): # checks if the AES key has not already been created
    key = get_random_bytes(16)

    with open("aes_key", "wb") as file: # generates random 16 byte AES key
        file.write(key) # writes the generated key into the file
else:
    with open("aes_key", "rb") as file: # runs if the AES key file already exists in read mode
        key = file.read() # reads the AES key from the file

cipher = AES.new(key, AES.MODE_CBC) # creates an AES cipher usng the key and CBC mode
padded_message = pad(message_bytes, AES.block_size) # pads the message so its size works with AES
ciphertext = cipher.encrypt(padded_message) # encrypts the padded message

print("Ciphertext:", ciphertext.hex()) # prints the encrypted message into hexadecimal

with open ("ctext", "wb") as file: #opens the ctext file in the binary write mode
    file.write(cipher.iv) # writes the initialization vector to the file
    file.write(ciphertext) # Writes the encrypted message after the initialization vector