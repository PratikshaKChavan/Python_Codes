# Write a program which contains one function named as ChkNum() which accept one parameter
# as number. If number is even it should dispplay "Even Number" otherwise "Odd Number".

def ChkNum(No):
    if ((No % 2) == 0):
        print("Even Number")
    else:
        print("Odd Number")
    
def main():
    Value = int(input("Enter the number : "))

    ChkNum(Value)
   
if __name__ == "__main__":
    main()


