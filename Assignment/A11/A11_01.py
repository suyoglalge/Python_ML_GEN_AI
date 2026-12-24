def Prime(ino):
    isum=0
    for i in range(2 , ino//2+1 ,1):
        if(ino%i==0):
            isum = isum+i

    if(isum==0):
        print("Number is a prime number ",ino)
    else :
        print("It is not a prime number ")

def main():
    Prime(11)

if __name__=="__main__":
    main()
