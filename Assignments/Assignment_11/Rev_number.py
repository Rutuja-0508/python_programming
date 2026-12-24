#######################################
#
# Function Name : ReverseNumber
# Description   : Reverse a given number
# Input         : Integer
# Output        : Reversed number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def ReverseNumber(iNo):
    iRev = 0

    iSign = -1 if iNo < 0 else 1
    iNo = abs(iNo)

    while iNo > 0:
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    return iRev * iSign


def main():
    iValue = int(input("Enter Number : "))

    iRet = ReverseNumber(iValue)

    print("Reverse number:", iRet)


if __name__ == "__main__":
    main()