#######################################
#
# Function Name : Table
# Description   : Prints multiplication table of a number
# Input         : One integer
# Output        : Multiplication table
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def Table(No):
    iCnt = 1

    while iCnt <= 10:
        print(No * iCnt, end=" ")
        iCnt = iCnt + 1


def main():
    Value = int(input("Enter Number : "))

    Table(Value)


if __name__ == "__main__":
    main()