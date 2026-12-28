# Write a lambda function using filter() which accepts a list
# of numbers and return a list of even numbers.

ChkEven = lambda No: No % 2 == 0

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    FData = list(filter(ChkEven,Data))

    print(f"Even numbers among given data {Data} is : ",FData)
    
if __name__ == "__main__":
    main()


