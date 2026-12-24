# Write a program which accept one number and check
# whether it is prime or not.

def Prime(No):
    for i in range(2,No):
        if(No % i == 0):
            return False
        else:
            return True

def main():
    Value = int(input("Enter the number : "))

    Result = Prime(Value)

    if(Result == True):
        print("Number is a prime number.")
    else:
        print("Number is not a prime number.")
    
if __name__ == "__main__":
    main()
