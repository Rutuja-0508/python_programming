#######################################
#
# Function Name : DisplayFactors
# Description   : Display factors of a number
# Input         : Integer
# Output        : Factors of the number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def DisplayFactors(iNo):
    if iNo <= 0:
        print("Enter Positive Number")
        return

    for iCnt in range(1, iNo + 1):
        if iNo % iCnt == 0:
            print(iCnt, end=" ")


def main():
    iValue = int(input("Enter Number : "))

    DisplayFactors(iValue)


if __name__ == "__main__":
    main()