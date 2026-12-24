# Write a program which accept one number from user
# and print the square of th number.

def Square(No):
    Result = No * No
    return Result

def main():
    Value = int(input("Enter the number : "))

    Ans = Square(Value)
    print("Square of gven number is : ", Ans)
    
if __name__ == "__main__":
    main()
