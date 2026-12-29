# Write a program which contains one function named as Add() which accepts 
# two numbers from user and return addition of that two number.

def Add(No1,No2):
    Sum = 0
    Sum = No1 + No2
    return Sum
    
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    
    Result = Add(Value1,Value2)

    print("Addition of two numbers is : ",Result)

if __name__ == "__main__":
    main()


