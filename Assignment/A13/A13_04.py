def Binary(ino):
    iDigit = 0
    iBinary = 0
    iPlace = 1

    if(ino == 0):
        print("Binary equivalent is: 0")
        return

    while(ino != 0):
        iDigit = ino % 2
        iBinary = iBinary + (iDigit * iPlace)

        ino = ino // 2
        iPlace = iPlace * 10

    print("Binary equivalent is:", iBinary)


def main():
    ino = int(input("Enter number: "))

    Binary(ino)


if __name__ == "__main__":
    main()