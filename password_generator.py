'''
importing modules: random and string
'''
import random
import string
print("Welcome to Brainxix's password generator😎")

#receive input from user for the no of passwords and their length
Num_Password = int(input("How many passwords would you like to Generate?: "))
password_len = int(input(" how many characters should make up the password?: "))

#loop to generate the passwords base on user input


characters = string.ascii_letters + string.digits + string.punctuation

for i in range(Num_Password):
    password = "".join(random.choice(characters) for _ in range(password_len))
    print(f"Password {i+1}: {password}")