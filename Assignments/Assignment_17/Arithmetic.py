def Add(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Sub(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Mult(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Div(No1,No2):
    Result = 0

    if(No2 == 0):
        print("Division is not possible")
    else:
        Result = No1 / No2
    return Result