# Name: Ibrahim Khan
# Date: 8/26/2026
# Assignment: HW1 Cryptography

def encrypt(plaintext, key):
    alphabet = "abcdefghijklmnopqrstuvwxyz" # Stores the alphabet in a string so that the letters can be accessed by their index position

    ciphertext = "" # Stores the encrypted cipher text where the characters will be encrypted on

    for char in plaintext: # Goes through each char that the user has inputted on the plaintext
        if char == " ": # if the user has a space in the plaintext, then it'll be simply appended as a space onto the ciphertext 
            ciphertext += " "

        else:
            index = alphabet.index(char) # the user's inputted char's index is set to match the char from the alphabet string 

            new_index = (index + key) % 26 # the new index will be determined by the addition of the key value and the %26 will allow for wrap-around on the alphabet because only 26 letters exist inside the 26 indexes

            encrypted_char = alphabet[new_index] # the new encryption will be based on the new index on the string of alphabets post-key modification
            ciphertext += encrypted_char # Once the char is encrypted, update and add it to the ciphertext

    return ciphertext # returns the completed updated ciphertext

def decrypt(ciphertext, key):
    alphabet = "abcdefghijklmnopqrstuvwxyz" # Stores the alphabet in a string so that the letters can be accessed by their index position
    
    plaintext = "" # Stores the decrypted cipher text where the characters will be decrypted on

    for char in ciphertext: # Goes through each char that the user has stored on the ciphertext
        if char == " ": # if the user has a space in the ciphertext, then it'll be simply appended as a space onto the plaintext 
            plaintext += " "

        else:
            index = alphabet.index(char) # the user's inputted char's index is set to match the char from the alphabet string 

            new_index = (index - key) % 26 # the new index will be determined by the subtraction of the key value and the %26 will allow for wrap-around on the alphabet because only 26 letters exist inside the 26 indexes

            decrypted_char = alphabet[new_index] # the decrypted index for the char will be backtracked to the original plaintext
            plaintext += decrypted_char # Once the char is decrypted, update and add it to original plaintext

    return plaintext # returns the original plaintext


def load_vocabulary(filename):
    with open(filename, "r") as file: # opens the filename 
      text = file.read() #reads the file from the text

      text = text.lower() #converts the text's chars into lowercase text

      words = text.split() # takes the string from the text and separates the words at the whitespace
      
      pure_words = [] # collection list of words that are pure words and dont have any punctuation interfering

      for word in words: #for every word within list of words
          pure_word = word.strip(".,!?;:\"'“”’")  #takes the word and removes any special characters attached to it
          pure_words.append(pure_word)

    return pure_words


def brute_force(ciphertext, vocabulary):
    for key in range(1, 26): # try every possibility for the caesar cipher key
        possible_plaintext = decrypt(ciphertext, key) 

        possible_words = possible_plaintext.split() # separates each individual plaintext word out

        all_words_found = True #by default, assume that all the words that are found are to be initially true

        for word in possible_words: 
            if word not in vocabulary: # if the words aren't in the vocabulary, then declare the words false
                all_words_found = False
                break #if a word isn't in the vocab, then no point in checking the rest because the key is incorrect

        if all_words_found == True: # if the words do match the ones provided in the vocab sample.txt, then return true, the key, and the plaintext
            return key, possible_plaintext
        
    return None, None #if the user types in an input that cannot be found by brute_force, then it'll return nothing



print("Enhanced Caesar Cipher") # GUI for all 3 options 
print ("1. Encrypt")
print ("2. Decrypt")
print ("3. Brute Force")

choice = input("Enter choice: ") # Prompts the user for an input

if choice == "1": #if they choose to encrypt
    plaintext = input("Enter plaintext message: ").lower() #user input for the plaintext
    key = int(input("Enter key: ")) #user input for the key
    result = encrypt(plaintext, key) #calls encryption methopd

    print ("Ciphertext: ", result) #prints the ciphertext to the console

elif choice == "2": #if they chosoe to decrypt

    ciphertext = input("Enter ciphertext message: ").lower() # user input for the ciphertexxt
    key = int(input("Enter key: ")) #user input for the key
    result = decrypt(ciphertext, key) #calls the decryption method

    print("Plaintext: ", result) #prints the Plaintext to the console

elif choice == "3": #if they choose to brute force
    ciphertext = input("Enter ciphertext message: ").lower() #user input for the ciphertext
    filename = input("Enter vocabulary filename: ") #user input for the filename
    vocabulary = load_vocabulary(filename) #loads the file name for the vocab
    
    key, plaintext = brute_force(ciphertext, vocabulary) #calls the brute force method

    if key == None: # if the initial input for brute force isn't valid
        print("No valid plaintext was found.")
    else:    
        print("Key: ", key) #prints the hidden key to the console
        print("Plaintext message: ", plaintext) #prints the decrypted plaintext message
