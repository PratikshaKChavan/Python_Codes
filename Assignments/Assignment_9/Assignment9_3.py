# Write a program which accept one number and print
# factorial of that number

def Factorial(No):
    Product = 1

    for i in range(1, No + 1):
        Product = Product * i
    return Product

def main():
    Value = int(input("Enter number : "))
    
    Ans = Factorial(Value)
    print("Factorial of given number is : ",Ans)

if __name__ == "__main__":
    main()
