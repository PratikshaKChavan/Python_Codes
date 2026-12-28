# Write a lambda function which accepts two numbers 
# and returns multiplication.

Multiplication = lambda A,B: A * B

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Result = Multiplication(Value1,Value2)

    print(f"Product of {Value1} and {Value2} is :",Result)
    
if __name__ == "__main__":
    main()
