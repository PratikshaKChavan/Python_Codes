# Write a lambda function which accepts one number 
# and return square of that number.

Square = lambda No: No ** 2

def main():
    Value = int(input("Enter the number : "))
   
    Result = Square(Value)

    print("Square of the number is : ", Result)
    
if __name__ == "__main__":
    main()
