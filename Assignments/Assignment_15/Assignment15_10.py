# Write a lambda function using filter() which accepts a 
# list of numbers and return the count of even numbers.

CountEven = lambda No: No % 2 == 0

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    FData = list(filter(CountEven,Data))

    print(f"Even numbers from {Data} is : ",FData)
    print(f"Even count is : ",len(FData))
    
if __name__ == "__main__":
    main()


