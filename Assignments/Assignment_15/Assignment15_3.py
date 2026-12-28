# Write a lambda function using filter() which accepts a list
# of numbers and return a list of odd numbers.

ChkOdd = lambda No: No % 2 != 0

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    FData = list(filter(ChkOdd,Data))

    print(f"Odd numbers among given data {Data} : ",FData)
    
if __name__ == "__main__":
    main()


