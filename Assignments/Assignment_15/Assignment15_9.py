# Write a lambda function using reduce() which accepts a list
# of numbers and return product of numbers.

from functools import reduce

Product = lambda A, B : A * B

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    RData = reduce(Product,Data)

    print(f"Multiplication of elements {Data} is : ",RData)
    
if __name__ == "__main__":
    main()


