# Write a lambda function which accepts three numbers 
# and returns largest number.

ChkLargest = lambda A,B,C: A if (A >= B and A >= C) else (B if B >= C else C)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Value3 = int(input("Enter second number : "))

    Result = ChkLargest(Value1,Value2,Value3)

    print(f"Largest among three values {Value1},{Value2} and {Value3} is :",Result)
    
if __name__ == "__main__":
    main()
