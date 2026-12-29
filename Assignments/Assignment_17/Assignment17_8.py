# Write a program which accept one number and display below pattern
#           1         
#           1   2   
#           1   2   3 

def Display(No):
    for i in range(No + 1):
        for j in range(1,i + 1):
            print(j, end = "  ")
        print()

def main():
    Value = int(input("Enter the number : "))

    Display(Value)
        
if __name__ == "__main__":
    main()


