# Write a program which accept radius of a circle and print area of a circle.

def Area(No):
    PI = 3.14
    print("Formula for the area = PI X Radius X Radius")
    Ans = PI * No * No
    return Ans

def main():
    Radius = int(input("Enter radius of a circle : "))
    
    Result = Area(Radius)
    print("Area of a circle is : ", Result)
    
if __name__ == "__main__":
    main()
