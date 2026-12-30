#                       DECRESING STAR PATTERN - LB



def DisplayPattern(ino):

    for i in range(ino):

        for j in range(ino-i):

            print("*",end=" ")

        print()


def main():
    DisplayPattern(5)


if __name__=="__main__":
    main()
