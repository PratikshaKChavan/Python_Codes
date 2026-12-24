# Write a program which accept one number and check 
# whether it is palindrome or not.

def Reverse(No):
    Rev = 0
    temp = No

    while(No != 0):
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    if(Rev == temp):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    Result = Reverse(Value)

    if(Result == True):
        print("Number is Palindrome")
    else:
        print("Number is not a Palindrome")
if __name__ == "__main__":
    main()
