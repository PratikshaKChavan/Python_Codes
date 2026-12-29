# Write a program which accept N numbers from user and store it into list.print
# return mminimum number from that list.         

def MinNum(Data2):
    Value = Data2[0]

    for i in Data2:
        if i < Value:
            Value = i
    return Value
                
def main():
    Data1 = []
    
    Size = int(input("Enter number of elements : "))
    
    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data1.append(No)

    print("Required data : ",Data1)

    Answer = MinNum(Data1)
    print("Minimum number is : ",Answer)
        
if __name__ == "__main__":
    main()


