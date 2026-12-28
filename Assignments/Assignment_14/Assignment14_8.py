# Write a lambda function which accepts two numbers 
# and returns addition.

Addition = lambda A,B: A + B

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Result = Addition(Value1,Value2)

    print(f"Addition of {Value1} and {Value2} is :",Result)
    
if __name__ == "__main__":
    main()
