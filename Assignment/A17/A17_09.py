
def CountDigit(ino):

    icnt = 0

    while(ino!=0):

        ino = ino//10

        icnt = icnt+1

    print("Number of digits :",icnt)


def main():
    CountDigit(5187934)


if __name__=="__main__":
    main()
