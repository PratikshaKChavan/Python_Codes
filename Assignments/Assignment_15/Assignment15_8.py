# Write a lambda function using filter() which accepts a list
# of numbers and return a list numbers divisible by both 3 and 5.

Divisibility = lambda No: (No % 3 == 0) and (No % 5 == 0)

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("The final data to work on : ",Data)

    FData = list(filter(Divisibility,Data))

    print(f"Numbers from {Data} which are divisible by both 3 and 5 is : ",FData)
    
if __name__ == "__main__":
    main()


