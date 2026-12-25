# Write a program which accept one number and 
# check whether it is perfect or not.

def ChkPerfect(No):
    sum = 0
    for i in range(1,No):
       if((No % i) == 0):
            sum = sum + i
    return sum
   
def main():
    Value = int(input("Enter the number : "))
    
    Result = ChkPerfect(Value)
    if(Value == Result):
        print("Number is perfect")
    else:
        print("Number is not perfect")
        
if __name__ == "__main__":
    main()
