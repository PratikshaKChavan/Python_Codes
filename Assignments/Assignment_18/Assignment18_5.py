# Write a program which accept N numbers from user and store it into list.Return addition of all prime numbers
# from that list. Main python file accepts N numbers from user and pass each number to ChkPrime() function which
# is part of our user defined module named as MarvellousNum. Name of the function from main python file should be
# ListPrime()        


import MarvellousNum

def ListPrime():
    Data = []
    Sum = 0

    Size = int(input("Enter number of elements : "))
    
    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Required data : ",Data)

    for no in Data:
        Ret = MarvellousNum.ChkPrime(no)

        if Ret == True:
            Sum = Sum + no

    return Sum
                            
def main():
    Ret = ListPrime()
    print("Addition of prime number is : ",Ret)
        
if __name__ == "__main__":
    main()


