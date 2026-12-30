def Count(list , Alength , frequency):

    icount=0

    for i in range(Alength):

        if(frequency ==list[i]):

            icount = icount+1

    return icount


def main():

    Arr=[]

    isize = int(input("Enter Number of element you want to enter:"))

    for i in range(isize):

        i = int(input("Enter the number:"))
        Arr.append(i)


    f = int(input("Enter number to count its frequency:"))

    iret = Count(Arr , isize , f)

    print("Frequency is :",iret)


if __name__ == "__main__":
    main()