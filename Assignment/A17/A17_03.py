def Factorial(ino):

    ifact = 1

    for i in range ( 1 , ino+1 , 1):
        ifact = ifact*i

    print("Factorial is :",ifact)


def main():
    Factorial(5)


if __name__=="__main__":
    main()