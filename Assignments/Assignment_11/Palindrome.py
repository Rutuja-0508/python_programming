#######################################
#
# Function Name : CheckPalindrome
# Description   : Check whether number is palindrome
# Input         : Integer
# Output        : Palindrome or Not Palindrome
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def CheckPalindrome(iNo):
    iOriginal = iNo
    iRev = 0

    if iNo < 0:
        return False

    while iNo > 0:
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    return iOriginal == iRev


def main():
    iValue = int(input("Enter Number : "))

    if CheckPalindrome(iValue):
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()