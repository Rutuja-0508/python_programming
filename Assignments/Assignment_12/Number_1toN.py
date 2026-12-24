#######################################
#
# Function Name : Display
# Description   : Display numbers from 1 to N
# Input         : Integer
# Output        : Numbers starting from 1
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def Display(iNo):
    for iCnt in range(1, iNo + 1):
        print(iCnt, end=" ")


def main():
    iValue = int(input("Enter Number : "))

    Display(iValue)


if __name__ == "__main__":
    main()