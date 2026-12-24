#######################################
#
# Function Name : Factorial
# Description   : Calculates factorial of a number
# Input         : One integer
# Output        : Factorial of the number
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def Factorial(No):
    iCnt = 1
    Fact = 1

    while iCnt <= No:
        Fact = Fact * iCnt
        iCnt = iCnt + 1

    return Fact


def main():
    Value = int(input("Enter Number : "))

    Ans = Factorial(Value)

    print("Factorial is : ", Ans)


if __name__ == "__main__":
    main()