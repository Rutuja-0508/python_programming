#######################################
#
# Function Name : Square
# Description   : Return squares using map()
# Input         : List of Integers
# Output        : List of Squares
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

Square = lambda No: (No ** 2)

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    for iCnt in range(Size):
        Value = int(input("Enter Number : "))
        Data.append(Value)

    Result = list(map(Square, Data))

    print("Squares are : ", Result)

if __name__ == "__main__":
    main()