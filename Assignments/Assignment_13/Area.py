#######################################
#
# Function Name : AreaRectangle
# Description   : Calculate area of rectangle
# Input         : Length and Width
# Output        : Area of rectangle
# Author        : Rutuja Patil
# Date          : 25/12/2026
#
#######################################

def AreaRectangle(iLength, iWidth):
    iArea = iLength * iWidth

    return iArea


def main():
    iLength = float(input("Enter Length : "))
    iWidth = float(input("Enter Width : "))

    iRet = AreaRectangle(iLength, iWidth)

    print("Area of Rectangle:", iRet)


if __name__ == "__main__":
    main()