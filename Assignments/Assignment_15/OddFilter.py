#######################################
#
# Function Name : CheckOdd
# Description   : Filter odd numbers using filter()
# Input         : List of Integers
# Output        : List of Odd Numbers
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckOdd = lambda No: (No % 2 != 0)

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    Result = list(filter(CheckOdd, Data))

    print("Odd Numbers are : ", Result)

if __name__ == "__main__":
    main()