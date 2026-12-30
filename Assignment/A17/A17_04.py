def Factorial(ino):

    isum = 0

    for i in range ( 1 , ino//2+1 , 1):
        if(ino%i==0):

            isum = isum+i

    print("Addition is :",isum)


def main():
    Factorial(5)


if __name__=="__main__":
    main()