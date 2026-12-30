
def SumDigit(ino):

    isum = 0

    while(ino!=0):

        idigit = ino%10

        isum = isum+idigit

        ino = ino//10

    print("Addition of digits :",isum)


def main():
    SumDigit(5187934)


if __name__=="__main__":
    main()
