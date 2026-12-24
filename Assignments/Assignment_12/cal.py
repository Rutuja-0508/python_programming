#######################################
#
# Function Name : Arithmetic
# Description   : Perform addition, subtraction,
#                 multiplication and division
# Input         : Two Integers
# Output        : Arithmetic Operations
# Author        : Rutuja Patil
# Date          : 25/12/2026
#
#######################################

def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Subtraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1, No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1, No2):
    Result = 0

    if No2 == 0:
        return "Division is not possible"

    Result = No1 / No2
    return Result

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Addition(Value1, Value2)
    print("Addition is : ", Ans)

    Ans = Subtraction(Value1, Value2)
    print("Subtraction is : ", Ans)

    Ans = Multiplication(Value1, Value2)
    print("Multiplication is : ", Ans)

    Ans = Division(Value1, Value2)
    print("Division is : ", Ans)

if __name__ == "__main__":
    main()