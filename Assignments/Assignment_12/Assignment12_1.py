# Write a program which accept one character and check
# whether it is vowel or consonant.

def ChkChar(ch):

    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'or
       ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        return True
    else:
        return False

def main():
    Value = input("Enter the character : ")

    Result = ChkChar(Value)

    if(Result == True):
        print("Character is Vowel")
    else:
        print("Character is consonant")
    
if __name__ == "__main__":
    main()
