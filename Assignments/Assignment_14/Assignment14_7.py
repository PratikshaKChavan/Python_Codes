# Write a lambda function which accepts one numbers 
# and returns True if divisible by 5.

ChkNum = lambda No: No % 5 == 0

def main():
    Value= int(input("Enter the number : "))

    Result = ChkNum(Value)

    print(Result)
    
if __name__ == "__main__":
    main()
