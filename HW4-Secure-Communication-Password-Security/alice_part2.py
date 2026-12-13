# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

from Crypto.Cipher import AES, PKCS1_OAEP # Gives AES encryption and RSA encryption
from Crypto.PublicKey import RSA # Allows RSA keys to be loaded
from Crypto.Signature import pkcs1_15 # Allows Alice to create an RSA signature
from Crypto.Hash import SHA256 # Allows SHA-256 hashing
from Crypto.Random import get_random_bytes # Generates secure random bytes
from Crypto.Util.Padding import pad # Pads the message for AES

message = input("Enter an 18-byte message: ").encode() # Gets the message from the user

if len(message) != 18: # Checks that the message is exactly 18 bytes
    print("Message must be exactly 18 bytes.") # Prints an error if the message is the wrong size
    exit() # Stops the program

with open("alice_private.pem", "rb") as file: # Opens Alice's private RSA key
    alice_private_key = RSA.import_key(file.read()) # Loads Alice's private RSA key

message_hash = SHA256.new(message) # Computes the SHA-256 hash of the message
signature = pkcs1_15.new(alice_private_key).sign(message_hash) # Signs the hash using Alice's private key

k = get_random_bytes(32) # Generates the random 32-byte AES key

iv = get_random_bytes(16) # Generates a random 16-byte IV for AES
aes_cipher = AES.new(k, AES.MODE_CBC, iv) # Creates the AES cipher using key k and the IV
ciphertext = aes_cipher.encrypt(pad(message, AES.block_size)) # Encrypts the padded message

with open("bob_public.pem", "rb") as file: # Opens Bob's public RSA key
    bob_public_key = RSA.import_key(file.read()) # Loads Bob's public RSA key

rsa_cipher = PKCS1_OAEP.new(bob_public_key) # Creates an RSA cipher using Bob's public key
encrypted_k = rsa_cipher.encrypt(k) # Encrypts AES key k using Bob's public key

with open("csig", "wb") as file: # Creates the file that Bob will receive
    file.write(encrypted_k) # Writes the RSA-encrypted AES key
    file.write(iv) # Writes the AES IV
    file.write(ciphertext) # Writes the encrypted message
    file.write(signature) # Writes Alice's RSA signature

print("Encrypted message, encrypted AES key, and signature written to csig.") # Confirms success