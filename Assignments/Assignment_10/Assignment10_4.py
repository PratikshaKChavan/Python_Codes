# Write a program which accept one number from user
# and print the Cube of the number.

def Cube(No):
    Result = No * No * No
    return Result

def main():
    Value = int(input("Enter the number : "))

    Ans = Cube(Value)
    print("Cube of gven number is : ", Ans)
    
if __name__ == "__main__":
    main()
