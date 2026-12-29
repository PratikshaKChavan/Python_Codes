# Write a program which accept number from user and return addition of digits
# in that number.          

def SumDigit(No):
    Sum = 0

    while(No != 0):
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum     
        
def main():
    Value = int(input("Enter the number : "))

    Result = SumDigit(Value)

    print(f"The sum of digits in {Value} is : ",Result)
        
if __name__ == "__main__":
    main()


