# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

from Crypto.Cipher import AES # Gives AES encryption functionality
from Crypto.Hash import HMAC, SHA256 # Gives HMAC and SHA-256 functionality
from Crypto.Random import get_random_bytes # Generates secure random bytes
from Crypto.Util.Padding import pad # Pads the message for AES

message = input("Enter an 18-byte message: ").encode() # Gets the message from the user

if len(message) != 18: # Checks that the message is exactly 18 bytes
    print("Message must be exactly 18 bytes.") # Prints an error if the message is the wrong size
    exit() # Stops the program

with open("kc.txt", "rb") as file: # Opens the AES encryption key file
    kc = file.read() # Reads the 32-byte encryption key

with open("ki.txt", "rb") as file: # Opens the HMAC authentication key file
    ki = file.read() # Reads the 32-byte authentication key

hmac = HMAC.new(ki, message, SHA256) # Creates an HMAC of the message using key ki
hmac_value = hmac.digest() # Gets the final 32-byte HMAC value

iv = get_random_bytes(16) # Generates a random 16-byte IV for AES
cipher = AES.new(kc, AES.MODE_CBC, iv) # Creates the AES cipher using key kc and the IV
ciphertext = cipher.encrypt(pad(message, AES.block_size)) # Encrypts the padded message

with open("cmac", "wb") as file: # Creates the output file for Bob
    file.write(iv) # Writes the AES IV
    file.write(ciphertext) # Writes the encrypted message
    file.write(hmac_value) # Writes the HMAC value

print("Message encrypted successfully.") # Confirms that encryption worked
print("Ciphertext and HMAC written to cmac.") # Confirms that the output file was created