def CheckGreater(ino1 , ino2):

    if(ino1>ino2):
        return ino1
    else:
        return ino2


def main():
    iret =0

    iret = CheckGreater(11,12)

    print("The greatest number is :",iret)

if __name__=="__main__":
    main()