#######################################
#
# Function Name : CheckEven
# Description   : Check whether number is even
# Input         : Integer
# Output        : True or False
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckEven = lambda No: No % 2 == 0

def main():
    Value = int(input("Enter Number : "))

    Ans = CheckEven(Value)

    print(Ans)

if __name__ == "__main__":
    main()