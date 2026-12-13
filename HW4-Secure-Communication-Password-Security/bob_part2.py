# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

from Crypto.Cipher import AES, PKCS1_OAEP # Gives AES decryption and RSA decryption
from Crypto.PublicKey import RSA # Allows RSA keys to be loaded
from Crypto.Signature import pkcs1_15 # Allows Bob to verify Alice's RSA signature
from Crypto.Hash import SHA256 # Allows SHA-256 hashing
from Crypto.Util.Padding import unpad # Removes AES padding

with open("csig", "rb") as file: # Opens the file sent by Alice
    encrypted_k = file.read(256) # Reads the RSA-encrypted 32-byte AES key
    iv = file.read(16) # Reads the 16-byte AES IV
    ciphertext = file.read(32) # Reads the encrypted 18-byte message
    signature = file.read(256) # Reads Alice's RSA signature

with open("bob_private.pem", "rb") as file: # Opens Bob's private RSA key
    bob_private_key = RSA.import_key(file.read()) # Loads Bob's private RSA key

rsa_cipher = PKCS1_OAEP.new(bob_private_key) # Creates RSA cipher using Bob's private key
k = rsa_cipher.decrypt(encrypted_k) # Decrypts the AES key using Bob's private key

aes_cipher = AES.new(k, AES.MODE_CBC, iv) # Creates AES cipher using recovered key and IV

try: # Attempts to decrypt and remove the AES padding
    decrypted_message = unpad(aes_cipher.decrypt(ciphertext), AES.block_size) # Decrypts the message
    print("Decrypted message:", decrypted_message.decode()) # Prints the original message
except (ValueError, UnicodeDecodeError): # Handles ciphertext that has been manually modified
    print("Decrypted message: Invalid or corrupted message") # Prints an error for corrupted ciphertext
    print("Signature verification failed.") # Modified ciphertext cannot pass verification
    exit() # Stops because there is no valid plaintext to verify

with open("alice_public.pem", "rb") as file: # Opens Alice's public RSA key
    alice_public_key = RSA.import_key(file.read()) # Loads Alice's public RSA key

message_hash = SHA256.new(decrypted_message) # Calculates SHA-256 hash of decrypted message

try: # Attempts to verify Alice's signature
    pkcs1_15.new(alice_public_key).verify(message_hash, signature) # Verifies signature using Alice's public key
    print("Signature verification succeeded.") # Prints success if the signature is valid
except (ValueError, TypeError): # Runs if the message or signature was modified
    print("Signature verification failed.") # Prints failure if verification does not succeed