# Write a program which accept N numbers from user and store it into list.print
# Accept one another number from user and return frequency of that number from list.        

def Frequency(Data2):
    Count = 0
    Value = int(input("Enter any number to search the frequency : "))

    for i in Data2:
        if i == Value:
            Count = Count + 1
    return Count
                            
def main():
    Data1 = []
    
    Size = int(input("Enter number of elements : "))
    
    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data1.append(No)

    print("Required data : ",Data1)

    Answer = Frequency(Data1)

    print("Frequency of number is : ",Answer)
        
if __name__ == "__main__":
    main()


