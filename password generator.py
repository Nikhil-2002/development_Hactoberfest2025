import secrets
import string

while(1): 
 length = int(input('\nenter the length of password='))

 lower = string.ascii_lowercase
 upper = string.ascii_uppercase
 number = string.digits
 symbols = string.punctuation

 all = lower + upper + number + symbols

 temp = secrets.choices(all, k=length)
 password ="".join(temp)
 print(password)
