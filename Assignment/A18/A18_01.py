def Add(list , Alength):

    isum=0

    for i in range(Alength):
        isum = isum+list[i]

    return isum


def main():

    Arr=[]

    isize = int(input("Enter Number of element you want to enter:"))

    for i in range(isize):

        i = int(input("Enter the number:"))
        Arr.append(i)

    iret = Add(Arr , isize)

    print("Addition is :",iret)


if __name__ == "__main__":
    main()