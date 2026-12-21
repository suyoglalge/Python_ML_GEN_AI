def Sum(ino):
    isum=0

    for i in range(1,ino+1,1):

        isum = isum+i

    print(isum)

def main():
    Sum(5)
    
if __name__=="__main__":
    main()