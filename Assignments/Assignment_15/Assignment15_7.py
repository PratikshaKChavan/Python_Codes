# Write a lambda function using filter() which accepts a list of 
# strings and return list of string having length greater than 5.

ChkString = lambda Word:  len(Word) > 5

def main():
    Data = []

    Size = int(input("Enter number of elements : "))   

    print(f"Enter the {Size} strings below : ")

    for i in range(Size):
        Entry = input()
        Data.append(Entry)

    print("The final string data to work on : ",Data)

    FData =list(filter(ChkString,Data))

    print(f"String which has word size more than 5 from {Data} is : ",FData)
    
if __name__ == "__main__":
    main()


