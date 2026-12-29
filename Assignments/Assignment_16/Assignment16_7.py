# Write a program which contains one function that accept one number from user 
# and return True if number is divisible by 5 otherwise return False

def Divisible(No):
    if((No % 5) == 0):
        return True
    else:
        return False
    
def main():
    Value = int(input("Enter the number : "))

    Result = Divisible(Value)

    print(Result)
    
if __name__ == "__main__":
    main()


