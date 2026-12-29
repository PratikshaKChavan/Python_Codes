# Write a program which accept one number and display below pattern
#                       *   *   *   *
#                       *   *   *   
#                       *   *    
#                       *   

def Display(No):
    for i in range(No,0,-1):
        for j in range(1,i + 1):
            print("*", end = " ")
        print()

def main():
    Value = int(input("Enter first number : "))

    Display(Value)
        
if __name__ == "__main__":
    main()


