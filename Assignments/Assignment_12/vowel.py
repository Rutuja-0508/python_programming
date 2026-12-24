#######################################
#
# Function Name : CheckVowel
# Description   : Check vowel or consonant
# Input         : Character
# Output        : Vowel or Consonant
# Author        : Rutuja Patil
# Date          : 24/12/2026
#
#######################################

def CheckVowel(ch):
    if ch.lower() in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    elif ch.isalpha() and len(ch) == 1:
        print("Consonant")
    else:
        print("Invalid Character")


def main():
    ch = input("Enter Character : ")

    if len(ch) == 1:
        CheckVowel(ch)
    else:
        print("Enter only one character")


if __name__ == "__main__":
    main()