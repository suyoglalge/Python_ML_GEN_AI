def CountDigit(ino):
    isum=0

    while(ino!=0):
        idigit = 0
    
        idigit = ino%10
        isum = isum+idigit
        ino = ino//10

    print("Sum of all digit is :",isum)

def main():
    CountDigit(1234)

if __name__=="__main__":
    main()