# Write a program which accept one number and print
# the sum of digits.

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

    print("Sum of digits is : ",Result)
    
if __name__ == "__main__":
    main()
