#######################################
#
# Function Name : CheckEven
# Description   : Count even numbers using filter()
# Input         : List of Integers
# Output        : Count of Even Numbers
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

CheckEven = lambda No: (No % 2 == 0)

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    Result = list(filter(CheckEven, Data))

    Count = len(Result)

    print("Count of Even Numbers is : ", Count)

if __name__ == "__main__":
    main()