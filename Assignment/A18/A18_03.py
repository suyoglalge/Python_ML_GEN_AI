def Add(list , Alength):

    imin=list[0];

    for i in range(Alength):

        if(imin>list[i]):

            imin = list[i]

    return imin


def main():

    Arr=[]

    isize = int(input("Enter Number of element you want to enter:"))

    for i in range(isize):

        i = int(input("Enter the number:"))
        Arr.append(i)

    iret = Add(Arr , isize)

    print("Minimum is :",iret)


if __name__ == "__main__":
    main()