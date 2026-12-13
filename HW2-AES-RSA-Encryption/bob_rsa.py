# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Reads the RSA ciphertexst from ctext and decrypts it using Bob's private key

from Crypto.PublicKey import RSA # Imports RSA so Bob's private key can be used
from Crypto.Cipher import PKCS1_OAEP # imports OAEP so the ciphertext can be decrypted using RSA

with open("bob_private.pem", "rb") as file: # opens Bob's private key file in binary read mode
    private_key = file.read() # read Bob's private key file in binary read mode

key = RSA.import_key(private_key) # Imports Bob's private key so RSA can use it

with open("ctext", "rb") as file: # Opens ctext file in binary read mode
    ciphertext = file.read() # reads the ciphertext from the file

cipher = PKCS1_OAEP.new(key) # creates an RSA using Bob's private key and OAEP

plaintext_bytes = cipher.decrypt(ciphertext) # decrypts the ciphertext using Bob's private key

plaintext = plaintext_bytes.decode("utf-8") # converts the decryptes bytes back into a readable string

print("Received ciphertext:", ciphertext.hex()) # prints the received ciphertext in hexadecimal
print("Deciphered plaintext:", plaintext) # prints the original decrypted message