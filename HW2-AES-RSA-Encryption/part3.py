# Name: Ibrahim Khan
# Date: 9/17/2026
# Cryptography: Homework 2
# Purpose of file: Mesaures the average encryption and decryption times for AES 128/192/256 and RSA-1024/2048/4096

from Crypto.Cipher import AES # imports AES for the AES encryption and decryption tests
from Crypto.Cipher import PKCS1_OAEP # imports OAEP for the RSA encryption and decryption tests
from Crypto.PublicKey import RSA # imports RSA so different rSA key sizes can be generated
from Crypto.Random import get_random_bytes #imports a function for generating random AES keys
from Crypto.Util.Padding import pad # imports a function for generating random AES keys
import time # imports time so the encryption and decryption times can be measured

message = input("Enter a 7-byte plaintext message: ") # prompts the user to enter a 7-byte plaintext message

message_bytes = message.encode("utf-8") # converts the message into bytes

if len(message_bytes) != 7: # checks if the user entered exactly 7 bytes
    print("Error: Message must be exactly 7 bytes") 
    exit()

# -----------
# AES-128 PERFORMANCE TEST 
# -----------
# to generate a random 16-byte key for AES-128
aes_key = get_random_bytes(16) # 16 bytes = 128 bytes

cipher = AES.new(aes_key, AES.MODE_CBC) # creates an AES cipher using hte key and CBC mode

padded_message = pad(message_bytes, AES.block_size) # pads the 7-byte message so it fits the AES block size

total_encryption_time = 0 # starts the total encryption time at zero

for i in range(100): # encrypts the message 100 times
    cipher = AES.new(aes_key, AES.MODE_CBC) # creates a AES-CBC cipher for this encryption

    start_time = time.perf_counter() # records the time immediately before encryption

    ciphertext = cipher.encrypt(padded_message) #encrypts the padded message

    end_time = time.perf_counter() # records the time immediately after encryption

    encryption_time = end_time - start_time # calculates how long encryption took

    total_encryption_time = total_encryption_time + encryption_time # adds this encryption time to the total

average_encryption_time = total_encryption_time / 100 #calculates teh average time for one encryption

total_decryption_time = 0 # starts the totla decryption time at zero


for i in range (100): # decrypts the ciphertext 100 times
    decrypt_cipher = AES.new(aes_key, AES.MODE_CBC, cipher.iv) # creates an AES-CBC cipher using hte same key and IV

    start_time = time.perf_counter() # records the time immediately before decryption

    decrypted_message = decrypt_cipher.decrypt(ciphertext) # decrypts the ciphertext

    end_time = time.perf_counter() # records the time immediately after decryption

    decryption_time = end_time - start_time # calculates how long decryption took

    total_decryption_time = total_decryption_time + decryption_time # adds this decryption time to the total

average_decryption_time = total_decryption_time / 100 # calculates the average time for one decryption

print("AES-128 average encryption time:", average_encryption_time) #prints out the average encryption time
print("AES-128 average decryption time:", average_decryption_time) #prints out the average decryption time

# -----------
# AES-192 PERFORMANCE TEST 
# -----------

# Same as AES-128 test except with a 24-byte key
aes_key = get_random_bytes(24)

padded_message = pad(message_bytes, AES.block_size)

total_encryption_time = 0

for i in range(100):
    cipher = AES.new(aes_key, AES.MODE_CBC)

    start_time = time.perf_counter()

    ciphertext = cipher.encrypt(padded_message)

    end_time = time.perf_counter()

    encryption_time = end_time - start_time

    total_encryption_time = total_encryption_time + encryption_time

average_encryption_time = total_encryption_time / 100

total_decryption_time = 0

for i in range(100):
    decrypt_cipher = AES.new(aes_key, AES.MODE_CBC, cipher.iv)

    start_time = time.perf_counter()

    decrypted_message = decrypt_cipher.decrypt(ciphertext)

    end_time = time.perf_counter()

    decryption_time = end_time - start_time

    total_decryption_time = total_decryption_time + decryption_time

average_decryption_time = total_decryption_time / 100

print("AES-192 average encryption time:", average_encryption_time)
print("AES-192 average decryption time:", average_decryption_time)


# -----------
# AES-256 PERFORMANCE TEST 
# -----------

# Same as AES-192 test except with a 24-byte key
aes_key = get_random_bytes(32)

padded_message = pad(message_bytes, AES.block_size)

total_encryption_time = 0

for i in range(100):
    cipher = AES.new(aes_key, AES.MODE_CBC)

    start_time = time.perf_counter()

    ciphertext = cipher.encrypt(padded_message)

    end_time = time.perf_counter()

    encryption_time = end_time - start_time

    total_encryption_time = total_encryption_time + encryption_time

average_encryption_time = total_encryption_time / 100

total_decryption_time = 0

for i in range(100):
    decrypt_cipher = AES.new(aes_key, AES.MODE_CBC, cipher.iv)

    start_time = time.perf_counter()

    decrypted_message = decrypt_cipher.decrypt(ciphertext)

    end_time = time.perf_counter()

    decryption_time = end_time - start_time

    total_decryption_time = total_decryption_time + decryption_time

average_decryption_time = total_decryption_time / 100

print("AES-256 average encryption time:", average_encryption_time)
print("AES-256 average decryption time:", average_decryption_time)

# -----------
# RSA-1024 PERFORMANCE TEST 
# -----------

rsa_key = RSA.generate(1024) # generates a 1024-bit RSA key pair

public_key = rsa_key.publickey() # gets the public key for encryption
private_key = rsa_key # stores the private key for decryption

rsa_cipher = PKCS1_OAEP.new(public_key) # creates an RSA cipher using the public key and OAEP

total_encryption_time = 0 # starts the total RSA encryption time at zero

for i in range(100): # encrypts the message 100 times using RSA-1024
    rsa_cipher = PKCS1_OAEP.new(public_key) # creates an RSA encryption cipher using the public key

    start_time = time.perf_counter() # records the time immediately before encryption

    ciphertext = rsa_cipher.encrypt(message_bytes) # encrypts the message using the RSA public key

    end_time = time.perf_counter() # records the time immediately after encryption

    encryption_time = end_time - start_time # claculates how long the encryption took

    total_encryption_time = total_encryption_time + encryption_time # adds this encryption time to the total

average_encryption_time = total_encryption_time / 100 # calculates the average RSA-1024 encryption time

total_decryption_time = 0  # starts the total decryption time at zero

for i in range(100): # decrypts the cipher 100 time susing RSA-1024
    rsa_decrypt_cipher = PKCS1_OAEP.new(private_key) # creates an RSA cipher using the private key

    start_time = time.perf_counter() # records the time immediately before decryption

    decrypted_message = rsa_decrypt_cipher.decrypt(ciphertext) # decrypts the ciphertext using the private key

    end_time = time.perf_counter() # records the time immediately after decryption

    decryption_time = end_time - start_time # calculates how long the decryption took

    total_decryption_time = total_decryption_time + decryption_time # adds this decryption time to the total

average_decryption_time = total_decryption_time / 100 #calculates the average RSA-1024 decryption time

print("RSA-1024 average encryption time:", average_encryption_time) # prints the RSA-1024 average encryption time
print("RSA-1024 average decryption time:", average_decryption_time) # prints the RSA-1024 average decryption time

# -----------
# RSA-2048 PERFORMANCE TEST 
# -----------
# Same as RSA-1024 except with 2048-bit RSA key pair
rsa_key = RSA.generate(2048)

public_key = rsa_key.publickey()
private_key = rsa_key

rsa_cipher = PKCS1_OAEP.new(public_key)

total_encryption_time = 0

for i in range(100):
    rsa_cipher = PKCS1_OAEP.new(public_key)

    start_time = time.perf_counter()

    ciphertext = rsa_cipher.encrypt(message_bytes)

    end_time = time.perf_counter()

    encryption_time = end_time - start_time

    total_encryption_time = total_encryption_time + encryption_time

average_encryption_time = total_encryption_time / 100

total_decryption_time = 0

for i in range(100):
    rsa_decrypt_cipher = PKCS1_OAEP.new(private_key)

    start_time = time.perf_counter()

    decrypted_message = rsa_decrypt_cipher.decrypt(ciphertext)

    end_time = time.perf_counter()

    decryption_time = end_time - start_time

    total_decryption_time = total_decryption_time + decryption_time

average_decryption_time = total_decryption_time / 100

print("RSA-2048 average encryption time:", average_encryption_time)
print("RSA-2048 average decryption time:", average_decryption_time)


# -----------
# RSA-4096 PERFORMANCE TEST 
# -----------
# Same as RSA-2048 except with 4096-bit RSA key pair
rsa_key = RSA.generate(4096)

public_key = rsa_key.publickey()
private_key = rsa_key

rsa_cipher = PKCS1_OAEP.new(public_key)

total_encryption_time = 0

for i in range(100):
    rsa_cipher = PKCS1_OAEP.new(public_key)

    start_time = time.perf_counter()

    ciphertext = rsa_cipher.encrypt(message_bytes)

    end_time = time.perf_counter()

    encryption_time = end_time - start_time

    total_encryption_time = total_encryption_time + encryption_time

average_encryption_time = total_encryption_time / 100

total_decryption_time = 0

for i in range(100):
    rsa_decrypt_cipher = PKCS1_OAEP.new(private_key)

    start_time = time.perf_counter()

    decrypted_message = rsa_decrypt_cipher.decrypt(ciphertext)

    end_time = time.perf_counter()

    decryption_time = end_time - start_time

    total_decryption_time = total_decryption_time + decryption_time

average_decryption_time = total_decryption_time / 100

print("RSA-4096 average encryption time:", average_encryption_time)
print("RSA-4096 average decryption time:", average_decryption_time)


