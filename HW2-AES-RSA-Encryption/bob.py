# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Reads the AES ciphertext from ctext and decrypts it back into the original message

from Crypto.Cipher import AES # imports AES so the ciphertext can be decrypted
from Crypto.Util.Padding import unpad #imports unpad so the padding can be removed after decryption

with open("aes_key", "rb") as file: # opens the AES key file in binary read mode
    key = file.read() # reads the AES key from the file

with open("ctext", "rb") as file: # opens the ctext file in binary read mode
    data = file.read() # reads the data stored in the ctext file

iv = data[:16] # gets the first 16 bytes of data from the initialization vector
ciphertext = data[16:] # gets the remaining bytes which contains the ciphertext

cipher = AES.new(key, AES.MODE_CBC, iv) # Creaetes an AES cipher using hte key, CBC mode, and initialization vector

padded_plaintext = cipher.decrypt(ciphertext) # decrypts the ciphertext back into the padded plaintext
plaintext_bytes = unpad(padded_plaintext, 16) # removes the AES padding from the decrypted plaintext

plaintext = plaintext_bytes.decode("utf-8") # converts the plaintext byutes back into a readable string

print("Received ciphertext:", ciphertext.hex()) # prints the received ciphertext in hexadecimal
print("Deciphered plaintext:", plaintext) # prints the original decrypted message