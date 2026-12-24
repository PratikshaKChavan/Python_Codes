# Write a program which accept two numbers and print addition,Subtraction
# Multiplication and division.

def Addition(No1,No2):
    Answer = No1 + No2
    return Answer

def Subtraction(No1,No2):
    Answer = No1 - No2
    return Answer

def Multiplication(No1,No2):
    Answer = No1 * No2
    return Answer

def Division(No1,No2):
    if(No2 == 0):
        print("Division is not possible")
    else:
        Answer = No1 / No2
        return Answer

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Result = Addition(Value1,Value2)
    print("Addition of numbers : ", Result)

    Result = Subtraction(Value1,Value2)
    print("Subtraction of numbers : ", Result)

    Result = Multiplication(Value1,Value2)
    print("Multiplication of numbers : ", Result)

    Result = Division(Value1,Value2)
    print("Division of numbers : ", Result)
  
if __name__ == "__main__":
    main()
