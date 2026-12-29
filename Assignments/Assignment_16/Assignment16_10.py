# Write a program which accept name from user and display length of that name.

def CountLetter(Word):
    Count = len(Word)
    return Count
            
def main():
    Value = input("Enter the string : ")

    Result = CountLetter(Value)

    print(f"Length of word '{Value}' is : ",Result)
    
if __name__ == "__main__":
    main()


