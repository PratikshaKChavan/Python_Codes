# Write a program which accept one number and print that many numbers starting form 1

def NumberSystem(No):
    for i in range(1, No + 1):
        print(i)

def main():
    Value = int(input("Enter number : "))

    NumberSystem(Value)
  
if __name__ == "__main__":
    main()
