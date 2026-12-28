#######################################
#
# Function Name : Multiplication
# Description   : Multiply all elements using reduce()
# Input         : List of Integers
# Output        : Product of all elements
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

from functools import reduce

Multiplication = lambda No1, No2: (No1 * No2)

def main():
    Data = [1, 2, 3, 4, 5]

    Result = reduce(Multiplication, Data)

    print("Multiplication is : ", Result)

if __name__ == "__main__":
    main()