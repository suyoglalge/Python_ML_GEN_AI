def CountDigit(ino):
    icount=0

    while(ino!=0):
        idigit = 0
    
        idigit = ino%10
        icount = icount+1
        ino = ino//10

    print(icount)

def main():
    CountDigit(1234)

if __name__=="__main__":
    main()