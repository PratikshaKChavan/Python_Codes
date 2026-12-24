# Write a program which accept one number and print
# reverse of that number.

def Reverse(No):
    Rev = 0
    
    while(No != 0):
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10
    return Rev

def main():
    Value = int(input("Enter the number : "))

    Result = Reverse(Value)

    print("The reverse of given number is : ",Result)
    
if __name__ == "__main__":
    main()