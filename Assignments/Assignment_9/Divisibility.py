#######################################
#
# Function Name : ChkDivisible
# Description   : Checks whether number is divisible by 3 and 5
# Input         : One integer
# Output        : Divisibility result
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def ChkDivisible(No):
    if (No % 3 == 0) and (No % 5 == 0):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")


def main():
    Value = int(input("Enter Number : "))

    ChkDivisible(Value)


if __name__ == "__main__":
    main()