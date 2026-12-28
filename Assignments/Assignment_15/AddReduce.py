#######################################
#
# Function Name : Addition
# Description   : Add all elements using reduce()
# Input         : List of Integers
# Output        : Addition of all elements
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

from functools import reduce

Addition = lambda No1, No2: (No1 + No2)

def main():
    Data = [1, 2, 3, 4, 5]

    Result = reduce(Addition, Data)

    print("Addition is : ", Result)

if __name__ == "__main__":
    main()