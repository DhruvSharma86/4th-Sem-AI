#**Write a Program that takes two inputs (0 or 1) and simulates
#the behaviour of AND, OR, and NOT gates using if-else statements.**


def validInput(a,b):
  if (a != 1 or a != 0) and (b != 0 and b != 1):
    print("Enter valid value of a and b i.e 0 or 1")
    exit()

def andGate(a,b):
  if a == 1 and b == 1:
    return 1
  else:
    return 0

def orGate(a,b):
  if a == 0 and b == 0 :
    return 0
  else:
    return 1

def notGate(a,b):
  if a == 1:
    print("Not A = 0")
  else:
    print("Not A = 1")
  if b == 1:
    print("Not B = 0")
  else:
    print("Not B = 1")
    
def validInput(a,b):
  if (a != 1 or a != 0) and (b != 0 and b != 1):
    print("Enter valid value of a and b i.e 0 or 1")
    exit()

def andGate(a,b):
  if a == 1 and b == 1:
    return 1
  else:
    return 0

def orGate(a,b):
  if a == 0 and b == 0 :
    return 0
  else:
    return 1

def notGate(a,b):
  if a == 1:
    print("Not A = 0")
  else:
    print("Not A = 1")
  if b == 1:
    print("Not B = 0")
  else:
    print("Not B = 1")