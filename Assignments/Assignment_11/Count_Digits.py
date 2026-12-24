#######################################
#
# Function Name : CountDigits
# Description   : Count digits in a number
# Input         : Integer
# Output        : Count of digits
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def CountDigits(iNo):
    iCnt = 0

    iNo = abs(iNo)

    if iNo == 0:
        return 1

    while iNo > 0:
        iNo = iNo // 10
        iCnt = iCnt + 1

    return iCnt


def main():
    iValue = int(input("Enter Number : "))

    iRet = CountDigits(iValue)

    print("Number of digits:", iRet)


if __name__ == "__main__":
    main()