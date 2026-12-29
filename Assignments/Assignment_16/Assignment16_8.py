# Write a program which accept number from user and print 
# that number of "*" on screen.

def Pattern(No):
    print("Pattern on Display")

    print(" ".join("*" for i in range(1,No+1)))  # Business logic
        
    
def main():
    Value = int(input("Enter the number : "))

    Pattern(Value)
    
if __name__ == "__main__":
    main()


