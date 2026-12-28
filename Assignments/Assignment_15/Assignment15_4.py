# Write a lambda function using reduce() which accepts a list
# of numbers and return addition of numbers.

from functools import reduce

Addition = lambda A, B : A + B

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    RData = reduce(Addition,Data)

    print(f"Addition of elements {Data} is : ",RData)
    
if __name__ == "__main__":
    main()


