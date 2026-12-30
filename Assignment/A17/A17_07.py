
def DisplayPattern(ino):

    for i in range(ino):

        for j in range(1,ino+1,1):

            print(j,end=" ")

        print()


def main():
    DisplayPattern(5)


if __name__=="__main__":
    main()
