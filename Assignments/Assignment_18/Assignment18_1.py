# Write a program which accept N numbers from user and store it into list.print
# return addition of all elements from that list.         

def Summation(Data2):
    Sum = 0

    for no in Data2:
        Sum = Sum + no
    return Sum
                
def main():
    Data1 = []
    
    Size = int(input("Enter number of elements : "))
    
    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data1.append(No)

    print("Required data : ",Data1)

    Answer = Summation(Data1)
    print("Summation is : ",Answer)
        
if __name__ == "__main__":
    main()


