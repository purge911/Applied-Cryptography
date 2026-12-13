# Name: Ibrahim Khan
# Date: 11/8/2026
# Assignment: HW4

import hmac # Used to calculate and compare HMAC values
import hashlib # Gives the SHA-256
from Crypto.Cipher import AES # Gives the AES decryption
from Crypto.Util.Padding import unpad # Removes AES padding after decryption

with open("kc.txt", "rb") as file: # Opens the AES encryption/decryption key file
    kc = file.read().strip() # Reads the 32-byte encryption key

with open("ki.txt", "rb") as file: # Opens the HMAC integrity key file
    ki = file.read().strip() # Reads the 32-byte integrity key

with open("cmac", "rb") as file: # Opens the file created by Alice
    data = file.read() # Reads the entire cmac file as bytes

iv = data[:16] # Gets the first 16 bytes as the AES IV
ciphertext = data[16:-32] # Gets the encrypted message between the IV and HMAC
received_mac = data[-32:] # Gets the final 32 bytes as the received HMAC

cipher = AES.new(kc, AES.MODE_CBC, iv) # Creates the AES-CBC cipher for decryption

decrypted_padded = cipher.decrypt(ciphertext) # Decrypts the ciphertext

try: # Attempts to remove valid AES padding
    message = unpad(decrypted_padded, AES.block_size) # Removes the padding to recover the original message
except ValueError: # Runs if tampering causes invalid padding
    message = decrypted_padded # Keeps the decrypted bytes so verification can still be attempted
    print("Warning: Invalid padding detected.") # Warns that the encrypted data may have been modified

print("Decrypted message:", message.decode("utf-8", errors="replace")) # Prints the recovered plaintext

calculated_mac = hmac.new(ki, message, hashlib.sha256).digest() # Calculates HMAC-SHA256 from the decrypted message

if hmac.compare_digest(calculated_mac, received_mac): # Securely compares calculated and received HMAC values
    print("HMAC verification succeeded.") # Prints success when both HMAC values match
else: # Runs when the HMAC values do not match
    print("HMAC verification failed.") # Prints failure when tampering is detected