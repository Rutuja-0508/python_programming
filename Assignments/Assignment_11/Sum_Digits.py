#######################################
#
# Function Name : SumDigits
# Description   : Calculate sum of digits
# Input         : Integer
# Output        : Sum of digits
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def SumDigits(iNo):
    iSum = 0

    iNo = abs(iNo)

    while iNo > 0:
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    return iSum


def main():
    iValue = int(input("Enter Number : "))

    iRet = SumDigits(iValue)

    print("Sum of digits:", iRet)


if __name__ == "__main__":
    main()