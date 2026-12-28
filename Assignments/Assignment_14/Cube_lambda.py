#######################################
#
# Function Name : Cube_lambda
# Description   : Calculates cube of a number using lambda
# Input         : One integer
# Output        : Cube of the number
# Author        : Rutuja Patil
# Date          : 28/12/2026
#
#######################################

Cube = lambda No: No ** 3

def main():
    Value = int(input("Enter Number : "))

    Ans = Cube(Value)

    print("Cube is : ", Ans)


if __name__ == "__main__":
    main()
