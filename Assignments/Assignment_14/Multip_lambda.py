#######################################
#
# Function Name : Multiplication
# Description   : Perform multiplication of two numbers
# Input         : Two Integers
# Output        : Multiplication
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

Multiplication = lambda No1, No2: (No1 * No2)

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Multiplication(Value1, Value2)

    print("Multiplication is : ", Ans)

if __name__ == "__main__":
    main()