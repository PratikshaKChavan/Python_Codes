# Write a lambda function using reduce() which accepts a list
# of numbers and return minimum number.

from functools import reduce

Minimum = lambda A, B :B if (A >= B) else A

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    RData = reduce(Minimum,Data)

    print(f"Minimum number among {Data} is : ",RData)
    
if __name__ == "__main__":
    main()


