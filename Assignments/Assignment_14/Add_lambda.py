#######################################
#
# Function Name : Addition
# Description   : Perform addition of two numbers
# Input         : Two Integers
# Output        : Addition
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

Addition = lambda No1, No2: (No1 + No2)

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Addition(Value1, Value2)

    print("Addition is : ", Ans)

if __name__ == "__main__":
    main()