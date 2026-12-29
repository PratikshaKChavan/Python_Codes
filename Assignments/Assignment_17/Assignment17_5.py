# Write a program which accept one number from user and check whether number is prime or not.

def ChkPrime(No):
    if No <= 1:
        return True
    
    for i in range(2,No):
        if(No % i == 0):
            return True
        
    return False
    
def main():
    Value = int(input("Enter first number : "))

    Result = ChkPrime(Value)

    if(Result == True):
        print(f"{Value} is not prime number")
    else:
        print(f"{Value} is prime number")
        
if __name__ == "__main__":
    main()


