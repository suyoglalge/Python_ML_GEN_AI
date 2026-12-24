
def perfect(ino):
    isum=0
    for i in range(1 , ino//2+1 , 1):
        if(ino%i==0):
            isum = isum+i

    if(isum==ino):
        print("Number is perfect number :",ino)

def main():
    perfect(6)

if __name__=="__main__":
    main()