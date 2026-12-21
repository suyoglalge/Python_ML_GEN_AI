def fact(ino):
    ifact=1

    for i in range(1,ino+1,1):

        ifact = ifact*i

    print(ifact)

def main():
    fact(5)
    
if __name__=="__main__":
    main()