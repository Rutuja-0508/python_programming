#######################################
#
# Function Name : SumNatural
# Description   : Calculates sum of first N natural numbers
# Input         : One integer
# Output        : Sum of natural numbers
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def SumNatural(No):
    iCnt = 1
    Sum = 0

    while iCnt <= No:
        Sum = Sum + iCnt
        iCnt = iCnt + 1

    return Sum


def main():
    Value = int(input("Enter Number : "))

    Ans = SumNatural(Value)

    print("Sum is : ", Ans)


if __name__ == "__main__":
    main()