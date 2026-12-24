def Factor(ino):

    for i in range(1 , ino+1 , 1):
        if(ino%i==0):
            print(i)

def main():
    Factor(12)

if __name__=="__main__":
    main()