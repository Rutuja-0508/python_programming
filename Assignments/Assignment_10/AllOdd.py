#######################################
#
# Function Name : DisplayOdd
# Description   : Prints all odd numbers till given number
# Input         : One integer
# Output        : Odd numbers
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def DisplayOdd(No):
    iCnt = 1

    while iCnt <= No:
        print(iCnt, end=" ")
        iCnt = iCnt + 2


def main():
    Value = int(input("Enter Number : "))

    DisplayOdd(Value)


if __name__ == "__main__":
    main()