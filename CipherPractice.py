text = ''
custom_key = ''

def vigenere(message, key, direction=1):
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''

    for char in message.lower():

        # Append any non-letter character to the message
        if not char.isalpha():
            final_message += char
        else:        
            # Find the right key character to encode/decode
            key_char = key[(key_index) % len(key)]
            key_index += 1

            # Define the offset and the encrypted/decrypted letter
            offset = alphabet.index(key_char)
            index = alphabet.find(char)
            new_index = (index + offset*direction) % len(alphabet)
            final_message += alphabet[new_index]
    
    return final_message

def encrypt(message, key):
    return vigenere(message, key)
    
def decrypt(message, key):
    return vigenere(message, key, -1)



looper = 'a'
while looper != '123quit':
    #print('To quit type 123quit\n')
    encrypt_decrypt = input('type e to encrypt or d to dycrypt or anything else to skip')
    if encrypt_decrypt == 'e':
        text = input("What text//message would you like to encrypt")
        custom_key = input("What key would you like to encrypt it with only use one word to offset use alphabet\n ie shift 2 put c")
        encryption = encrypt(text,custom_key)
        print(f'\nText: {text}')
        print(f'Key: {custom_key}')
        print(f'Encrypted text:{encryption}\n')
    elif encrypt_decrypt == 'd':
        text = input("What text//message would you like to decrypt")
        custom_key = input("What key would you like to decrypt it with only use one word to offset use alphabet\n ie shift 2 put c")
        decryption = decrypt(text, custom_key)
        print(f'\nEncrypted text: {text}')
        print(f'Key: {custom_key}')
        print(f'\nDecrypted text: {decryption}\n')
    else:
        pass
    looper = input('If you want to quit type "123quit" or anything else to continue')