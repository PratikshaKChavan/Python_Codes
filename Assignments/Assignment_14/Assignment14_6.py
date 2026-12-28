# Write a lambda function which accepts one numbers 
# and returns True if number is Odd otherwise False.

ChkNum = lambda No: No % 2 != 0

def main():
    Value= int(input("Enter the number : "))

    Result = ChkNum(Value)

    print(Result)
    
if __name__ == "__main__":
    main()
