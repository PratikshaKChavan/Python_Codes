# Write a program which accept marks and display grade.

def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Distinction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second class")
    else:
        print("Fail")
   
def main():
    Value = float(input("Enter Marks of student between 0 to 100 : "))
    
    DisplayGrade(Value)
        
if __name__ == "__main__":
    main()
