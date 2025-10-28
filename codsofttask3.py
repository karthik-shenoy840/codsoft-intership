import random
import string

characters = list(string.ascii_letters + string.digits + ")(*&^%$#@!")

def password_generator():
  password_length = int(input("Please Enter the Length of the Password You Want:"))

  random.shuffle(characters)

  password = []

  for i in range(password_length):
    password.append(random.choice(characters))

  random.shuffle(password)

  password = "".join(password)
  print(password)

statement = input("Do you Want to generate Password? (YES/NO)")
if statement =="YES" or statement == 'Yes' or statement == 'yes':
  password_generator()
elif statement == "NO" or statement == 'No' or statement == 'no' :
  print("Program Ended")
  quit()
else:
  print("please Enter YES or NO!!")