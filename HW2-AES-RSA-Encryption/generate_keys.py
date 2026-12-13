# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Generates Bob's 2048-bit RSA public and private key pair

from Crypto.PublicKey import RSA #imports the RSA so the public and private keys can be generated

key = RSA.generate(2048) # generates a 2048-bit RSA key

private_key = key.export_key() # exports Bob's private key

with open("bob_private.pem", "wb") as file: # opens Bob's private key file in binary write mode
    file.write(private_key) # writes Bob's private key into the file

public_key = key.publickey().export_key() # Gets Bob's public key from the RSA key and exports it

with open("bob_public.pem", "wb") as file: # Opens Bob's public key file in binary write mode
    file.write(public_key) # writes Bob's public key into the file

