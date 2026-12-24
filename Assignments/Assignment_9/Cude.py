#######################################
#
# Function Name : Cube
# Description   : Calculates cube of a number
# Input         : One integer
# Output        : Cube of the number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def Cube(No):
    Result = 0
    Result = No * No * No
    return Result


def main():
    Value = int(input("Enter Number : "))

    Ans = Cube(Value)

    print("Cube is : ", Ans)


if __name__ == "__main__":
    main()