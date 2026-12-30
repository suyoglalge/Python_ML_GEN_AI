
def DisplayPattern(ino):

    for i in range(1,ino+1,1):

        for j in range(1,i+1,1):

            print(j,end=" ")

        print()


def main():
    DisplayPattern(5)


if __name__=="__main__":
    main()
