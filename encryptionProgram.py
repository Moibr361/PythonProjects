import random
import string

chars=" "+string.punctuation + string.digits +string.ascii_letters
chars=list(chars)
key=chars.copy()
random.shuffle(key)

#Encryption:
plainText=input("enter your message to encrypt:")
ciferText=""
for char in plainText:
    index =chars.index(char)
    ciferText+=key[index]



print(f" the original message:{plainText} ")
print(f" the encrypted message:{ciferText} ")

#Decryption:

ciferText=input("enter your message to decrypt:")
plainText=""
for char in ciferText:
    index =key.index(char)
    plainText+=chars[index]

print(f" the encrypted message:{ciferText} ")
print(f" the original message:{plainText} ")


