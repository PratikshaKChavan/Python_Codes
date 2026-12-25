# Write a program which accept one number and 
# and prints its binary equivalent.

def DisplayBinary(No):
    Binary = " "

    while(No != 0):
        Digit = No % 2
        Binary = str(Digit) +Binary
        No = No // 2
    return Binary
   
def main():
    Value = int(input("Enter the number : "))
    
    Result = DisplayBinary(Value)

    print("Binary equivalent is : ", Result)
        
if __name__ == "__main__":
    main()
