#######################################
#
# Function Name : CheckPerfect
# Description   : Check whether number is perfect
# Input         : Integer
# Output        : Perfect Number or Not Perfect
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def CheckPerfect(iNo):
    iSum = 0

    if iNo <= 1:
        return False

    for iCnt in range(1, iNo):
        if iNo % iCnt == 0:
            iSum = iSum + iCnt

    return iSum == iNo


def main():
    iValue = int(input("Enter Number : "))

    if CheckPerfect(iValue):
        print("Perfect Number")
    else:
        print("Not Perfect Number")


if __name__ == "__main__":
    main()