# Write a program which accept one number from user and return its factorial.

def Fact(No):
    Fact = 1
    for i in range(1,No +1):
        Fact = Fact * i
    return Fact

def main():
    Value = int(input("Enter first number : "))

    Result = Fact(Value)

    print(f"Factorial of {Value} is : ",Result)
        
if __name__ == "__main__":
    main()


