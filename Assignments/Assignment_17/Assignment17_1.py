# Create on module named as Arithmetic which contains four functions Add() for addition,
# Sub() for subtraction, Mult() for multiplication and Div() for division.All functions 
# accept two parameters as number and perform the operation. Write on python program which 
# call all the functions from Arithmetic module by accepting the parameters from user.  

import Arithmetic      

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Arithmetic.Add(Value1,Value2)
    print("Addition is : ",Ans)
    
    Ans = Arithmetic.Sub(Value1,Value2)
    print("Subtraction is : ",Ans)

    Ans = Arithmetic.Mult(Value1,Value2)
    print("Multiplication is : ",Ans)

    Ans = Arithmetic.Div(Value1,Value2)
    print("Division is : ",Ans)
    
if __name__ == "__main__":
    main()


