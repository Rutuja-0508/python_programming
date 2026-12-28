#######################################
#
# Function Name : Square_lambda
# Description   : Calculates square of a number using lambda
# Input         : One integer
# Output        : Square of the number
# Author        : Rutuja Patil
# Date          : 28/12/2026
#
#######################################

Square = lambda No: (No**2)

def main():
    Value = int(input("Enter Number : "))

    Ans = Square(Value)

    print("Square is : ", Ans)


if __name__ == "__main__":
    main()