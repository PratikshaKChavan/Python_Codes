# Write a program which accept one number and
# print all odd numbers till that number

def OddNumbers(No):
    
    for i in range(1, No + 1):
        if(i % 2 != 0):
            print(i)

def main():
    Value = int(input("Enter number : "))
    
    OddNumbers(Value)
    
if __name__ == "__main__":
    main()

