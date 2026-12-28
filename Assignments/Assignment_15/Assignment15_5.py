# Write a lambda function using reduce() which accepts a list
# of numbers and return maximum number.

from functools import reduce

Maximum = lambda A, B :A if (A >= B) else B

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    RData = reduce(Maximum,Data)

    print(f"Maximum number among {Data} is : ",RData)
    
if __name__ == "__main__":
    main()


