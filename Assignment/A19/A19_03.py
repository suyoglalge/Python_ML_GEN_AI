from functools import reduce

def filtering(Array):

    if((Array>=70)and (Array<=90)):
        return Array

def Mapping(Array):
    return Array+10


def Reducing(ino1 , ino2):
    return ino1 * ino2



def main():

    Arr =[]
    inum=0

    isize = int(input("Entr number of elements you want to store:"))
    for i in range(0 , isize , 1):
        inum = int(input("Entr the number :"))
        Arr.append(inum)


    fret = list(filter(filtering , Arr))
    print(fret)

    mret = list(map(Mapping , fret))
    print(mret)
    
    rret = reduce(Reducing ,mret)
    print(rret)

    


if __name__ == "__main__":
    main()