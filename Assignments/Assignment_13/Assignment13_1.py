# Write a program which accept length and width of
# rectangle and print area.

def Area(No1,No2):
    print("Formula for the area = Length X Breadth")
    Ans = No1 * No2
    return Ans

def main():
    Length = int(input("Enter the length : "))
    Width = int(input("Enter the width : "))

    Result = Area(Length, Width)
    print("Area of a rectangle is : ", Result)
    
if __name__ == "__main__":
    main()
