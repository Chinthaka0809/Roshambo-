import random

# number = random.randint(0, 1)
# print(number)

# if(number == 1):
#     print("Tail")
# else:
#     print("Head")

number1 = int(input("Enter ('Rock = 1','Paper = 2','Sezar = 3') : "))

if(number1 == 1):
    print("Your input : "'''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')
elif(number1 == 2):
    print("Your input : "'''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
elif(number1 == 3):
    print("Your input : "'''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
''')
    

rand_number = random.randint(1,3)

if(rand_number == 1):
    print("Computer input : "'''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')
elif(rand_number == 2):
    print("Computer input : "'''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
elif(rand_number == 3):
    print("Computer input : "'''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
''')
    
if(rand_number == 1 and number1 == 1):
    print("Equal.Try again")
elif(rand_number == 2 and number1 == 1):
    print("You loose.")
elif(rand_number == 3 and number1 == 1):
    print("You win.")
    
elif(rand_number == 1 and number1 == 2):
    print("you win.")
elif(rand_number == 2 and number1 == 2):
    print("Equal.Try agin.")
elif(rand_number == 3 and number1 == 2):
    print("You loose.")
    
elif(rand_number == 1 and number1 == 3):
    print("you Loose.")
elif(rand_number == 2 and number1 == 3):
    print("You win.")
elif(rand_number == 3 and number1 == 3):
    print("Equal. Try again.")

# fruits = ["Banana", "Apple", "Mango", "Piapple"]

# print(fruits[1])
