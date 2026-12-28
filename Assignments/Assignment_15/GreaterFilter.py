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
    Data = ["Python", "Java", "Programming", "C", "Marvellous"]

    Result = list(filter(CheckLength, Data))

    print("Strings are : ", Result)

if __name__ == "__main__":
    main()