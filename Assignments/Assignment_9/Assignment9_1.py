# Write a program which accept number from uses
# and prints multiplication table of that number.

def Table(No):

    for i in range(1,11):
        print(No * i)

def main():
    Value = int(input("Enter number : "))
    
    Ans = Table(Value)
    print("Multiplication Table of given number is: ",Ans)

if __name__ == "__main__":
    main()
