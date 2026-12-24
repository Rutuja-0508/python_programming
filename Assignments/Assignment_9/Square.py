#######################################
#
# Function Name : Square
# Description   : Calculates square of a number
# Input         : One integer
# Output        : Square of the number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def Square(No):
    Result = 0
    Result = No * No
    return Result


def main():
    Value = int(input("Enter Number : "))

    Ans = Square(Value)

    print("Square is : ", Ans)


if __name__ == "__main__":
    main()