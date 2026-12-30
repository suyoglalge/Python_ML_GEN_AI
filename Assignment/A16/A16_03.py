def Add(ino1 , ino2):
    return ino1+ino2


def main():

    ivalue = int(input("Enter first number:"))
    ivalue2 = int(input("Enter second number:"))

    iret = Add(ivalue , ivalue2)

    print(iret)

    


if __name__=="__main__":
    main()