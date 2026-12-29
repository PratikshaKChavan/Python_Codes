# Write a program which accept number from user and return number of digits
# in that number.          

def CountDigit(No):
    Count = 0

    while(No > 0):
        No = No // 10
        Count = Count + 1

    return Count    
        
def main():
    Value = int(input("Enter the number : "))

    Result = CountDigit(Value)

    print(f"The number of digits in {Value} is : ",Result)
        
if __name__ == "__main__":
    main()


