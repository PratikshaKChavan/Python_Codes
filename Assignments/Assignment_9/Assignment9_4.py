# Write a program which accept one number and
# print all even numbers till that number

def EvenNumbers(No):
    
    for i in range(2, No + 1):
        if(i % 2 == 0):
            print(i)

def main():
    Value = int(input("Enter number : "))
    
    EvenNumbers(Value)
    
if __name__ == "__main__":
    main()