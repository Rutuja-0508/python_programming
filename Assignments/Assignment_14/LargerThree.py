#######################################
#
# Function Name : ReturnMax
# Description   : Return largest of three numbers
# Input         : Three Integers
# Output        : Largest Number
# Author        : Rutuja Patil
# Date          : 29/12/2026
#
#######################################

def ReturnMax(No1, No2, No3):
    if(No1 >= No2):
        if(No1 >= No3):
            return No1
        else:
            return No3
    else:
        if(No2 >= No3):
            return No2
        else:
            return No3

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))
    Value3 = int(input("Enter Third Number : "))

    Ans = ReturnMax(Value1, Value2, Value3)

    print("Largest Number is : ", Ans)

if __name__ == "__main__":
    main()