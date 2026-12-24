#######################################
#
# Function Name : DisplayBinary
# Description   : Convert number into binary
# Input         : Integer
# Output        : Binary equivalent
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def DisplayBinary(iNo):
    if iNo == 0:
        return "0"

    iBinary = ""

    while iNo > 0:
        iDigit = iNo % 2
        iBinary = str(iDigit) + iBinary
        iNo = iNo // 2

    return iBinary


def main():
    iValue = int(input("Enter Number : "))

    if iValue < 0:
        print("Enter Positive Number")
    else:
        iRet = DisplayBinary(iValue)
        print("Binary Equivalent:", iRet)


if __name__ == "__main__":
    main()