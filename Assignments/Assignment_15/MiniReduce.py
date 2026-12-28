#######################################
#
# Function Name : Minimum
# Description   : Find minimum using reduce()
# Input         : List of Integers
# Output        : Minimum Element
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

from functools import reduce

Minimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    for iCnt in range(Size):
        Value = int(input("Enter Number : "))
        Data.append(Value)

    if Size > 0:
        Result = reduce(Minimum, Data)
        print("Minimum Element is : ", Result)
    else:
        print("List is Empty")

if __name__ == "__main__":
    main()