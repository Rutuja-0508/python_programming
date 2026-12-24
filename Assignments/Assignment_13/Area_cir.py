#######################################
#
# Function Name : AreaCircle
# Description   : Calculate area of circle
# Input         : Radius
# Output        : Area of circle
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def AreaCircle(fRadius):
    fArea = 3.14 * fRadius * fRadius

    return fArea


def main():
    fRadius = float(input("Enter Radius : "))

    fRet = AreaCircle(fRadius)

    print("Area of Circle:", fRet)


if __name__ == "__main__":
    main()