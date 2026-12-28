#######################################
#
# Function Name : Maximum
# Description   : Find maximum using reduce()
# Input         : List of Integers
# Output        : Maximum Element
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

from functools import reduce

Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    for iCnt in range(Size):
        Value = int(input("Enter Number : "))
        Data.append(Value)

    if Size > 0:
        Result = reduce(Maximum, Data)
        print("Maximum Element is : ", Result)
    else:
        print("List is Empty")

if __name__ == "__main__":
    main()