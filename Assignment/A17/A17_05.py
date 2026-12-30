
def ChkPrime(ino):

    icnt = 0

    for i in range(1,ino+1,1):

        if(ino%i==0):

            icnt = icnt+1

    if(icnt==2):

        print("It is Prime Number")

    else:

        print("It is Not Prime Number")


def main():
    ChkPrime(5)


if __name__=="__main__":
    main()
