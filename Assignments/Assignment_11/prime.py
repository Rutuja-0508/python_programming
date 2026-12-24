#######################################
#
# Function Name : CheckPrime
# Description   : Check whether a number is prime or not
# Input         : Integer
# Output        : Prime Number or Not Prime
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def CheckPrime(iNo):
    if iNo <= 1:
        return False

    for iCnt in range(2, iNo):
        if iNo % iCnt == 0:
            return False

    return True


def main():
    iValue = int(input("Enter Number : "))

    if CheckPrime(iValue):
        print("Prime Number")
    else:
        print("Not Prime")


if __name__ == "__main__":
    main()