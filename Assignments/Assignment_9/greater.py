#######################################
#
# Function Name : ChkGreater
# Description   : Accepts two numbers and prints greater number
# Input         : Two integers
# Output        : Greater number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:
        print(No2, "is greater")
    else:
        print("Both numbers are equal")


def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    ChkGreater(Value1, Value2)


if __name__ == "__main__":
    main()