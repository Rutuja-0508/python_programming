#######################################
#
# Function Name : CheckDivisible
# Description   : Filter numbers divisible by 3 and 5
# Input         : List of Integers
# Output        : List of Selected Numbers
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckDivisible = lambda No: ((No % 3) == 0) and ((No % 5) == 0)

def main():
    Data = [10, 15, 20, 30, 45, 50, 60]

    Result = list(filter(CheckDivisible, Data))

    print("Numbers are : ", Result)

if __name__ == "__main__":
    main()