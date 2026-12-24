#######################################
#
# Function Name : DisplayReverse
# Description   : Display numbers in reverse order
# Input         : Integer
# Output        : Numbers from N to 1
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def DisplayReverse(iNo):
    for iCnt in range(iNo, 0, -1):
        print(iCnt, end=" ")


def main():
    iValue = int(input("Enter Number : "))

    DisplayReverse(iValue)


if __name__ == "__main__":
    main()