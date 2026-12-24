# write program which accept one number from the 
# user and print the sum f first N naturl numbers.

def Add(No):
    Result = (No *(No + 1)) // 2
    return Result

def main():
    Value = int(input("Enter number : "))
    
    Ans = Add(Value)
    print("Sum of first N natural number: ",Ans)

if __name__ == "__main__":
    main()
