# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

from Crypto.PublicKey import RSA # Gives the RSA public/private key functionality

alice_key = RSA.generate(2048) # Generates Alice's new 2048-bit RSA key pair

alice_private_key = alice_key.export_key() # Exports Alice's private key
alice_public_key = alice_key.publickey().export_key() # Exports Alice's public key

with open("alice_private.pem", "wb") as file: # Creates Alice's private key file
    file.write(alice_private_key) # Saves Alice's private RSA key

with open("alice_public.pem", "wb") as file: # Creates Alice's public key file
    file.write(alice_public_key) # Saves Alice's public RSA key


bob_key = RSA.generate(2048) # Generates Bob's new 2048-bit RSA key pair

bob_private_key = bob_key.export_key() # Exports Bob's private key
bob_public_key = bob_key.publickey().export_key() # Exports Bob's public key

with open("bob_private.pem", "wb") as file: # Creates Bob's private key file
    file.write(bob_private_key) # Saves Bob's private RSA key

with open("bob_public.pem", "wb") as file: # Creates Bob's public key file
    file.write(bob_public_key) # Saves Bob's public RSA key

print("Alice and Bob's RSA key pairs generated successfully.") # Confirms that key generation worked