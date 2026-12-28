#######################################
#
# Function Name : CheckDivisible
# Description   : Check divisibility by 5
# Input         : Integer
# Output        : True or False
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckDivisible = lambda No: ((No % 5) == 0)

def main():
    Value = int(input("Enter Number : "))

    Ans = CheckDivisible(Value)

    print(Ans)

if __name__ == "__main__":
    main()