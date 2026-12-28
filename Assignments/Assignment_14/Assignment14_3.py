# Write a lambda function which accepts two numbers 
# and return maximum number.

Maximum = lambda A, B: A if (A > B) else B 

def main():
    Value1= int(input("Enter first number : "))
    Value2= int(input("Enter second number : "))
   
    Result = Maximum(Value1, Value2)

    print("Maximum number is : ", Result)
    
if __name__ == "__main__":
    main()
