#######################################
#
# Function Name : DisplayEven
# Description   : Prints all even numbers till given number
# Input         : One integer
# Output        : Even numbers
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def DisplayEven(No):
    iCnt = 2

    while iCnt <= No:
        print(iCnt, end=" ")
        iCnt = iCnt + 2


def main():
    Value = int(input("Enter Number : "))

    DisplayEven(Value)


if __name__ == "__main__":
    main()