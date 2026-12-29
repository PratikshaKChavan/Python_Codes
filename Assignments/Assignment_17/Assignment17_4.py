# Write a program which accept one number from user and return addition of factors.

def Sum_factors(No):
    Sum = 0
    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i
    return Sum

def main():
    Value = int(input("Enter first number : "))

    Result = Sum_factors(Value)

    print(f"Addition of facors of {Value} is : ",Result)
        
if __name__ == "__main__":
    main()


