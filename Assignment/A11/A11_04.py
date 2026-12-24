def Reverse(ino):
    irev=0

    while(ino!=0):
        idigit = 0
    
        idigit = ino%10
        irev = (irev*10)+idigit
        ino = ino//10

    print("Reverse of Number is ",irev)

def main():
    Reverse(1234)

if __name__=="__main__":
    main()