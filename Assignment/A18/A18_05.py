import MarvellousNum


def main():

    Arr=[]

    isize = int(input("Enter Number of element you want to enter:"))

    for i in range(isize):

        i = int(input("Enter the number:"))
        Arr.append(i)


    iret = MarvellousNum.ListPrime(Arr , isize)

    print("Sum of all prime number is  :",iret)


if __name__ == "__main__":
    main()