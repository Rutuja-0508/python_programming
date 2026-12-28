#######################################
#
# Function Name : CheckOdd
# Description   : Check whether number is odd
# Input         : Integer
# Output        : True or False
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckOdd = lambda No: No % 2 != 0

def main():
    Value = int(input("Enter Number : "))

    Ans = CheckOdd(Value)

    print(Ans)

if __name__ == "__main__":
    main()