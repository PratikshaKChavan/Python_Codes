# Write a program which accept one number from user and check 
# whether that number is positive, Negative or Zero.

def ChkNum(No):
    if No < 0:
        print("Negative Number")
    elif No > 0:
        print("Positive Number")
    else:
        print("Zero")
    
def main():
    Value = int(input("Enter the number : "))

    ChkNum(Value)
    
if __name__ == "__main__":
    main()


