# Write a program which accept one number and print that many numbers in reverse order

def NumberSystem(No):
    for i in range(No,0,-1):
        print(i)

def main():
    Value = int(input("Enter number : "))

    NumberSystem(Value)
  
if __name__ == "__main__":
    main()
