"""

C2F = °F = (°C × 9/5) + 32,
F2C = °C = (°F − 32) × 5/9, 
C2K = K = °C + 273.15, 
K2C = °C = K − 273.15,
F2K = K = (°F − 32) × 5/9 + 273.15,
k2F = °F = (K − 273.15) × 9/5 + 32

"""

def C2F(C):
    return (C * 9/5) + 32

def F2C(F):
    return (F - 32) * 5/9

def C2K(C):
    return C + 273.15

def K2C(K):
    return K - 273.15
    
def F2K(F):
    return (F - 32) * 5/9 + 273.15

def K2F(F):
    return (K - 273.15) * 9/5 + 32

unitInput = int(input("Which unit of temperature you are inserting the value? Insert the Number\n\
1)Celcuis\n\
2)Fahrenheit\n\
3)Kelvin\n"))
unitOutput = int(input("Which unit of temperature you are converting the value? Insert the number\n\
1) Celcuis\n\
2) Fahrenheit\n\
3) Kelvin\n"))

try:
    if unitInput == 1:
        temp = float(input("Enter the temperature in Celcius : "))
        if unitOutput == 1:
            print("The unit is already in Celcius")
        elif unitOutput == 2:
            print(f"{C2F(temp)} °F")
        elif unitOutput == 3:
            print(f"{C2K(temp)} K")
        else:
            print("Please enter a valid input")
        
    elif unitInput == 2:
        temp = float(input("Enter the temperature in Farenheit : "))
        if unitOutput == 1:
            print(f"{F2C(temp)} °C")
        elif unitOutput == 2:
            print("The unit is already in Farenheit")
        elif unitOutput == 3:
            print(f"{F2K(temp)} K")
        else:
            print("Please enter a valid input")  

    elif unitInput == 3:
        temp = float(input("Enter the temperature in Farenheit : "))
        if unitOutput == 1:
            print(f"{K2C(temp)} °C")
        elif unitOutput == 2:
            print(f"{K2F(temp)} °F")
        elif unitOutput == 3:
            print("The unit is already in Kelvin")
        else:
            print("Please enter a valid input")

    else:
        print("Please enter a valid input")  

except:
    print("Please enter a valid input")

