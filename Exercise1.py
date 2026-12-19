print("Hello mate, how have you been doing? I hope you're great...") #print is used to set a message on the screen
print("So, what's your name?")
print() #This empty print is used to skip lines
name = input("My name is: ") #variable
print(f"So you're called {name}, what a wonderfull name!")
print()
print(f"So {name}, if you tell me what year is it and what year were you born, I can guess your age... Would you like to see it?")
rc = input("Y/N: ")
print()
if (rc == "Y") or (rc == "YES") or (rc == "Yes") or (rc == "y") or (rc == "yes"): #conditional structure
  print("Well, what year is it?")
  yn = int(input("Year: "))
  print()
  print("Pretty good, and what year were you born?")
  yb = int(input("Year: "))
  age = yn-yb
  print(f"So you are {age} years old, {name}.")
  print("Thanks for testing my code!")
elif (rc == "N") or (rc == "NO") or (rc == "No") or (rc == "n") or (rc == "no"): 
  print("Alright")
else:
  print("Error")
