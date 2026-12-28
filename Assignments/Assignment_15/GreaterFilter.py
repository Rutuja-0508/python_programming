#######################################
#
# Function Name : CheckLength
# Description   : Filter strings having length greater than 5
# Input         : List of Strings
# Output        : List of Selected Strings
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckLength = lambda Name: len(Name) > 5

def main():
    Size = int(input("Enter number of strings : "))

    Data = []

    for iCnt in range(Size):
        Value = input("Enter String : ")
        Data.append(Value)

    Result = list(filter(CheckLength, Data))

    print("Strings are : ", Result)

if __name__ == "__main__":
    main()