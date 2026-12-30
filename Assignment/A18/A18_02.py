def Add(list , Alength):

    imax=list[0];

    for i in range(Alength):

        if(imax<list[i]):

            imax = list[i]

    return imax


def main():

    Arr=[]

    isize = int(input("Enter Number of element you want to enter:"))

    for i in range(isize):

        i = int(input("Enter the number:"))
        Arr.append(i)

    iret = Add(Arr , isize)

    print("Maximum is :",iret)


if __name__ == "__main__":
    main()