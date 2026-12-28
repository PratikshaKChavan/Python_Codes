# Write a lambda function which accepts one number 
# and return cube of that number.

Cube = lambda No: No ** 3

def main():
    Value = int(input("Enter the number : "))
   
    Result = Cube(Value)

    print("Cube of the number is : ", Result)
    
if __name__ == "__main__":
    main()
