# Write a program which accept one number and check
# whether it is divisible by 3 and 5

def Divisibility(No):
    if (((No % 3) == 0) and ((No % 5) == 0)):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    Result = Divisibility(Value)

    if(Result == True):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")
    
if __name__ == "__main__":
    main()
