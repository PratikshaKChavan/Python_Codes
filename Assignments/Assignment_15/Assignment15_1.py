# Write a lambda function using map() which accepts a list
# of numbers and return a list of squares of each numbers.

Square = lambda No: No ** 2

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print("The final data to work on : ",Data)

    MData = list(map(Square,Data))

    print(f"Data {Data} after the map is : ",MData)
    
if __name__ == "__main__":
    main()


