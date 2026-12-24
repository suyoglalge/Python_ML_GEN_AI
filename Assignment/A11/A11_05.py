def CheckPalindrome(ino):
    irev=0
    temp = ino

    while(ino!=0):
        idigit = 0
    
        idigit = ino%10
        irev = (irev*10)+idigit
        ino = ino//10

    if(irev==temp):
        print("Number is palindrome",irev)
    else:
        print("Number is not a palindrome")


def main():
    CheckPalindrome(1234321)

if __name__=="__main__":
    main()