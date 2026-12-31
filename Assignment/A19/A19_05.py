from functools import reduce

def filtering(Array):

    icount=0

    for i in range (1 , Array+1 , 1):
        if(Array%i==0):
            icount = icount+1

    if(icount==2):
        return Array

    return 0

def Mapping(Array):
    return Array*2


def Reducing(ino1 , ino2):
    if(ino1>ino2):
        return ino1
    else: 
        return ino2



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