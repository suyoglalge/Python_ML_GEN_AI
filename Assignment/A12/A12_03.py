def Calculation(ino1 , ino2):

    isum=0
    isub=0
    imult=0
    idiv=0

    isum = ino1+ino2
    print("addition is :",isum)

    isub = ino1-ino2
    print("Subastraction is :",isub)

    imult = ino1*ino2
    print("Multiplication is :",imult)

    if(ino2!=0):
        idiv = ino1/ino2
        print("Division is :",idiv)

    

def main():
    Calculation(12,10)

if __name__=="__main__":
    main()